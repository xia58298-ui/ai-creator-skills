# Complete AI Image Prompt Delivery

## Ask one question then deliver a complete prompt

- Ask the user one question first to confirm the task type, such as a makeup change, an outfit change, a scene change, an expression change, or a new set, and wait for that answer before you write the prompt.

- Deliver the prompt as one complete copy-ready version that covers quantity, reference roles, identity lock, fixed facial features, hair, makeup, earrings, accessories, clothing, pose, scene, image specifications, prohibitions, and acceptance criteria, and do not leave any item blank for the user to fill in later.

  - State that only one image is generated and forbid a four panel or nine panel grid.
  - Name each reference by its role and keep identity, clothing, makeup, and expression separate.
  - Fix the facial features in the prompt, including face shape, brows, eyes, nose, lips, and pupils.
  - Name the pose, the scene, the image ratio, the framing, the light, and the texture, and name what is forbidden.

- Never deliver only the changed sentence or a fragment and ask the user to merge it, because a partial delivery forces the user to add one missing element per turn.

- Never invent an element that is not in a reference or in the user request, such as an accessory, a necklace, a hairstyle, or a background detail, and never present an invented element as if the user had asked for it.

- Never default a major variable such as the outfit, the scene, or the expression when the user has not chosen it, and mark any assumed value as assumed and confirmable before delivery.

## Keep references few and roles separate

- Use at most three reference images, normally one for identity, one for clothing or background, and one for makeup or expression, and describe every other detail in text.

- Feed only one expression reference at a time, because feeding two expressions in one generation mixes them into neither one.

- Use only a reference photo the user supplied as the identity source, and never feed an AI generated frame back as the identity reference.

- Keep the free model first for a test, and move to a paid model only after the composition and expression are right, and state the paid cost in credits before you start a generation that cannot be cancelled.

- Change only one variable per test, and when a face drifts, fix only the face by strengthening the identity reference and the real skin wording, without changing clothing or scene at the same time.

## Check cost and limits before you hand it over

- Check the copy against the platform limits the user already stated before you hand over copy-ready text, including at most five Douyin hashtags and at most twenty characters for a Xiaohongshu title, and count them yourself before delivery.

- State the source for any checkable fact you assert, such as an artist name, a version, a price, a timezone, or a ratio, and mark an estimate as an estimate when you have not checked it.

- Never judge resolution from a chat compressed copy, and never deliver a re-encoded derivative made from that copy as if it were publishable, because the copy is lower resolution than the original the user holds.

- For a video prompt, require eyes open and looking at the camera through the whole clip and eye contact in the first frame, and state that a wink is one brief moment and not the expression for the whole clip.

## Verify the image enlarged before you pass it

- Judge the face enlarged against the current verified identity reference before you call an image a pass, and check face shape, eyes, lips, jaw, and skin texture at full size.

- Normalise for makeup and angle before you call drift, and compare bone structure such as nose, brows, eye distance, and eye shape, instead of using blush, lip fullness, or apparent face width as drift evidence when the makeup is heavier or the head is tilted.

- Say plainly when you are unsure after the enlarged check, and ask the user instead of passing a doubtful face or calling a good face drifted.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a close-up first to lock the face, then use that close-up as the identity reference for the full body image, when the full body image keeps drifting.

- Offer to split one large change into two smaller generations, such as a makeup test first and an outfit test second, when a single prompt keeps mixing the changes.
