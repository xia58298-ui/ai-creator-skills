# Douyin 16-Skill Control Gate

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

- Apply this gate to Douyin questions only and keep other platforms separate.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer to run the control on a draft image set and return a score for each check.

- Ask the user to confirm the main skill when two skills could lead the task.
