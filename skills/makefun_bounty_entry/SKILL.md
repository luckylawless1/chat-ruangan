# Enter a make.fun bounty

## Connect and read the bounty first

- Connect with makefun login, send the approval link, and wait for confirmation.

- Read the bounty page and kit skill file, and note prize, deadline, limits, and judging mode.

- Read opens_at from the kit competition.yaml before you plan any build work.

- Treat a listing status of open as unreliable, and check opens_at instead.

- Compare opens_at with the current time before you spawn a builder.

- Never create a repository, start a recording, or write code before opens_at.

- Record bounty id, account handle, deadline, and limits in the workspace notes.

- Ask the user for the concept and keep the final submit decision with the user.

## Build inside the required session

- Start the kit recording before you write any code, and keep the recorder in the foreground.

- Never start the recorder detached, because it dies silently and leaves work unwitnessed.

- Build the entry in a fresh repository inside that recording, and write code there.

- Write every content file by hand inside the recorded session in small calls.

- Never generate a large data file, import it from a prior version, or rewrite a whole file at once.

- Never leave a starter entrypoint byte-identical to the starter, and write it from scratch.

- When a coordinator opened the session, attach the user verbatim order with the prompt file flag.

- Do not prepare code before the recording starts, because it earns almost no authored credit.

- When a subagent built a bundle entry, select the builder usage row yourself, re-bundle, and submit it yourself.

## Supervise a delegated build

- Own every delegated build, and poll each builder for progress at regular intervals.

- Verify the repository and the recording directly when you poll, and check the work matches the brief.

- Take over or respawn the builder when it stays silent, or when the recording has died.

- Set a takeover point well before the deadline, and finish or verify the entry yourself.

- Require a final report with repository state, recording state, and local check result.

## Recover from parallel batch failures

- Stagger repository creation when many builders run in parallel, because GitHub refuses bursts.

- Wait and retry a refused repository creation with a longer pause, and schedule a resume.

- Finish a rate limited batch in the main session when delegated builders keep hitting the limit.

- Treat a kit security execution risk flag as a stop on that repository and session.

- Ask the user for one fresh go-ahead when a flag halts a build, then finish in a fresh workspace.

- Never submit from a repository that a flag loop has touched.

- Verify a watch report that the API key is invalid with a direct quota call first.

## Revise, test, and submit with approval

- Warn the user before revising a recorded entry that an in place edit fails the authored check.

- Get explicit approval to rebuild from scratch in a fresh repository inside a new recording.

- Never edit any repository file after you seal a recording.

- Keep the last valid submission untouched until the replacement is verified.

- Playtest the entry in a real browser, record the check result, and fix failures first.

- Show screenshots and test results before you ask to submit, and submit only after approval.

- Remember that the most recent submission becomes the final entry, with daily and total limits.

- Keep every claim code private and never repeat one to anyone else.

- Read the kit rules for badge lines, license file, and signature requirement before you submit.

- Check the license file carries the exact SPDX line the kit requires before you submit.

- Pass the keypair flag when the kit says rewards are escrowed and the submit asks for a signature.

- Check whether the account can submit now, and read entries made, entries left, and the hard limit.

- Treat an entry quota reached message as a reputation quota for this competition only.

## Reproduce the grader and the thinking checks before you submit

- Run the entry exactly as the grader runs it, using the kit command, a fresh process, no internet, and the time limit.

- Check which libraries the grader image provides, and write the entry with only those libraries.

- Use only the standard library when the kit does not install a dependency.

- Run the entry as an unprivileged user when the grader does so, and confirm exit code zero.

- Never delete the output folder itself, because the grader may mount it, and empty its contents one file at a time.

- Run the grader simulation twice and confirm both runs exit zero with byte identical output.

- Bundle every builder session that wrote the entry, including the original and any revision session.

- Write every line of code inside a recorded or bundled session and never clone inside a builder session.

- Make a genuine revision in a revision session when a check asks for revision, and bundle that session with the original.

## Verify the server checks before you claim success

- Check the submission status on the server after you submit, and read every server check.

- Report a submission as valid only after all server checks pass.

- Treat a thinking_in_window failure as work created before opens_at, and rebuild after the opening.

- Tell the user at once when a check fails, name the failed check, and propose the concrete fix.

- Report only the server status and the result date, because make.fun shows no live rank.

## Available connectors

- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Websites

- Visit make.fun for bounty pages, kit downloads, and submission status, and verify deadline, limits, and entry status there.

## Alternatives for better results

- Submit a working early version first, then improve it in a fresh recording before the deadline.

- Keep at least one submission of quota in reserve for a final fix.
