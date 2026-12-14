# AI Short Video Self Check

## Keep the face true to the verified reference

- Use only a reference photo the user supplied as the identity source for a generated person.

- Never feed an AI generated frame back as the identity reference because drift compounds with each reuse.

- Compare sampled frames against the reference photo for face shape, eyes, hair and outfit before delivery and regenerate from the original photo when the face has drifted.

- Judge the face enlarged, never at thumbnail size, and check face shape, eyes, lips and jaw at full size before you call the face consistent.

- Blur the face out of any scene reference frame before you use it, because the frame face can override the identity photo.

- Extend a clip by snapshot continuation first and check the seam frames on both sides of the join for a head angle jump.

- Regenerate a continuation only with the original verified photo beside the last frame when snapshot continuation jumps and check the seam again before delivery.

## Check the finished video before delivery

- Measure the finished file yourself and report its real duration, resolution, aspect ratio and frame rate against the request.

- Sample frames through the whole video and check face, outfit, background, text and watermark consistency in each sample.

- Watch and listen to the whole finished video at full size before delivery, and tell the user the one risk you found.

- Measure audio loudness as mean and peak decibels and report the numbers instead of calling a track silent from listening alone.

- Check music, picture, frame rate, clarity, transitions and slow motion in one pass and fix every failure before delivery.

- Deliver only a finished publishable file and do not re-edit a finished video because a new prompt makes a new video.

- Keep revisions within three per video and treat a fourth revision as a sign the brief or the method needs a fresh start.

## Sync cuts and music to the beat

- Identify the music tempo and the exact beat times before you place cuts when music drives the edit.

- Place each cut on a beat and keep the error within 0.03 seconds when the music sets the rhythm.

- Use a reference video only for its music tempo and movement when the user supplies one and keep the supplied face, hair and lighting unless the user asks for a change.

- Keep a no music version ready for a platform where copyrighted music cannot be used.

## Handle generator limits and multi outfit changes honestly

- Freeze the prompt and check credits and cost with the user before you start a generation that cannot be cancelled, and state the spend plainly.

- Do not change a prompt value without asking when a limit blocks it, and stop at the first failed version when a model limit keeps failing the face.

- Tell the user when the generator cannot meet the request for resolution, duration or aspect ratio and give the real output values.

- Convert aspect ratio with blurred fill only when that preserves the picture and say what conversion you used.

- Change outfits on one clean base video by post production compositing instead of splicing separately generated segments.

- Place each outfit element by hand, make each element disappear in order and check the change frame by frame at full resolution.

- Check for a forced watermark after download and remove it only when the user approves that step and report any faint mark that remains.

## Available connectors

- [Runway](/opt/hatch/connectors/runway_mcp/CONNECTOR.md) for generating and editing video and images and for upscaling media.

- [vidIQ](/opt/hatch/connectors/vidiq_mcp/CONNECTOR.md) for finding standout short videos and reading channel analytics when you plan the next video.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for a more conservative reference photo when a generator blocks a reference for compliance.

- Offer a simpler single outfit video when a multi outfit idea keeps drifting across segments.

- Test one new format with a short post and let its views and completion decide whether to repeat it.
