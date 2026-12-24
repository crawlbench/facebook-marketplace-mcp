# Facebook Marketplace MCP server for Claude, ChatGPT and Cursor

Ask Claude, ChatGPT, Cursor or any MCP app about Facebook Marketplace listings in plain words. Crawlbench hosts the server: nothing to install, no Facebook login.

![A chat that finds an Aeron chair near Austin and compares it with the usual price](docs/chat.png)

## Which one do I need?

| You want | Use |
| --- | --- |
| Alerts from your own code, in Telegram, Discord or Slack | [facebook-marketplace-alert-bot](https://github.com/crawlbench/facebook-marketplace-alert-bot) |
| Marketplace inside Claude, ChatGPT or Cursor | [facebook-marketplace-mcp](https://github.com/crawlbench/facebook-marketplace-mcp) |
| Listings in your own app, a sheet or n8n | [facebook-marketplace-scraper-api](https://github.com/crawlbench/facebook-marketplace-scraper-api) |
| Alerts with a price check, an assistant and a team, and nothing to run | [Crawlbench Deals](https://crawlbench.com/signup?utm_source=github&utm_campaign=facebook-marketplace-mcp) |

## Start in three steps

1. [Sign up](https://crawlbench.com/signup?utm_source=github&utm_campaign=facebook-marketplace-mcp) and confirm your email. Any plan works, Free included.

2. Add this address in your app and name it Crawlbench. [Steps for each app](#steps-for-each-app).

   ```text
   https://api.crawlbench.com/v1/mcp
   ```

3. Your app opens Crawlbench. Sign in, press Approve, and ask:

   > Find Herman Miller Aeron chairs under $600 near Austin on Facebook Marketplace, newest first. One page.

## Steps for each app

**Claude:** open [Customize, then Connectors](https://claude.ai/customize/connectors). Press Add, then Custom, then Web. Paste the address and press Continue. Claude's Free plan allows one custom connector.

**ChatGPT:** on the web, open Plugins and press +, then Add custom MCP server. Paste the address and press Create as a plugin. OpenAI lists this for Business, Enterprise and Edu plans.

**Cursor:** [add it with one click](https://cursor.com/install-mcp?name=Crawlbench&config=eyJ1cmwiOiJodHRwczovL2FwaS5jcmF3bGJlbmNoLmNvbS92MS9tY3AifQ%3D%3D), or put this in `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "Crawlbench": { "url": "https://api.crawlbench.com/v1/mcp" }
  }
}
```

**VS Code:** put this in `.vscode/mcp.json`:

```json
{
  "servers": {
    "Crawlbench": { "type": "http", "url": "https://api.crawlbench.com/v1/mcp" }
  }
}
```

**Claude Code:** run this. Then, inside Claude Code, type `/mcp`, pick Crawlbench and sign in.

```bash
claude mcp add --transport http Crawlbench https://api.crawlbench.com/v1/mcp
```

**Codex:** run both.

```bash
codex mcp add Crawlbench --url https://api.crawlbench.com/v1/mcp
codex mcp login Crawlbench
```

**Another app:** [steps for Gemini, Perplexity, Windsurf, Zed and more](https://crawlbench.com/chatbots?utm_source=github&utm_campaign=facebook-marketplace-mcp).

## Prompts to copy

**Any place on Marketplace.** Paid in credits: you get 100 free once you confirm your email. For a team's owners and admins.

| Ask | Credits |
| --- | --- |
| Find Herman Miller Aeron chairs under $600 near Austin on Facebook Marketplace, newest first. One page. | 1 |
| Read this listing and compare it with the usual price: LINK | 2, or 1 when it has no usual price |
| Which of these listings are still for sale? LINK LINK LINK | 1 for each link |

**Your Deals searches.**

| Ask | Plan |
| --- | --- |
| What came in from my searches today? Show the price next to the usual price. | Every plan |
| Save the two cheapest and hide the rest. | Every plan |
| Start a search for Toyota Tacomas under $20,000 near Austin. Show me before you save it. | A Day Pass (free, 24 hours) or a paid Deals plan |

**The listings you sell.**

| Ask | Plan |
| --- | --- |
| What should I ask for a 2015 Nissan Altima with 112,000 miles near Dallas? | Markets Team ($249 a month) or Scale |
| Track this listing of mine: LINK | Markets Team ($249 a month) or Scale |
| Which of my tracked listings ask more than the usual price? | Markets Team ($249 a month) or Scale |

## What it costs

The connection is on every plan. Deals and Markets prompts cost nothing on top of the plan. Marketplace prompts spend credits: 1 for a page of listings, 1 for each listing read, 1 more for a usual price. A read that gets no answer is free.

Example: one search, then the three best listings read with their usual price, is at most 1 + 3 × 2 = 7 credits. After the free ones, 5,000 credits are $8, or 25,000 a month are $39. [See all plans](https://crawlbench.com/pricing?utm_source=github&utm_campaign=facebook-marketplace-mcp).

## Settings

- **Products:** you pick Deals, Markets and the Marketplace API when you approve. Change them or disconnect any time under Chatbots in Crawlbench.
- **Your yes:** a new search shows a preview first, and a delete asks you to confirm. The chatbot never writes to a seller and never buys.
- **No browser to sign in with?** An agent can send a Marketplace API key (Keys and billing in Crawlbench) as `Authorization: Bearer` to `https://api.crawlbench.com/v1/marketplace/mcp`. That address has the Marketplace tools only.

## Common errors

| It says | What to do |
| --- | --- |
| You've used your 100 free credits | Add a top-up or pick a plan with the link in the message. |
| Facebook did not answer | Ask again in 30 seconds. It cost nothing. |
| Your Free account has no searches yet | Pick a Deals plan with the link in the message, or ask with a Marketplace prompt instead. |
| Your chatbot can use Markets on Team and Scale | That prompt needs one of those Markets plans. |
| The tools do not show up | In Crawlbench open Chatbots and check that the product is ticked. |

## Help

Open an issue here, or [write to us](https://crawlbench.com/contact?utm_source=github&utm_campaign=facebook-marketplace-mcp).

Not affiliated with Meta or Facebook. [MIT licence](LICENSE).
