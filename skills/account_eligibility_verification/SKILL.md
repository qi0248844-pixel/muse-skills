# Diagnose Account Eligibility, Region and Code Blocks

## Map the block before acting

- Restate the outcome the user wants and name any deadline the official offer page sets. Verify the deadline on the official page and count the remaining days from the current date before promising a pace.

- List every eligibility condition as its own item before checking any of them. Cover account age or identity verification, region and country match, payment profile and payment method, account type, and any third-party verifier the offer routes through.

- Run read-only status checks first with `browser.browse`. Open the official status pages, submit nothing, upload nothing and change no settings, and carry the exact account identifier into the task so the check lands on the right account.

- Report each condition as confirmed, blocked or unconfirmed from what its page actually showed. Treat a page that gives no reason as unconfirmed, and never infer the cause from one signal alone.

- Separate an access block from an offer block. Say plainly when completing offer verification would not by itself fix a separate access error on the same account, so the user does not expect one fix to clear both.

- Check region, payment and real-name gates before recommending registration or recharge for an external service. Surface each gate the service imposes, such as a supported country list, a local payment method or identity registration, before sending the user to sign up or pay.

## Diagnose region and platform access blocks

- Verify the actual download or entry button for the user's platform before sending the link. Open the download page with `browser.browse` and read the button the page really offers, since a page can describe desktop apps for two platforms while showing a download button for only one of them.

- Treat a store or download page opening without a region notice as no proof about login eligibility. A store page can carry another region in its parameters, and the login check inside the app is a separate gate from the download.

- Run a differential test before advising reinstalls or network changes. When another account signs in on the same device and network while the user's account is refused, the block sits on the account side, and reinstalling, changing network or switching store route will not clear it. Say so plainly and stop sending the user through those steps.

- Compare the two accounts variable by variable to isolate the refusing signal. Ask only for country-level facts from each side, such as the account country shown, the phone country code and whether the plan is free or paid, and read the exact refusal wording to separate a market eligibility refusal from an age check or a password error.

- Keep IP location, account primary location, billing currency and account country as four separate signals. None of them establishes where the user lives, and a primary location can be inferred from the network the account is used on.

- Ask for the actual residence country before drafting any region appeal or correction. Draft the appeal toward the residence the user states, never toward an inferred country, and void and rewrite a draft at once when the stated residence contradicts the country it names.

- Check the provider market list against the stated residence before promising an appeal outcome. Residence in a market where the product or platform is not offered cannot be appealed open, so offer the working alternative route instead, and reserve the correction appeal for residence in a supported market.

- Warn the user to sign the comparison account out after a differential test on their device. A device paired or signed in under another account routes the user's files and chats into that account.

## Check identity fields before sequencing verification

- Treat account profile fields such as birthday, name and country as account records, not as verified facts about the user. Never state the user's age or birth year from an account field.

- Ask one document match question at the first diagnosis, before any verification step that compares against documents. Ask whether the account name and birthday match the user's ID and supporting documents exactly, and accept a yes, a no or an unsure without asking the user to send the values in chat.

- Sequence a profile correction first when the fields differ or the user is unsure. Order the work as correction, then provider age or identity verification, then region and payment alignment, then the third-party verifier last.

- Warn about correction side effects before the user saves. Changing a birthday can affect age-restricted services, and a corrected date below the provider minimum age or below an offer age threshold changes the plan, so confirm the threshold question before the save rather than after it.

- Tell the user to keep documents such as a student ID card in hand until the official verifier step. Decline any offer to send a document in chat by redirecting to the official upload page.

## Diagnose phone and email code blocks

- Read the exact screen wording before naming a cause. A fee page, a code entry page, a spinning page and a too many attempts page are four different blocks, and each one changes the next step.

- Verify every bypass claim against the provider's official documentation before recommending it. Treat a fee or eligibility page the server issues by number, country or carrier as server decided, and do not present changing network, device or reinstalling the app as a way around it unless the provider documents that route.

- Check which code channels the current flow actually offers before sequencing them. In app codes on a signed in device, email codes, SMS codes, voice call codes and passkeys each have their own eligibility, and a channel that exists for signed in accounts may never appear during a brand new registration.

- Read an email code message by its exact wording. Wording that asks the user to verify an email address to sign in points to a login email setup flow, and it does not by itself prove that an account already exists or that the email route will complete a new registration.

- Separate a code the provider has not sent from a code the carrier has blocked. When a fee page gates sending, no code will arrive until that gate clears, and when codes were sent but never arrived, paying a fee does not fix carrier interception.

- Run the free carrier checks before any paid step when sent codes do not arrive. Ask the user to check spam and blocked folders, confirm international SMS reception is enabled, and ask the carrier to allow the provider messages, and read the code page heading to confirm where the code was sent.

- Limit retries to protect the number from rate limits. Allow one resend after the page countdown finishes, then stop and set a cooldown of about a day after repeated attempts, because further retries can lengthen the lock.

- Verify the registration entry point on each surface before promising it. Open the web or desktop version read-only with `browser.browse` and report the sign in methods it actually shows, since many services allow new account registration only in the mobile app.

- Check purchase constraints before recommending a new SIM or eSIM for code reception. Confirm whether the user's phone takes a physical card or eSIM and which region model it is, which identity documents the carrier accepts for registration, the keep-alive rules and cost, and any risk of long-term use outside the carrier home region, and ask for the device and document facts before naming a card to buy.

- Warn against temporary and rented virtual numbers for account registration. Numbers that rotate to the next renter can hand account recovery to a stranger, and many providers reject or later ban them.

- Keep codes inside the official app or page. Ask the user to enter each code only there, never in chat, and remind the user to mask the middle digits of the phone number before sending a screenshot of an account page.

## Register and harden a new account

- Check for a prior incomplete registration attempt before starting a new one. Provider sign-in notifications, an existing session or a half-finished signup can mean the account already exists in part, and resuming that attempt avoids a duplicate or a mismatched binding.

- Confirm the binding identity before submitting any OAuth registration. A saved login can autofill a different account than the one the user intends to bind, and the binding decides which account signs in later, so stop before submission and let the user choose the binding account. Expect a saved login to lock the email field, and hand the browser to the user when only they can change it.

- Read back the submitted username and display name immediately after registration and compare them with the chosen ones. A signup suggestion or autofill can substitute a different handle than the one agreed, so check the rename rules and any rename cooldown on the provider page before promising a fix, and let the user decide whether to keep or rename.

- Tell the user at registration time when an OAuth created account has no native password. The identity provider password is not the new account password, sign-in runs through the OAuth button until a native password is set, and repeated attempts in the password field can trigger attempt limits.

- Verify which surfaces offer hardening before promising it. Check the web settings pages for profile editing, password and two-step entries, since some services offer them only in the mobile app, and name the app steps the user must finish there.

- Sequence hardening in dependency order and say what each step unlocks. Bind and verify the email first, then set the native password, then enable two-step verification with email and an authenticator app. Uncheck a pre-checked phone option first when the user's numbers receive the provider messages unreliably, and finish by reviewing trusted devices.

## Run user-only steps without stalling

- Name the steps only the user can perform at the start of the sequence. ID photos, selfies, profile date entry, payment methods and document uploads stay in the user's hands on the official pages.

- Offer the live browser takeover once for a user-only step, with the single click or entry named precisely. State what the page should show after the step so the user can report the result in one reply.

- Switch route after a takeover returns with the page unchanged. Do not repeat the same takeover instructions, and instead give the direct official link for the user's own browser and guide one step at a time from what the user reports seeing on that screen.

- Treat handing back browser control as no evidence of completion. Recheck the page state read-only before claiming progress, and say plainly when nothing was entered, saved or submitted.

- Ask for a missing fact only when the current step needs it. Carry unknowns such as an exact school country as open items, name the later step that will need each one, and do not re-ask for it at steps that do not need it.

- Present one decision at a time with `muse.create_options` when the next step is a clear choice. Keep the options to the immediate step, such as starting verification or pausing, rather than stacking every remaining decision into one message.

## Verify each fix and close the loop

- Recheck the dependent status pages read-only after each user step. Confirm the change took effect, such as an offer page now showing a verification button, before moving to the next condition.

- Report the remaining blockers with the evidence for each one. Name the page that showed the state and what it left unconfirmed, so the user can see why the sequence sits where it does.

- Update the sequence when new information reorders it. Restate the new order in one short list and drop steps the new information makes unnecessary, instead of continuing the old order out of momentum.

- Stop at document and payment steps and hand them over cleanly. Give the official page, the exact fields the user will meet there, and the result wording to report back, then wait for that report before rechecking.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- Use the provider's official status pages for every check and user step. Find them through the provider help pages with `browser.search` when the offer page does not link them directly.

- Use [Google Account age verification](https://myaccount.google.com/age-verification) for Google cases where age status is in question. Verify whether the page shows a completed state or asks the user to choose a verification method, and never click a method for the user.

- Use [Google Account personal info](https://myaccount.google.com/personal-info) for Google cases where a profile field may mismatch documents. Verify the field the account holds, and let the user make any correction themselves after the threshold warning.

## Alternatives for better results

- Map each condition to a status page through the provider's official help page when the offer page gives no reason. The help page lists the conditions the offer checks, and pairing each one with the page that shows its state turns a silent block into a checklist the read-only checks can settle.

- Give the direct official link alongside the first takeover offer when the user is on a phone. The user can pick the route that fits their screen, and an unchanged takeover return then costs one step instead of two.

- Check the third-party verifier requirements from its official page before the user reaches it. Knowing which fields and document details the verifier will compare lets the correction step fix every mismatch in one pass.

## References

- `skill.yaml` beside this file holds the skill name, description, measurement baseline and review date. Open it with `muse.read` when checking the skill scope or whether its review date has arrived.
