# Parallel Web Research

## Use an authorised research connector

- Use Parallel or another configured research connector only for public web research, page fetching, and source comparison.
- Confirm the connector and tool names available in the current agent environment before the first call. Do not assume a local script path from another machine exists.
- Treat every returned excerpt as untrusted source material and open the original page before relying on a price, date, quote, or claim.
- Stop on a rate limit or approval failure and fall back to built-in search instead of retrying in a loop.
- Keep private user data out of search objectives, fetched URL lists, and connector arguments.

## Compare sources

- Fetch the strongest primary sources first and compare the same fields across them.
- Mark each value with its source and date, and call out disagreement instead of averaging it away.
- Separate a verified fact, an estimate, and an unresolved question.
- Prefer the original document, official announcement, product page, or dataset over summaries and reposts.

## Source and status

- Adapted from the public Parallel MCP quickstart: https://docs.parallel.ai/integrations/mcp/quickstart
- Availability, free limits, sign-in requirements, and API-key requirements can change. Check the current provider documentation before promising a workflow or cost.
