#!/usr/bin/env bash
# Mastodon API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Mastodon API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh profile Gargron     # 账号名或 user@instance / a username or user@instance
#   bash examples/curl.sh user_posts Gargron
#   bash examples/curl.sh hashtag photography # 标签词，不带 # / a hashtag without #
#   bash examples/curl.sh trending
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <profile|user_posts|hashtag|trending> <value>"}
value=${2:-}
need() { [ -n "$value" ] || { echo "value: a username or a hashtag" >&2; exit 2; }; }

case "$action" in
  profile | user_posts) need; params="{\"username\":\"$value\"}" ;;
  hashtag)              need; params="{\"hashtag\":\"$value\"}" ;;
  trending)             params="{}" ;;
  *) echo "unknown action: $action (use profile, user_posts, hashtag or trending)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"mastodon\",\"action\":\"$action\",\"params\":$params}"
echo
