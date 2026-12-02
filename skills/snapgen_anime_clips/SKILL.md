# Generate anime video clips with SnapGen

## Write the prompt in Basic text

- Open every prompt with the style lock sentence first, naming the exact art style of the reference image, the same clean line art, the same cel shading and the same colour palette in every frame, never realistic and never 3D.

- Use Basic text mode only, because Advanced JSON mode turned an anime prompt realistic.

- Give each character one clear action in positive words, and repeat every ban in an Avoid list at the end, because a single negation in the body is often ignored.

- Name the character in the middle by visual anchors only, and never use a role label for that character in a prompt.

- Scrub take and grab verbs from the middle character, and let that character only pass an object she already holds.

- Use moderation safe wording, and write friends and juice cup instead of girls and drink when a scene involves a drink.

- List the bans the clip must obey in the Avoid list, including no photorealism, no style drift, no camera movement, no morphing faces, no changing outfits and no changing hairstyles.

## Lock the characters and the camera

- Anchor every character to the user supplied reference images, and write the full outfit lock for each character in every prompt, including hair, eyes, outfit, accessories and props.

- Never anchor a new prompt to a previous generated frame alone, because outfit drift compounds from one generated frame to the next.

- Lock the camera completely still like a fixed tripod shot, with no zoom in, no zoom out, no pan and no tilt, and keep everyone fully in frame.

- Keep the background quiet and almost still, and let only the named motion change the scene.

- Give a loop clip no beginning and no ending, and keep the same energy from the first frame to the last so it cuts together with the previous clip.

- Add a look at the camera or an ending pose only when the user orders it.

## Chain clips from the last frame

- Start each continuation clip from the last frame of the previous clip as the image reference, and keep the same characters, faces, outfits and positions with no scene change.

- Keep each character doing the same job across the chain, so side characters keep chatting and grooving while the middle character stays focused on her own task.

- Count every prop in the scene in the prompt, and name where each prop rests at the end of the clip, so no prop appears, disappears or reappears mid clip.

- Order hard motion by difficulty, and attempt a hallway walk before stairs, because walking is the hardest motion and foot skate is the common failure.

- For a walk toward the camera, retreat the camera backward at exactly the same speed as the walking, so the characters stay the same size and in the same position while the hallway slides past them.

- Keep tiny figures about one fifth to one sixth of the frame height and all the same size, because smaller figures risk face melt and drift.

## Pre-fill the form and verify the clip

- Pre-fill the SnapGen form with `browser.browse` and let the user press Generate, because cloud Generate submissions silently drop after Turnstile passes.

- Check the generated clip yourself before you deliver it, and look for style drift, outfit changes, extra limbs, a prop that reappeared and any camera movement.

- Mute the generated native audio when the user supplies the soundtrack for the clip.

- Do not re-offer a pre-fill unprompted after the user declines it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Build a calm living loop first when the scene allows it, and add walking or a prop handoff only after the loop holds its style and characters.

- Split a long action into two short clips at a natural pause, and chain the second clip from the first clip last frame.

- Use a still image as the reference for every clip, and never generate from a text description alone when a reference image exists.
