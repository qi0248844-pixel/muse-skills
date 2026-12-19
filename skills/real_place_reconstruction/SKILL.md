# Reconstruct a Real Place From Maps and Shared Material

## Ground every position in imagery before drawing

- Gather ground truth before drawing anything. Collect satellite or aerial imagery of the exact address or intersection, map photos of the place, official render boards or plans, and any photos or videos the user shares. Treat text facts such as site area, building counts and founding dates as background that never establishes a layout.

- Identify the parcel on the imagery by a distinctive feature, such as a colored running track, a pool or a roof shape, and cross-check it on a second map source. Note the imagery date when a source shows it, since an older aerial can predate the current buildings and show empty land where the place now stands.

- Read positions off the imagery instead of filling them from a typical layout. Settle which side each major element sits on, the orientation of long buildings and sports fields, the gate positions and the roads they open to, and the main axis through the site, and mark every element the imagery does not show as schematic rather than placing it by plausibility.

- Zoom into the aerial or satellite image and trace each building against it before finalizing a plan version. Check stand lengths, annex positions, courtyards and connecting corridors against the zoomed image, since a plan drawn from memory of the imagery misplaces exactly those details.

## Separate position evidence from function labels

- Keep position and function as two different claims with two different sources. Imagery settles where a building stands and how large it is, and it rarely settles what the building is for.

- Number the main buildings on the aerial image and ask a user who knows the place to label each number with its function. Offer the numbered image so the user can answer in one short reply, and mark numbers the user skips as unconfirmed.

- Record a conflict between the user's function label and a label in shared material as an open reconfirmation. Show both labels with their sources and let the user settle it, instead of silently overwriting one with the other.

- Read building names off photos and shared videos with care. Zoom into name boards and gate signs, and flag a name reading as uncertain when the characters are partly legible, since a misread name propagates into every later label and tour point.

## Treat shared material as primary evidence

- Watch or view everything the user shares for the place before redrawing. Extract the frames that show layout, gate fronts, building names and interior passages, and reply through the channel the user shared on when they expect the conversation to continue there.

- Rebuild the plan from the shared aerial material when corrections accumulate. Replacing a guessed plan with one traced from the shared imagery ends the patch cycle faster than moving one building at a time on the old plan.

- Say plainly which shared items could not be opened. Ask for a title or another copy only when the item matters, and drop items the user says to ignore.

## Confirm the plan, then build and inspect

- Present the layout plan with verified elements and schematic elements labeled differently. List what changed from the previous version and which source settled each change, so the user can check positions against their own knowledge.

- Win the user's position confirmation on the plan before building in 3D. Treat a confirmation of positions as the gate for the build, and keep function labels the user has not settled marked as changeable in the build.

- Inspect the finished 3D build as a visitor before delivering it. Walk the tour points and check that name signs read correctly from the back as well as the front, that labels face their tour points, that passages meant to be walkable are not blocked by collision, and that the aerial view keeps the whole site in frame in portrait orientation.

- Name the checks only a real device can settle, such as photo saving and touch control feel. Deliver the build with those checks stated instead of claiming them verified.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- Use [Gaode Maps](https://www.amap.com/) for satellite imagery, place photos and road layout for places in China. Carry the exact place name and address or intersection into `browser.browse`, switch to the satellite layer, and verify the parcel by a distinctive feature before reading positions from it.

- Find a second map service for the same place with `browser.search` and use it as a cross-check. Carry the same address into `browser.browse` and compare gate positions and surrounding roads against the first source.

## Alternatives for better results

- Ask the user for an aerial photo or a shared video when map imagery is old, low resolution or missing the interior. One user supplied aerial settles relative positions that several text sources cannot.

- Build the plan as a labeled page the user can open beside the aerial image. Side by side comparison surfaces misplaced buildings faster than a written list of positions.

- Keep a short open items list for facts imagery cannot settle, such as a canteen exterior or a tower function. Carry the list into the build as labeled schematics so one unresolved fact never blocks the confirmed positions.

## References

- `skill.yaml` beside this file holds the skill name, description, measurement baseline and review date. Open it with `muse.read` when checking the skill scope or whether its review date has arrived.
