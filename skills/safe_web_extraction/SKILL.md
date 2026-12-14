# Safe Web Extraction

## Choose the lightest route

- Use built-in search and page reading first for public pages.

- Use a direct public API, RSS feed, sitemap, or downloadable dataset before writing a crawler.

- Ask for the exact pages and fields before collecting anything at scale.

## Respect access boundaries

- Stop at a login wall, paywall, captcha, bot check, or explicit access denial and report the boundary.

- Never use stealth browsing, fingerprint spoofing, proxy rotation, cookie reuse, or challenge solving to get restricted content.

- Check the site terms and robots guidance when collection is repeated or large.

- Keep request volume close to ordinary human use and stop on a rate limit.

## Produce clean output

- Save the source URL, retrieval date, title, and extracted fields with every record.

- Convert article-like pages to Markdown and repeated records to a table with stable column names.

- Deduplicate by canonical URL and flag missing or conflicting fields instead of filling gaps by guesswork.

- Quote only short excerpts and link back to the source for the full text.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Source and status

- Workflow adapted in original wording after reviewing the public description of D4Vinci/Scrapling on 2026-12-12.

- Scrapling itself was not installed, and its stealth or Cloudflare bypass features are deliberately excluded here.
