# Produce a FOOTHYPE tactical football episode

## Research the match first

- Build a cross-verified FACTS.md before you write any script and record scorers with minutes, expected goals, possession, big chances and other match facts only when two sources agree.

- Treat the user supplied timestamps as the authority for a clip and ask for them or wait for them instead of hunting through subtitles or a frame scan.

- Measure the reference flow first and use the Ruang Taktik Germany 5-0 Netherlands episode as the pacing benchmark with an event about every 5.7 seconds, hard cuts and a short brand flash at segment joints.

- Verify a manager or coach identity and current job only from a current web source and never by recognising a face in a frame.

- Take match statistics from FotMob and gather rumours only from open web sources.

- Build a one minute sample from the research and wait for the user verdict before you assemble a full episode.

## Write causal narration with verified identities

- Explain why each goal happened and label each error MAJOR or MINOR instead of describing only the sequence of play.

- Identify a player by shirt number, name, match context and commentator only when the identity is certain and use the shirt number alone when it is not.

- Cross-check every player label and zone against a source frame before you render it and correct a label at once when the frame shows a different player in that position.

- Use authentic football idiom in the script and keep all on-screen text in English.

- Record narration with Edge TTS en-GB-RyanNeural in plain delivery and add a performance map so pitch rises and falls with emphasis instead of staying flat.

- Open every episode with the recorded welcome line over celebration footage before the hook narration and write the line as Welcome to Footy Hype, the home of tactical football breakdowns, so the voice says Footy Hype while the on-screen brand stays FOOTHYPE.

- Add the bridge line Right, let us dig in, after the opening and before the analysis starts.

- Do not offer a child voice and do not pitch shift the narrator because no true child voice exists in the Edge catalog and the pitch shifted sample was rejected.

## Assemble with the settled visual grammar

- Mix the Broadcast News Package as the packaging base with Sports Telestrator as the in-footage analysis layer and follow the Lemo-Opuscar library rules for those styles.

- Keep no static graphic on screen for more than 10 seconds anywhere in an episode and aim for no full static longer than 5 seconds by adding a staged build, a footage cut or a graphic change.

- Add a graphic event every 3 to 6 seconds and an animated transition at every segment joint.

- Freeze the decisive frame first, draw the zones, lanes and labels on the still, and resume the footage only after the tactical explanation finishes.

- Show exactly one scoreboard on screen, cover a native broadcast bug with an opaque chip at the top left and keep credits at the bottom left.

- Draw zones, lanes and labels in true ground perspective and project them from pitch metres through a per-freeze camera homography.

- Use a manager nameplate strip for a formation reveal and never use a coach photo cutout.

- Add a player data card in the closing act before the end card.

- Burn in English subtitles that match the narration exactly.

## Source footage safely and mix the audio cleanly

- Use user supplied highlights first and source additional same-match footage only when a missing moment needs it.

- Require two independent identity markers for every external clip or photo and treat a missing clip as acceptable while a wrong-match clip is a total failure.

- Break every live-speed run with a freeze, a telestrator drawing, a tactics board or a data page and never leave live-speed footage running uninterrupted, because the nine uninterrupted runs in Ep1 were all claimed while freezes, telestrator drawings, boards and data pages drew no claim.

- Do not rely on any safe length for live footage and do not mirror, speed shift, crop, add a border, use picture in picture or add grain to evade detection, because those tricks do not prevent a claim and detection evasion is a policy violation that can end a channel.

- Upload the finished episode as unlisted first and check it for claims before you publish it publicly.

- Remove all audio from highlight footage outside a designated goal clip before you build the bed because highlight audio can contain broadcast commentary that collides with narration.

- Give each goal one full clip with its original commentator at natural volume, pause narration fully with at least 0.5 seconds of breath on both sides, and chop the clip with the same visual breaks as other live footage.

- Mix only narration and an instrumental bed outside a designated goal clip, keep the bed near minus 26 dB and the master near minus 14 LUFS, duck the bed 10 to 12 dB under narration and keep slow motion segments silent.

- Never let narration overlap another voice or the bed and check the full audio timeline for collisions before delivery.

## Check the master before delivery

- Export with faststart so phones can play the file and also render a lightweight 480p version near 5.3 MB when the master buffers on a phone.

- Watch the master frame by frame and listen to the full audio yourself before you deliver it and fix any label error, text collision, scoreboard duplication or audio collision you find.

- Deliver the sample or the episode only after that personal check passes and keep the earlier rejected version only as a reference for what not to repeat.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [YouTube](https://www.youtube.com/) for official match highlights and for verifying the identity and source of a clip before you use it. Carry the match, the teams, the date and the moment into the browser task and verify the clip shows that same match.

## Alternatives for better results

- Use a 2D tactics board for a moment with no usable footage because the board is a fully owned asset and avoids a wrong-match clip.

- Use a hybrid structure with a footage hook, a board section, a frozen footage frame and a board section showing how the play should have gone when footage alone cannot carry the analysis.

- Hold later episodes at light stages until the sample grammar is approved because a full assembly built on an unproven grammar costs a rebuild.
