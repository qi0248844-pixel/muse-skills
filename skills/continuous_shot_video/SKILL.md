# Generate a Single Continuous Shot Video

## Lock the shot spec before generating

- Write the shot spec as a short checklist before you call `media.generate_video`. Cover the duration, the aspect ratio, the camera path, the subject action, the ambient motion that must stay alive, and the actions the subject must not perform.

- State every fixed camera parameter as its own constraint. Name the focal length, the height and the angle as fixed when the user fixes them, and name the forbidden moves one by one, such as no push in, no pull back, no zoom and no cut.

- Describe the start state and the end state of the frame in words. Say what fills or blocks the frame at the first second and what must be visible by the end, so a reveal or a crossing has a target to hit.

- Carry character and costume locks into the prompt text. Describe the face, hair, outfit and any element that must not appear, in words specific enough to rebuild the design without a second reference image.

- Change only the element the user names when iterating. Keep the locked head, face, hair and costume wording identical across attempts and remove rejected elements instead of redesigning the whole figure.

## Generate from one first frame

- Start from a single first frame image that already holds the opening composition. Choose the frame that shows the start state exactly, including anything that must occlude the subject at the opening.

- Lock the first frame style before generating video when the frame still needs style conversion or tone work. Follow `animation_style_conversion` so the frame is checked against the user-chosen anchor for medium, tone and uniform color before it becomes the shot opening.

- Treat the single image route as the default first attempt. Observed runs show multi image attempts failing while single image attempts succeeded, and the cause is unconfirmed, so treat this as an empirical workaround rather than a proven limit.

- Move extra reference material into the prompt text instead of attaching it. Turn a character sheet, a costume reference or a set reference into concrete descriptive sentences the generator can follow.

- Keep the prompt in one consistent voice. Remove any sentence that contradicts the camera spec, such as a closer framing request beside a fixed focal length, before you send it.

- Ask for exactly one continuous shot with no cuts. Repeat the camera path once as a positive instruction and once as the list of forbidden moves.

## Recover from a failed generation

- Do not resend an identical request after `media.generate_video` fails. Change the request shape first, starting by reducing it to the single strongest first frame image.

- Shorten the prompt to the locked spec when a retry fails. Cut decorative detail before you cut a camera constraint, a subject lock or a forbidden action.

- Retry once with the reduced request. Name what you changed between attempts so the user can judge the next step, then move to the segment fallback below when the deliverable allows one, or report plainly when it does not.

- Finish around a segment that keeps failing when the deliverable is assembled from separately generated segments. Replace only the failed segment with a slow push over its approved keyframe, keep the narration, music and segment order intact, and label the result as a fallback rather than a fully dynamic take.

- Keep the failed segment reference images and keyframes with the project files. An approved regeneration of that segment can then swap in without rebuilding the segments the user already approved.

## Check the take before delivering

- Verify the delivered file against the spec checklist. Confirm the duration, the resolution and the aspect ratio from the file itself rather than from the request.

- Inspect the opening and closing frames and at least one middle frame. Check that the start state holds, that any reveal lands on time, and that the framing at the end matches the fixed camera spec.

- Watch for camera drift the prompt forbade. A slow approach after a reveal, a reframing toward the subject or a focal change counts as drift even when the move looks smooth.

- Report the caveats you find instead of overselling the take. Name a closer than specified framing, a character design generated from words rather than built from the user's own sheet, any ambient motion that stopped, or a segment replaced by a keyframe push, and say whether the story still reads complete with that caveat.

- Deliver the playable video file as the result when the user asked for a video. Do not substitute a storyboard, keyframe images or a written production plan for the take.

- Ask the user to judge the flagged caveats before regenerating. Regenerate only the element the user rejects and keep every approved element locked.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate a short test take at the target duration before committing to a long render. A brief take exposes camera drift and framing problems at lower cost.

- Build the first frame with extra room in the direction of the camera move. Headroom in the frame keeps a fixed focal length from cropping the subject as the shot travels.

- Try a connected video generation connector through `muse.connector_search` when the native route keeps failing on the same spec. Keep the same locked checklist so the results stay comparable across routes.

## References

- `skill.yaml` beside this file holds the skill name, description, measurement baseline and review date. Open it with `muse.read` when checking the skill scope or whether its review date has arrived.

- [Convert Animation Artwork and Derive Production Sheets](~/workspace/custom-skills/animation_style_conversion/SKILL.md) holds the style conversion method for a first frame that still needs style or tone work. Open it with `muse.read` before locking such a frame.
