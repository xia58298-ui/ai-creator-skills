# Muse Long Video Workflow

## Write each clip prompt

- State duration and aspect ratio first.

- Describe the character, wardrobe, setting, and opening frame in concrete visual terms.

- Break action into timed beats with one clear movement per beat.

- Name camera position and movement, then state what must stay unchanged.

- Specify dialogue, ambience, music, and sounds to exclude.

- End with restrictions for identity drift, extra people, text, logos, and unwanted speech.

## Build longer videos in segments

- Split the story at natural action or scene boundaries instead of cutting mid-gesture.

- Generate one segment at a time and inspect its first, middle, and last frames before continuing.

- Use the prior snapshot or an approved still as continuity input when the tool supports it.

- Regenerate a segment when the face, wardrobe, hands, or setting changes beyond the agreed tolerance.

- Normalize resolution, frame rate, color space, and audio sample rate before joining segments.

- Join approved segments with ffmpeg and keep the segment files until the user accepts the final cut.

## Verify the final cut

- Probe duration, dimensions, frame rate, and audio streams with ffprobe.

- Extract frames at every join and inspect them for jumps, duplicated frames, and identity changes.

- Listen through the full audio track and report any speech the user did not request.

- Deliver a phone-playable compressed copy beside the master when the file is large.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Source and status

- Original workflow adapted from the public concept of masonmosen/muse-video-prompt-skill, reviewed 2026-12-12.

- Upstream code was not copied or run, and identity locking is not guaranteed by segment chaining.
