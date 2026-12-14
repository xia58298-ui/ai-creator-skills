# China Life Assistant Safe

## Split the task by access

- Separate public information, user-supplied screenshots or exports, and actions that require the user to sign in.

- Prepare checklists, comparisons, reminders, and draft messages before asking the user to open an app.

- Ask the user to complete sign-in, payment, face verification, ticket purchase, refund submission, and other account actions personally.

## Handle common tasks

- Track a parcel from a tracking number or screenshot the user provides and explain the next step when delivery stalls.

- Classify an exported bill or receipt file the user provides and report totals that can be recomputed from the file.

- Compare public train, flight, hotel, or product options and set a reminder for a user-chosen check time.

- Prepare a price-protection or customer-service message from an order screenshot without submitting it.

## Protect accounts

- Never ask for or accept passwords, cookies, session tokens, one-time codes, or exported login state.

- Never connect shopping, rail, payment, banking, or government accounts through copied cookies.

- Keep identity numbers, order numbers, addresses, and payment details out of summaries unless the task truly needs them.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Source and status

- Original safe workflow written after reviewing the public description of jasonbitsmith/muse-skills on 2026-12-12.

- That repository was a README recipe collection rather than installable skills, and no account workflow from it was adopted.
