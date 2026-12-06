"""Mastodon API 示例（Mastodon API in Python）。

  python main.py profile Gargron                       # 账号资料 / profile
  python main.py posts Gargron --out posts.csv         # 账号嘟文 / posts
  python main.py hashtag photography --out hashtag.csv # 话题标签 / hashtag
  python main.py trending --out trending.csv           # 实例热门 / trending
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("profile", help="账号资料 / account profile")
    pr.add_argument("username")
    pr.add_argument("--instance", help="实例域名 / instance domain")
    po = sub.add_parser("posts", help="账号的嘟文 / an account's posts")
    po.add_argument("username")
    po.add_argument("--instance", help="实例域名 / instance domain")
    h = sub.add_parser("hashtag", help="话题标签下的嘟文 / posts under a hashtag")
    h.add_argument("hashtag")
    h.add_argument("--instance", help="实例域名 / instance domain")
    t = sub.add_parser("trending", help="实例热门嘟文 / trending posts")
    t.add_argument("--instance", help="实例域名 / instance domain")
    for x in (pr, po, h, t):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "profile":
        params = {"username": a.username, **({"instance": a.instance} if a.instance else {})}
        rows, charged = fetch("profile", params)
    elif a.cmd == "posts":
        params = {"username": a.username, **({"instance": a.instance} if a.instance else {})}
        rows, charged = fetch("user_posts", params)
    elif a.cmd == "hashtag":
        params = {"hashtag": a.hashtag, **({"instance": a.instance} if a.instance else {})}
        rows, charged = fetch("hashtag", params)
    else:
        params = {**({"instance": a.instance} if a.instance else {})}
        rows, charged = fetch("trending", params)
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
