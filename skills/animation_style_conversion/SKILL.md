# Convert Animation Artwork and Derive Production Sheets

## Lock the anchor and the medium

- Identify the anchor image the user chose for the scene or character. Treat its composition, tone and colors as the reference every later edit is compared against.

- Separate the drawing medium from the style words. A hand drawn feel can mean drawing on paper or digital pen tablet drawing, and the two produce different surfaces.

- Ask which medium the user means when a style word leaves it open and the choice changes the surface. Name the two media in the question so the answer settles it in one reply.

- Pass the user's request wording to `media.generate_image` as written. Put the medium, the anchor locks and any correction the user has already made into the `Context:` block, since the request depends on them.

- Name what the chosen medium excludes as well as what it includes in that block. Digital pen tablet drawing means a clean digital canvas with pen pressure line variation and no paper texture, grain or speckles.

- Replace a style element everywhere when the user corrects it. Remove the superseded element from the `Context:` block and from your description of the style, and do not reintroduce it in a later edit.

- Change only the element the user names in each iteration. Keep the composition, character design, costume and approved colors locked while that one element changes.

## Edit tone without drifting from the anchor

- Adjust one tone variable at a time. Change lightness, saturation or contrast in separate steps, in a small increment, so a fix for darkness does not silently push saturation with it.

- Compare each result against the anchor, not only against the previous edit. View the two at the same size and check that named colors still read as themselves.

- Stop the chain when an edit makes the result worse. Restore the anchor exactly, discard the rejected edits, and do not offer the rejected variants again.

- Report tone drift you find in your own check before the user has to. Name which variable moved too far, such as saturation rising while lightness was the only requested change.

## Derive production sheets literally

- Do the literal sheet operation the user asked for. Line art means lines only with no color blocks or grey fills. A color draft with lines keeps the line work over flat color. A color only draft removes the line work entirely and carries every form with color boundaries.

- Ask one short clarifying question when a terse production term could name two different deliverables. Ask before building anything extra around the term.

- Deliver the requested sheet first. Treat palette cards, color specification cards and single view crops as separate extras, label them as extras, and never let an extra stand in for the sheet that was asked for.

- Check the details the lines were carrying when you remove line work. Restore divisions, patterns and facial features that matter as color shapes, and flag any detail that still simplifies.

- Clean stray texture and faint draft lines out of extracted line art. Keep pattern lines readable enough to color from, and say when a pattern line reads thinner than the rest.

## Choose the extraction route and check it zoomed

- State the extraction tradeoff before choosing a route. A redraw can smooth line quality but can drift the face, hair and headwear design, while pixel extraction holds the design exactly and inherits the source compression artifacts. Present both outcomes when the user asks for smoother lines without design change, and let the user pick the route.

- Check a reference line art against the original design before treating it as an extraction. Compare the face, hair parting and strands, headwear shape and emblem, and belt pattern at full size. Smoother lines with changed design details mark a redraw, and adopting it as the production baseline can break continuity with shots already finished.

- Never call an extraction fixed without a zoomed check of the delivered image. Inspect line continuity and missing lines at full size, including colored lines on colored garments and faint segments the source compression weakened, not only dark lines.

- Check the color draft at the same zoom for fragmented regions and split tones. Merge near identical color regions the extraction cut apart, and treat one face or garment region carrying two tones from a source gradient as a defect to unify.

- Verify a redraw against the locked design element by element before presenting it. Confirm the face, hair, headwear emblem and belt match the original, and disclose any emblem or pattern the redraw dropped even when the paired color version carries it.

- Follow `line_color_extraction` for the pixel extraction method itself. Use this skill for the route choice, the design lock and the delivery check around that method.

## Check color before delivering

- Give every garment and region one uniform flat hue. Reject mottled or blended color that leaves the reader unsure what color the region is.

- Verify each hue against the source image or the anchor. Watch for drift toward a neighboring hue, such as black shifting to navy or a muted red turning bright, and correct it in the `Context:` block on the next user-approved attempt.

- Inspect faces, hands and small props at full size after a style conversion. Conversion drifts first in facial features and in headwear, belt and jewelry details.

## Present the result

- Show the image and state what changed and what stayed locked. Keep the account to the elements the user can judge.

- Name the caveats your check found instead of overselling the result. Say when a face reads more stylized than the source, when texture reads stronger than asked, or when a detail simplified.

- Ask one short question about the single judgment you need. Name the flagged caveat in the question so the user can answer with a correction instead of choosing from a menu.

- Keep the approved version identifiable and the rejected versions out of the way. Carry only the approved sheet and its style locks into later shots and sheet derivations.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Derive single view reference images from an approved multi view sheet before generating later shots. One clean reference per view carries the design into `continuous_shot_video` work better than the full sheet.

- Sample the anchor colors and reuse them as named values in the `Context:` block when hue drift repeats. Named values hold a costume color steadier across attempts than a color name alone.

- Ask the user to pick the anchor before a tone iteration when two versions both look plausible. One chosen anchor ends drift chains that comparing against the last edit keeps alive.

## References

- `skill.yaml` beside this file holds the skill name, description, measurement baseline and review date. Open it with `muse.read` when checking the skill scope or whether its review date has arrived.

- [Extract Line Art and Color Draft by Pixel Processing](~/workspace/custom-skills/line_color_extraction/SKILL.md) holds the pixel extraction method for line and color drafts. Open it with `muse.read` before running a pixel extraction.
