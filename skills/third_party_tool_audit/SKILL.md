# Audit a Third-Party Tool or Tutorial Before Use

## Set the audit boundary first

- State the boundary before touching the item. Read source and documentation only, log in no account, run no program from the item, and install no dependencies until the audit concludes and the user decides.

- Ask for the complete link when a repository or tutorial link arrives truncated. Do not substitute a search result for the item the user meant, and say plainly when a found page failed a safety check so the user can weigh the item themselves.

- Separate what the item can solve from what it cannot. Name the user's actual blocker first, such as a server side eligibility gate or a memory merge, and check whether the item addresses that layer or only the interface around it.

## Audit the source statically

- Pull the source into an isolated workspace folder and read it without executing it. Record the version and commit audited so a later revisit can audit the change instead of starting over.

- Trace every network destination in the code. List the domains the tool contacts, what data each request carries, and whether cookies, tokens or credentials travel to any address beyond the service they belong to.

- Check credential storage in code rather than in claims. Find where tokens, passwords and session cookies are stored, whether the storage is encrypted, how backup passphrases are derived, and whether sync traffic is encrypted end to end with the relay holding only ciphertext.

- Compare default switches in code against the documentation. Check telemetry, auto approval of permission requests, device control, local servers and browser extension permissions, and report each place where the code default differs from what the documentation states.

- Read update and extension paths as part of the audit. Verify how update packages are checked, which permissions an extension requests, and whether extension files match the repository source.

## Check the shipped build against the source

- Verify that downloadable builds come from the public source. Read the release pipeline for modules injected from private repositories at build time, compile time server addresses and closed components, since clean public source cannot clear a binary that contains code nobody can read.

- State what the audit cannot prove. Name the unaudited parts plainly, such as a closed module or an unnamed proxy site, and give the verdict as a limit on use rather than a safety guarantee.

- Report the sound findings with the same precision as the risks. Encryption that holds in code, local only bindings with token checks and verified update hashes all belong in the report, so the user decides on the whole picture.

## Audit tutorials and access methods

- Extract the tutorial steps before judging them. Read the post text, author replies and comments for the method skeleton when a video or page is blocked, and ask the user for the one core action when extraction stalls.

- Separate the risks of each step. Credentials entered through an unnamed third-party page carry account theft risk, shared codes from strangers can expire or be revoked, and a method built on misrepresenting region conflicts with truthful account information.

- Refuse the unsafe form and offer the safe form when one exists. A code the user legitimately holds entered on the official domain is a different act from a code copied from comments through a proxy page, and the audit should say which form it is clearing.

## Decide the trial boundaries

- Keep the user's main account out of every unaudited or partly audited client. A main account carries mail, files and connected sessions, and a trial belongs on a spare or low value account with device control, sync and telemetry switched off before any login.

- Present the decision as a short set of routes with the audit verdict attached. Offer the official route that solves the underlying problem without the tool, and let the user choose between dropping the item, parking it until a stated condition changes, or trialing it inside the boundaries above.

- Respect a park exactly as stated. Stop raising the item, and re-audit incrementally against the recorded version and commit before any install or login when the user reopens it.

- Apply the same discipline to skill collections. Review the structure read-only, flag scripts and anything that changes global rules, present a candidate list with what each skill teaches, and install only the skills the user selects.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- Use [GitHub release documentation](https://docs.github.com/en/repositories/releasing-projects-on-github/viewing-your-repositorys-releases-and-tags) for how releases and tags map to repository states. Carry the repository link the user supplied into `browser.browse`, and verify which release assets exist and which tag each asset was built from before comparing a build against source.

## Alternatives for better results

- Build the audited source locally from the reviewed commit when the user wants the tool without the unaudited shipped parts. A local build keeps the code inside the audit boundary, at the cost of the closed features the official build adds.

- Solve the underlying blocker through the official route in parallel with the audit. An official export, appeal or supported client often removes the need the third-party tool was brought in for, and the audit then decides a convenience question instead of a rescue.

## References

- `skill.yaml` beside this file holds the skill name, description, measurement baseline and review date. Open it with `muse.read` when checking the skill scope or whether its review date has arrived.
