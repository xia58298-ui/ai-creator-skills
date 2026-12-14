# Read Blocked X Links Through a Self-Hosted Node

## Try the browser once and name the block

- Open the X link in the browser and read the post text, author, and date before giving up on it.
- Treat a 403 or login block as a browser block, not proof that the post does not exist, and say which block you hit.
- Do not ask the user for a screenshot before trying an authorised fallback route.

## Start the node and prove it

- Use only a proxy or node the user owns or has explicitly authorised you to use.
- Start it through the user's documented local command or service. Do not hard-code a private address, port, credential file, or subscription link in a public skill.
- Verify that traffic really leaves through the node before fetching. Report only that verification passed or failed; do not publish the exit address unless the user asks for it.
- Never print, copy, commit, or share node credentials, subscription links, private keys, or client configuration files.

## Fetch the link through the node

- Fetch the X link through the authorised proxy, using remote DNS resolution when the proxy supports it.
- Parse the returned page for the post text, author, and date, and keep the original X URL in the answer so the user can open it.
- State plainly when the fallback also fails, then ask the user for a screenshot instead of guessing the post content.
- Respect platform terms, rate limits, and access controls. Do not use this workflow to bypass a paywall, private account restriction, or other access control.

## Keep the browser limit clear

- Browser tasks may run in a separate environment and may not be able to use a local node. Never promise to route a browser task through it unless that capability has been verified.
- Use the node only for authorised reads. Keep posting, liking, following, and other account actions on the normal browser path.
- Tell the user which path read the link, browser or node, so the result stays checkable.

## Alternatives for better results

- Ask the user for a screenshot when both paths fail, and say what each path returned.
- Offer to save the post text to a file when the user wants to keep a long thread for later reading.
