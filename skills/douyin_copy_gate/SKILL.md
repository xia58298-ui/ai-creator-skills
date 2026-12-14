# Douyin Control and Copy Gate

## Run the control before you answer

- Open the master control skill with `muse.skill_search` before you answer any Douyin question.

- Read the sub skill files that match the task type instead of relying on memory.

- Name the main skill and the collaborating skills for the task before you write the answer.

- Run each relevant check in order and record a pass or a fail for each check.

## Show the full report

- Print the full control report at the top of the answer with the task type and the main skill.

- List the collaborating skills and the execution order in the report.

- List each check you ran with its result and the evidence you used for that result.

- Do not replace the report with a brief note that the skills have passed.

- Put the conclusion after the report so the user can see the check before the answer.

## Stop when the control fails

- Stop and state which check failed and what is missing when any check does not pass.

- Ask the user for the missing material or confirmation instead of finishing the task.

- Do not mark a downstream step complete when an upstream check has failed.

## Stop before you write Douyin copy

- Treat Douyin copy and music as owned by the user until the user explicitly reverses that decision in the current conversation.

- Scan a planned answer for a Douyin title, body, pinned comment, topic list, or song name before you send it, even when the answer is a status list, a reminder, or a recap.

- Remove any such Douyin draft from the answer before you send it, and do not move it into another platform section as a workaround.

- Do not push a default song for a Douyin post, and do not suggest a song when the user has not asked for one.

## Report the pending item without drafting it

- Report only the platform, the outfit or topic, the scheduled time, and the current status of a pending Douyin post.

- State plainly that the copy, the topics, and the music are for the user to add in the app.

- Offer only the work that stays with you, such as a face and image check, an image prompt, a schedule check, or a data review.

- Ask the user for the copy when you need it to check a post, instead of writing a replacement copy yourself.

## Keep the other platforms separate

- Apply this gate to Douyin only, and do not extend it to Xiaohongshu or X copy unless the user sets the same rule there.

- Keep a Douyin item out of a Xiaohongshu or X answer when it would carry Douyin copy with it.

- Treat a new Douyin task, a new reminder, or a request for a status list as no reason to lift the ban.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer to run the control on a draft image set and return a score for each check.

- Ask the user to confirm the main skill when two skills could lead the task.

- Offer a face and image check against the verified identity set when the user sends a new Douyin image.

- Offer a schedule and data review when the user asks what is due next, instead of filling the gap with copy.
