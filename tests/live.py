"""Asks the hosted server for its tools and a place. Fails when either changes, or when it answers without a sign in. Free."""

import json
import os
import urllib.error
import urllib.request

SIGN_IN_SERVER = "https://api.crawlbench.com/v1/mcp"
KEY_SERVER = "https://api.crawlbench.com/v1/marketplace/mcp"
TOOLS = {"find_place", "search_listings", "get_listing", "get_listings", "check_status"}


def ask(server, method, params=None, key=None):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}).encode()
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "User-Agent": "facebook-marketplace-mcp"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    with urllib.request.urlopen(urllib.request.Request(server, body, headers), timeout=60) as answer:
        return json.load(answer)["result"]


for server in (SIGN_IN_SERVER, KEY_SERVER):
    try:
        ask(server, "tools/list")
    except urllib.error.HTTPError as error:
        assert error.code == 401, f"{server} answered {error.code} without a sign in"
    else:
        raise SystemExit(f"{server} answered without a sign in")

names = {tool["name"] for tool in ask(KEY_SERVER, "tools/list", key=os.environ["CB_KEY"])["tools"]}
assert TOOLS <= names, f"Missing tools: {TOOLS - names}"

place = ask(KEY_SERVER, "tools/call", {"name": "find_place", "arguments": {"query": "Austin"}}, os.environ["CB_KEY"])
assert "Austin, Texas, US" in place["content"][0]["text"], place
print("The server asks for a sign in, and its tools answer.")
