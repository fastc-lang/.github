#!/usr/bin/env python3
"""Build the Contributors wall on the organisation profile README.

Collects everyone who has taken part in the organisation's public,
non-archived, non-fork repositories (except .github), ranks them and
rewrites the block between the contributors markers in profile/README.md.

Code contributions:      merged pull requests, and commits on the default branch.
Community contributions: issues opened, discussion threads, and discussion
                         comments or replies.

Standard library only. Reads GITHUB_TOKEN from the environment.

Usage:
    python3 scripts/contributors.py [--config contributors.config.json]
                                    [--readme profile/README.md]
                                    [--org ORG] [--dry-run] [--verbose]
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com"
START = "<!-- contributors:start -->"
END = "<!-- contributors:end -->"

BOT_LOGINS = {
    "registry-bot",
    "gemini-cli-robot",
    "dependabot",
    "github-actions",
    "ghost",
}

CODE_WEIGHT = 3
COMMUNITY_WEIGHT = 1


# --------------------------------------------------------------------------
# HTTP helpers
# --------------------------------------------------------------------------

def _headers():
    h = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "org-contributors-wall",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        h["Authorization"] = "Bearer " + token
    return h


def _request(url, data=None):
    body = json.dumps(data).encode() if data is not None else None
    for attempt in range(4):
        req = urllib.request.Request(url, data=body, headers=_headers())
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode() or "null"), resp.headers
        except urllib.error.HTTPError as e:
            retry = e.code in (502, 503, 504) or (
                e.code in (403, 429) and e.headers.get("Retry-After")
            )
            if retry and attempt < 3:
                time.sleep(int(e.headers.get("Retry-After") or 5 * (attempt + 1)))
                continue
            raise
    raise RuntimeError("unreachable")


def rest(path, params=None):
    """GET every page of a REST list endpoint."""
    url = path if path.startswith("http") else API + path
    if params:
        url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    out = []
    while url:
        data, headers = _request(url)
        if data is None:  # 204, for example an empty repository
            break
        if isinstance(data, dict):
            return data
        out.extend(data)
        url = None
        for part in (headers.get("Link") or "").split(","):
            m = re.match(r'\s*<([^>]+)>;\s*rel="next"', part)
            if m:
                url = m.group(1)
    return out


def graphql(query, variables):
    data, _ = _request(API + "/graphql", {"query": query, "variables": variables})
    if data.get("errors"):
        raise RuntimeError(json.dumps(data["errors"])[:500])
    return data["data"]


def is_flagged(login):
    """True if GitHub hides the account from search, as it does for flagged
    (spam-restricted) users. Those accounts are left off the wall."""
    url = API + "/search/users?" + urllib.parse.urlencode({"q": "user:" + login})
    for attempt in range(3):
        try:
            data, _ = _request(url)
            time.sleep(2.1)  # search API: 30 requests a minute
            return data.get("total_count", 0) == 0
        except urllib.error.HTTPError as e:
            if e.code == 422:
                time.sleep(2.1)
                return True
            if e.code in (403, 429) and attempt < 2:
                time.sleep(61)
                continue
            raise
    return False


# --------------------------------------------------------------------------
# Collection
# --------------------------------------------------------------------------

class People:
    def __init__(self, cfg):
        self.cfg = cfg
        self.excluded = {x.lower() for x in cfg.get("owners", ["dipankar"])}
        self.excluded |= {x.lower() for x in cfg.get("exclude", [])}
        self.data = {}
        self.undated = set()  # (login, repo) pairs whose commit dates are unknown

    def is_bot(self, login, kind=None):
        low = login.lower()
        return (
            kind == "Bot"
            or low.endswith("[bot]")
            or low in BOT_LOGINS
        )

    def add(self, user, field, when=None, n=1, repo=None):
        if not user or not user.get("login"):
            return
        login = user["login"]
        kind = user.get("type") or user.get("__typename")
        if self.is_bot(login, kind) or login.lower() in self.excluded:
            return
        p = self.data.setdefault(
            login.lower(),
            {"login": login, "commits": 0, "prs": 0, "issues": 0,
             "comments": 0, "discussions": 0, "first": None, "repos": set()},
        )
        p[field] += n
        if field == "commits" and when is None and repo:
            self.undated.add((login.lower(), repo))
        if repo:
            p["repos"].add(repo)
        if when and (p["first"] is None or when < p["first"]):
            p["first"] = when


def after(ts, since):
    return since is None or (ts or "") >= since


def collect_repo(org, repo, people, since, log):
    full = "/repos/%s/%s" % (org, repo["name"])
    name = repo["name"]

    # Commits on the default branch.
    if since:
        commits = rest(full + "/commits", {"per_page": 100, "since": since,
                                           "sha": repo["default_branch"]})
        for c in commits:
            when = c["commit"]["author"]["date"]
            if after(when, since):
                people.add(c.get("author"), "commits", when, repo=name)
        log("  %s: %d commits since %s" % (name, len(commits), since))
    else:
        contribs = rest(full + "/contributors", {"per_page": 100})
        for c in contribs or []:
            # The first-commit date is looked up later, for those who qualify.
            people.add(c, "commits", n=c.get("contributions", 1), repo=name)
        log("  %s: %d commit authors" % (name, len(contribs or [])))

    # Merged pull requests.
    pulls = rest(full + "/pulls", {"state": "closed", "per_page": 100})
    for pr in pulls:
        if pr.get("merged_at") and after(pr["merged_at"], since):
            people.add(pr["user"], "prs", pr["merged_at"], repo=name)

    # Issues (the issues endpoint also returns pull requests: skip those).
    for it in rest(full + "/issues", {"state": "all", "per_page": 100}):
        if "pull_request" not in it:
            people.add(it["user"], "issues", it["created_at"], repo=name)

    # Issue comments are not counted: on a new good first issue they are
    # mostly "I'd like to take this", and those people appear once their
    # pull request is merged.

    if repo.get("has_discussions"):
        collect_discussions(org, name, people, log)


DISCUSSIONS_QUERY = """
query($owner: String!, $name: String!, $after: String) {
  repository(owner: $owner, name: $name) {
    discussions(first: 25, after: $after) {
      pageInfo { hasNextPage endCursor }
      nodes {
        createdAt
        author { login __typename }
        comments(first: 50) {
          nodes {
            createdAt
            author { login __typename }
            replies(first: 20) {
              nodes { createdAt author { login __typename } }
            }
          }
        }
      }
    }
  }
}
"""


def collect_discussions(org, name, people, log):
    # Nested comments beyond 50 per thread, or replies beyond 20 per
    # comment, are not paginated; that is far beyond current activity.
    cursor, count = None, 0
    while True:
        try:
            data = graphql(DISCUSSIONS_QUERY,
                           {"owner": org, "name": name, "after": cursor})
        except Exception as e:  # discussions are a bonus; never fail the run
            log("  %s: discussions skipped (%s)" % (name, e))
            return
        disc = data["repository"]["discussions"]
        for d in disc["nodes"]:
            count += 1
            people.add(d.get("author"), "discussions", d["createdAt"], repo=name)
            for c in d["comments"]["nodes"]:
                people.add(c.get("author"), "comments", c["createdAt"], repo=name)
                for r in c["replies"]["nodes"]:
                    people.add(r.get("author"), "comments", r["createdAt"], repo=name)
        if not disc["pageInfo"]["hasNextPage"]:
            break
        cursor = disc["pageInfo"]["endCursor"]
    log("  %s: %d discussions" % (name, count))


def fill_first_commit(org, people, log):
    """Find the earliest commit date for people counted via /contributors."""
    for key, repo in sorted(people.undated):
        p = people.data[key]
        query = urllib.parse.urlencode({"author": p["login"], "per_page": 1})
        url = "%s/repos/%s/%s/commits?%s" % (API, org, repo, query)
        try:
            page, headers = _request(url)
            last = re.search(r'<([^>]+)>;\s*rel="last"', headers.get("Link") or "")
            if last:
                page, _ = _request(last.group(1))
        except urllib.error.HTTPError as e:
            log("  first commit for %s in %s: %s" % (p["login"], repo, e))
            continue
        if page:
            when = page[-1]["commit"]["author"]["date"]
            if p["first"] is None or when < p["first"]:
                p["first"] = when


def rank(people):
    def key(p):
        code = p["commits"] + p["prs"]
        community = p["issues"] + p["comments"] + p["discussions"]
        score = CODE_WEIGHT * code + COMMUNITY_WEIGHT * community
        return (-score, p["first"] or "9999", p["login"].lower())
    return sorted(people.data.values(), key=key)


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------

def render(ranked, cfg, org):
    board = cfg.get("board_url") or "https://github.com/orgs/%s/projects/1" % org
    discussions = cfg.get("discussions_url") or "https://github.com/orgs/%s/discussions" % org
    invite = (
        "Thank you to everyone who has contributed code, issues and ideas. "
        "Want to see your face here? Start with a [good first issue](%s) "
        "or say hello in [Discussions](%s)." % (board, discussions)
    )
    limit = int(cfg.get("max", 100))
    lines = [START, ""]
    if ranked:
        lines.append('<p align="left">')
        for p in ranked[:limit]:
            login = p["login"]
            lines.append(
                '<a href="https://github.com/{0}"><img src="https://github.com/{0}.png?size=96" '
                'width="48" height="48" alt="{0}" title="{0}"></a>'.format(login)
            )
        lines.append("</p>")
        lines.append("")
    lines.append(invite)
    lines.append("")
    lines.append(END)
    return "\n".join(lines)


def update_readme(text, block):
    if START in text and END in text:
        pre = text.split(START, 1)[0]
        post = text.split(END, 1)[1]
        return pre + block + post
    # No markers yet: append a section at the end.
    return text.rstrip("\n") + "\n\n## Contributors\n\n" + block + "\n"


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--config", default="contributors.config.json")
    ap.add_argument("--readme", default="profile/README.md")
    ap.add_argument("--org", default=None)
    ap.add_argument("--dry-run", action="store_true",
                    help="print the block and the ranking, do not write")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    cfg = {}
    if os.path.exists(args.config):
        with open(args.config) as f:
            cfg = json.load(f)
    org = args.org or cfg.get("org") or os.environ.get("GITHUB_REPOSITORY_OWNER")
    if not org:
        sys.exit("No organisation: pass --org, set it in the config or run in Actions.")

    def log(msg):
        if args.verbose or args.dry_run:
            print(msg, file=sys.stderr)

    since_map = {}
    for repo, day in (cfg.get("since") or {}).items():
        dt.date.fromisoformat(day)  # validate YYYY-MM-DD
        since_map[repo] = day + "T00:00:00Z"
    skip = set(cfg.get("exclude_repos", [])) | {".github"}

    repos = [
        r for r in rest("/orgs/%s/repos" % org, {"type": "public", "per_page": 100})
        if not r["archived"] and not r["fork"] and not r["private"]
        and r["name"] not in skip
    ]
    log("%s: %d repositories" % (org, len(repos)))

    people = People(cfg)
    for repo in sorted(repos, key=lambda r: r["name"]):
        try:
            collect_repo(org, repo, people, since_map.get(repo["name"]), log)
        except urllib.error.HTTPError as e:
            if e.code != 409:  # 409: empty repository
                raise
            log("  %s: empty, skipped" % repo["name"])

    # Organisation discussions live in the .github repository.
    for name in cfg.get("discussion_repos", [".github"]):
        try:
            meta = rest("/repos/%s/%s" % (org, name))
        except urllib.error.HTTPError:
            continue
        if meta.get("has_discussions") and not meta.get("private"):
            collect_discussions(org, name, people, log)

    fill_first_commit(org, people, log)
    ranked = []
    for p in rank(people)[:int(cfg.get("max", 100))]:
        if is_flagged(p["login"]):
            log("  %s: hidden by GitHub (flagged), left off the wall" % p["login"])
        else:
            ranked.append(p)

    for p in ranked:
        log("  %-24s commits=%d prs=%d issues=%d comments=%d discussions=%d first=%s repos=%s" % (
            p["login"], p["commits"], p["prs"], p["issues"], p["comments"],
            p["discussions"], p["first"], ",".join(sorted(p["repos"]))))

    block = render(ranked, cfg, org)
    if args.dry_run:
        print(block)
        return

    with open(args.readme) as f:
        text = f.read()
    new = update_readme(text, block)
    if new != text:
        with open(args.readme, "w") as f:
            f.write(new)
        print("Updated %s with %d contributors." % (args.readme, len(ranked)))
    else:
        print("No change.")


if __name__ == "__main__":
    main()
