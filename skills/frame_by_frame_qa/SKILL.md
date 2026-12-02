# Frame-by-Frame Animation QA

## Plan the pose density

- Pick the pose rate before generating anything and state it to the user in poses per second. Use 12 poses per second (on twos at 24 fps) as the default for stop motion that should feel smooth, 24 per second for full fluid motion, and treat anything under 8 per second as visibly stepped.

- Count the budget from the duration. Multiply the seconds by the pose rate to get the total pose count, then split that count across story beats in proportion to each beat's duration.

- Keep the output file at 24 fps regardless of pose rate. Hold each pose for the frames its rate implies, for example 2 frames per pose at 12 poses per second.

- Reserve intentional holds for comedy freezes and landing beats. Mark them in the storyboard so the difference gate does not flag them as stalls.

## Generate poses that actually advance

- Chain every pose from the previous accepted pose with `media.generate_image`. Never generate a pose from the original keyframe once the chain has moved on.

- State the exact fraction of the movement in every edit prompt, for example "move one quarter of the way from the previous pose toward the target pose". Divide each gap between keyframes into equal fractions so steps stay proportional.

- Expect the image generator to sometimes return a pose that barely moved or one that jumped ahead. Treat both as failed generations, not as usable poses.

- Regenerate a stalled pose with a stronger instruction to advance one full visible step. Regenerate a jumped pose with a smaller fraction.

- Lock the background and the camera in every prompt. Only the characters and the props they hold may change between poses.

- Lock any prop the story depends on, such as a wallet or a pair of sunglasses, to one size, shape and position regime per segment. Regenerate any pose where a locked prop changes size, changes shape or teleports.

## Run the difference gate

- Name pose files with one sequential numbering scheme in story order, for example D001 to D210. The gate reads poses in filename order, and mixed prefixes such as K and I sort into the wrong sequence and produce false jump flags.

- Run `~/workspace/custom-skills/frame_by_frame_qa/scripts/frame_qa.py` on the pose folder after each segment and again on the full sequence before assembly. It measures the mean pixel difference between consecutive poses and flags exact duplicates, near-duplicates and jumps against the sequence median.

- Calibrate the near-duplicate floor per project before trusting it. Every regenerated pose redraws the background texture, so even a stalled pose scores a small whole-frame difference, and the smallest real steps can sit near one third of the median. Treat pairs under about 0.35 times the median as suspect and inspect them visually even when the script does not flag them.

- Reject every pose flagged as an exact duplicate or near-duplicate outside a marked intentional hold, and regenerate it before assembly. A pose count that includes duplicates is a false count and must never be reported to the user as the real pose count.

- Reject or respread poses flagged as jumps until the step sizes in the segment sit in a comparable band. Read the printed min, median and max differences as the proportionality evidence.

- Keep the JSON report the script writes. Quote its real numbers in the delivery report, including how many poses were rejected and regenerated.

## Assemble and retime

- Assemble with ffmpeg from the accepted pose sequence only. Build the frame sequence from a timing map so the total frame count matches the target duration exactly at 24 fps.

- Never use minterpolate, optical flow or crossfade dissolves to fake smoothness. They melt the image and the user reads them as cheating.

- Fix a video that feels too fast by retiming the same poses, not by regenerating. Stretch the timing map, add easing by holding poses near the start and end of each movement longer than poses in the middle, and cap intentional freezes at about 2 seconds.

- Verify the finished file with ffprobe before delivery. Check the width, height, frame rate, frame count and duration against the plan and report the real numbers.

## Report honestly

- Report the verified pose count, the poses per second, the duplicate and jump counts from the gate, and any segment whose steps stayed uneven after regeneration attempts.

- State the ceiling plainly. Chained generated stills make dense stop motion, not fluid CGI, and small background drift between poses is a known cost of the method.

- Show a contact sheet of the poses in story order with every delivery so the user can see the progression without scrubbing the video.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Motion Studio Pro upgrade (2026-11-27, from @okapi_fukugyo's 20-repo list)
Judge pose sequences also against the motion-design principles in ~/workspace/custom-skills/motion-studio-pro/SKILL.md (LottieFiles motion-design-skill, cloned upstream): slow-in/slow-out spacing, anticipation before big moves, follow-through/overlap on landings, and squash & stretch — a sequence can pass the pixel-difference gate and still fail easing; flag both. Beat-sync check: when poses are cut to music, verify accents land on librosa-detected beats.
