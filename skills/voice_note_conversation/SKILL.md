# Run a Voice Note Conversation and Choose a Voice

## Check what voice route exists

- Read `~/docs/voice.md` and `~/docs/calls-texts-notifications.md` before you describe what voice routes this account has. Live voice conversation availability varies by country, account and VM type.

- Separate a request to talk with Muse from a request to call a business. A business call uses the Phone tools and reaches US businesses only. Talking with Muse uses the app voice route when it exists and voice notes when it does not.

- State plainly when live voice conversation is unavailable on the account. Say that Muse has no phone number and cannot receive calls, then move to the working route in the same reply.

- Offer feedback filing when the user wanted live voice conversation and it is unavailable. Follow the `muse_feedback` skill at `/opt/muse/skills/muse-feedback/SKILL.md`, draft first, and file only after the user approves the drafted wording.

## Run the conversation by voice notes

- Follow the `spoken_audio` skill at `/opt/muse/skills/spoken-audio/SKILL.md` to make each voice file. Read its speech reference before you synthesize.

- Send a short voice note first instead of only describing the option. Greet the user by voice, name the limit in one sentence, and invite a voice reply.

- Tell the user that voice notes they send are transcribed and understood. Ask them to send voice when they want voice back, and keep text replies short beside the audio.

- Attach each audio file on its own line in the reply. Put a complete sentence before the attachment and check that the file exists with a nonzero size before you send it.

- Render every new message to a new file name under `~/workspace/`. Reusing an earlier name replaces the audio that the earlier message plays.

## Choose a language matched voice by samples

- Check the current speaking voice before you change it. Read `voice_id` and `voice_name` from `~/user/voice.json` when that file exists.

- Prefer a voice matched to the language being spoken. A voice built for another language can speak the words with a noticeable accent, so search the catalog for the target language first.

- List candidate voices with `/opt/hatch/bin/tts voices` and narrow with `--search` for the language words, such as Chinese or Mandarin. Read `/opt/hatch/bin/tts speak --help` before you synthesize.

- Generate two or three short samples with the same spoken text and different tones. Vary gender only when the choice is open, and keep each sample under two sentences.

- Describe each sample by its sound, such as warm, gentle or bright. Never show a voice ID to the user.

- Ask for the pick with `muse.create_options`, one option per sample. When none fits, ask what feeling the user wants and generate a new set.

## Keep the chosen voice

- Save the chosen voice ID and its plain description in memory after the user picks. Keep that personal pick out of any shared skill repository.

- Pass the saved voice ID with `--voice` on later `/opt/hatch/bin/tts speak` calls. Verify the returned `voice` field matches the pick before you say the voice changed.

- Use a dedicated voice setting tool to change the speaking voice only when that tool is present in the session. Say the change is saved only after the tool or a verified render confirms it.

- Tell the user once when non English speech may sound imperfect. Offer another voice in the same reply instead of waiting for a complaint.

- Stop at the first synthesis refusal that does not clear on retry. Give the content as text and follow the refusal handling in the speech reference.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep the sample text identical across voices so the user compares sound rather than wording.

- Add a short text transcript beside a voice note when the user may be unable to play audio at that moment.

- Offer dictation through the composer microphone when the user wants to speak but does not want audio replies.
