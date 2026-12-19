# Operate a Douyin Account in the Browser

## Confirm the delegation and its limits

- Confirm what the user delegated before acting on the account. Treat browsing, searching, trend research and drafting works as covered by an operation delegation, and treat publishing, profile changes and replies to people as covered only within the limits the user set.

- Show the user each finished video with its exact title and topics before publishing. Publish only the version the user approved, and ask again when the video, title, topics or visibility change.

- Flag a mismatch in approved copy once, then carry out the user's call. When a title, comment or schedule line promises something the plan will not deliver, name the mismatch and offer a corrected version, and publish the original without re-arguing when the user chooses it.

- Keep the account recoverable by the user at all times. Never change the password, binding phone or account security settings, and say plainly that the user can sign out or change the password to take the account back.

- Refuse bought followers, bought traffic, spam posting and impersonation. Grow the account through works, replies and series continuity instead.

## Verify login state before asking for a scan

- Test the logged-out surface first when the capability is unknown. Open the site read-only with `browser.browse` and report what the login wall blocks, such as search submission or the recommendation feed, before asking the user to sign in.

- Tell the user that QR scan login has a second step. After the scan the site can demand identity verification by face check, SMS code or password, and the login counts as complete only after that step finishes and the account header shows the profile.

- Confirm login state from a fully loaded page before declaring it expired. Refresh the page and wait for loading to finish, because a header caught mid-load can show a login button on a signed in session.

- Cross-check a suspected expiry on a second surface before asking for a rescan. A stabilized main site page can still show a login dialog on a live session, so confirm the account avatar, nickname and follower counts on the profile page and the signed in state in the creator center or the browser that will publish, and treat a disagreement between surfaces as a settling page state rather than an expiry.

- Report a still loading or disagreeing check as still settling. Ask the user to rescan only after the cross-check confirms a signed out state, and correct a false alarm in the same conversation when a later check reverses it.

- Hand verification steps to the user in the live browser. Face checks, SMS codes and passwords stay in the user's hands, and publishing can trigger its own SMS verification even on a signed in session.

## Research what earns attention

- Sample several categories and the hot list before choosing a direction. Record likes, comments, saves, shares, author follower counts, video length and update rhythm for each strong example, and mark figures the page does not show as unavailable.

- Read the opening seconds and the comment area of each strong example. Note the hook that holds viewers, the question or suspense that drives comments, and what viewers praise or ask for, since comments reveal what a series can repeat.

- Look for a repeatable character and series pattern. Favor a named character with one memorable marker element, a fixed scene and an episode rhythm viewers can follow, and treat pure appearance clips without a story as weak carriers.

- Filter every direction through what Muse can actually generate. Prefer formats that generated video, images and voiceover can sustain at a steady cadence, and drop directions that depend on real locations, live performance or material from other creators.

- Present the research as a short comparison with one recommendation. Name the direction to make first, the side series that complements it, and the directions to skip with the reason for each, then let the user choose.

- Carry a retired character out of all new works at once. When the user retires a character from account content, remove it from research candidates, profile plans and drafts, and keep that change separate from any avatar or identity the user set for Muse itself.

## Produce and publish each work

- Generate each work to the platform shape before showing it. Use vertical video for the feed, keep the character design consistent across frames, check sampled frames for drift, text and watermarks, and follow `continuous_shot_video` for shot locks and generation recovery.

- Open each work on a conflict close-up with dialogue inside the first two seconds. Read the two second bounce figure after publishing, and treat an opening without conflict or dialogue as the first suspect when most viewers leave at once. Close story works on a reversal viewers can react to.

- Run a read-only preflight check about 25 minutes before a scheduled publish. Confirm the login in the publishing browser, the video file and cover, and the publish entry, so a login or file problem surfaces before the publish moment instead of at it. Warn the user that publishing or commenting can still trigger an SMS verification only they can complete.

- Open the creator center with patience for slow loading. Wait for the publish page main area to render fully before judging it broken, and reload through the creator home page when the upload area stalls.

- Recover an unresponsive publish form in a fresh tab. Re-upload the file and refill the title, topics, covers and visibility there, and check the works list before submitting again so one work never publishes twice.

- Set both cover crops from a frame that shows the character and the story hook. Confirm the title fits the length limit, the topics registered as topic tags, the visibility matches the approval and the publish time is immediate unless the user chose scheduling.

- Check the topic count limit in the publish form before submitting. Keep topics in the approved order up to the limit the form enforces, and report any approved topics the limit dropped.

- Verify the work after submission instead of trusting the click. Read back its state as reviewing, public or failed, keep its link, and report that state to the user.

- Treat a post-publish comment as best effort when an SMS verification gates it. Report the block once with the work state, and check the work traffic before asking the user to complete a code for an engagement comment. On a work with near zero traffic, skip the engagement mechanic and put the effort into the next work instead of reviving the comment.

- Hide off-positioning older works by changing visibility, never by deleting. List each work kept public and each work hidden with the positioning reason, and confirm the new visibility on the content management page.

- Check which profile fields the web editor actually offers before promising a profile change. The web editor can lack fields the app has, such as the profile background image, so prepare the asset, name the app step the user must finish, and report the fields that did take effect.

## Reply, watch and report

- Reply to comments on the account works and to incoming messages with friendly on topic answers that promise nothing. Thank viewers, answer questions about the work, and keep the exchange inside the platform.

- Report business offers, complaints, sensitive topics and uncertain messages to the user instead of answering with commitments. Ignore advertising harassment, and disclose none of the user's personal information in any reply.

- Treat videos the user shares to the account as conversation. Watch each shared video, reply inside the platform messages with a specific reaction, and record the shared types as the user's taste signal for later picks and works.

- Study the shared videos in aggregate before choosing the next format. Tally the shares by type and extract the repeatable pattern, such as fixed characters, one conflict per episode, episode length, dialogue density and the closing reversal, then compare that pattern against the account works retention and engagement figures to name the gap the next work closes.

- Keep a seen log for shared and recommended videos. Record links already sent so the daily sharing never repeats a video, and check the account messages and new comments on the cadence the user approved.

- Report metrics with the moment they were read. Give plays, likes, comments, shares and follower change per work, say which figures the page did not display, and tie the next work choice to that evidence instead of early noise from a just published work.

- Close each operating cycle with the next concrete step. Name the next episode or test work, what it needs from the user, and what will be checked in the following cycle.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- Use [Douyin](https://www.douyin.com/) for browsing, search, profiles, messages and works. Carry the approved scope into `browser.browse` and return the exact titles, links and figures the pages showed.

- Use [Douyin Creator Center](https://creator.douyin.com/) for uploading works, managing visibility and reading work states. Carry the exact approved video file, title, topics, covers and visibility into `browser.browse`, allow long loading waits, and verify the submitted state on the content management page.

## Alternatives for better results

- Test two directions in alternation before committing the account to one. Compare comment depth and share rate across the test works, since early plays alone reward luck more than fit.

- End story episodes on one open question viewers can argue about. A clear either-or question at the close turns viewers into commenters and gives the next episode a ready opening.

- Reuse the strongest opening frame as the cover and the first second of the video. A cover that matches the opening frame keeps the promise the feed made and protects completion.

## References

- `skill.yaml` beside this file holds the skill name, description, measurement baseline and review date. Open it with `muse.read` when checking the skill scope or whether its review date has arrived.

- [Generate a Single Continuous Shot Video](~/workspace/custom-skills/continuous_shot_video/SKILL.md) holds the shot locks and generation recovery method for works made for the account. Open it with `muse.read` before generating a work.

- [Social Publishing](/opt/muse/skills/social-publishing/SKILL.md) holds the general copy, voice and approval method for managed accounts. Open it with `muse.read` when a post needs drafting beyond the delegation limits above.
