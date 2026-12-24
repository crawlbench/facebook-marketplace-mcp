"""Checks the setup a reader copies out of the README."""

import base64
import json
import re
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlparse

README = (Path(__file__).parent.parent / "README.md").read_text(encoding="utf-8")
SERVER = "https://api.crawlbench.com/v1/mcp"


class ReadmeTest(unittest.TestCase):
    def test_every_config_block_is_json_with_our_server(self):
        configs = [json.loads(block) for block in re.findall(r"```json\n(.*?)```", README, re.DOTALL)]
        self.assertEqual(configs, [
            {"mcpServers": {"Crawlbench": {"url": SERVER}}},
            {"servers": {"Crawlbench": {"type": "http", "url": SERVER}}},
        ])

    def test_the_cursor_link_installs_our_server(self):
        link = re.search(r"https://cursor\.com/install-mcp\?[^)]+", README)[0]
        params = parse_qs(urlparse(link).query)
        self.assertEqual(params["name"], ["Crawlbench"])
        self.assertEqual(json.loads(base64.b64decode(params["config"][0])), {"url": SERVER})

    def test_every_server_address_is_ours(self):
        addresses = set(re.findall(r"https://api\.crawlbench\.com[\w/.]*\w", README))
        self.assertEqual(addresses, {SERVER, "https://api.crawlbench.com/v1/marketplace/mcp"})

    def test_every_prompt_says_what_it_needs(self):
        prompts = README.split("## Prompts to copy")[1].split("\n## ")[0]
        rows = [line.strip("|").split("|") for line in prompts.splitlines() if line.startswith("| ") and not line.startswith("| ---")]
        prompts = [(ask.strip(), needs.strip()) for ask, needs in rows if ask.strip() != "Ask"]
        self.assertEqual(len(prompts), 9)
        for ask, needs in prompts:
            self.assertRegex(needs, r"^\d|Every plan|Day Pass|Markets Team", ask)


if __name__ == "__main__":
    unittest.main()
