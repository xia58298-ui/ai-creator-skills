# FFmpeg One Sentence Editing

## Turn the request into an edit plan

- List source clips, target duration, aspect ratio, caption needs, music, and export quality before rendering.

- Probe every source for duration, dimensions, frame rate, rotation, and audio streams.

- Choose cuts at speech pauses or action boundaries and keep a written edit decision list.

## Render safely

- Work on copies and write each render to a new filename.

- Normalize clips before concatenation when codecs, sizes, frame rates, or audio layouts differ.

- Burn captions only from a checked subtitle file and keep a sidecar subtitle file when possible.

- Limit loudness jumps between clips and check the beginning, joins, and ending by ear.

- Export H.264 video with AAC audio and fast-start metadata for phone playback unless the user asks for another format.

- Offer a 4K export only when the source quality and target platform justify the larger file.

## Verify before delivery

- Probe the output and extract frames at the start, each join, and the end.

- Check caption timing against speech and look for cropped faces or text.

- Report the actual duration, dimensions, and file size from the finished file.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Source and status

- Original ffmpeg workflow written as a lightweight alternative after reviewing the public description of jub0t/Concat on 2026-12-12.

- Concat itself was not installed, so its timeline interface and local AI models are not available through this skill.
