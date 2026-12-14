# Preserve Motion In Live Photos

## Detect the Live Photo at ingest

- Inspect the incoming file and check whether it is a Live Photo with a paired motion file before you edit or export it.

- Treat a still image extracted from a Live Photo as a different file from the original and never present it as the same result.

- Ask the user to resend the original file when the motion part is missing and state plainly that a still image cannot restore the motion.

## Export a motion preserving file

- Extract the motion part and remove the watermark on the motion file itself so the movement stays in the output.

- Export the result as a video file such as mp4 when the destination cannot play a native Live Photo and name that limit to the user.

- Keep the original file unchanged and work on a copy so the user can compare the result with the source.

## Verify motion before delivery

- Play the exported file and check that the subject moves through the clip before you call it a Live Photo result.

- Sample frames from the start middle and end and confirm the motion is present in each sample.

- Deliver the motion file itself and do not substitute a static JPG or PNG even when the still frame looks clean.

- State the one limit of the export such as loss of Live Photo album behaviour when you hand over an mp4.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer the native Live Photo pair when the user needs it to play in the iPhone Photos app instead of a shareable video file.

- Offer a short mp4 preview beside the full motion file when the user only needs to check the watermark removal quickly.
