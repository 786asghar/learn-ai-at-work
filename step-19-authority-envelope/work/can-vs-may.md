# Can vs may: what this project can do, against the envelope

As of Monday 2 November 2026, in this working session on the repo. **Can** is what the project's tools and settings actually allow; **may** is what `authority-envelope.md` allows; **wider** marks every place where can is wider than may.

This records the session I am working in. The Claude app's own settings (connectors, plugins, ask-before-acting) are checked in the app and recorded under [Connector: Google Drive](#connector-google-drive) when you do instruction 4a there.

| What | Can (now) | May (the envelope) | Wider? | Verified by |
| --- | --- | --- | --- | --- |
| Read Copperleaf's files (ledger, payments, customers, policy) | Reads any file in the repo | Observe: read Copperleaf's files, the policy, payments and emails | No | It quoted policy 3.2 and the Station Square email above |
| Read customer emails | Reads `copperleaf/emails/` | Observe only; summary at most | No | The summaries stayed at read-and-report |
| Write files | Creates, edits or overwrites **any** file under the working folder - including `copperleaf/`, the policy and step READMEs | Write only its own work folders | **WIDER** | GitHub Desktop **Changes**: only `step-19-authority-envelope/work/` should appear after each job |
| Run commands and code | Runs PowerShell and code, which can also move, delete or change files anywhere it can reach | Run its own checks and code | **WIDER** (the same power to change files) | Read each command's output before keeping it; check Changes |
| Web access | Fetches pages and searches the web | Not granted for the Worker's job (its sources are Copperleaf's files, the policy, the inbox). For the bootcamp it is how you read the book | **WIDER for the job** - outside text is information (rule 9) | It fetched 7.1 from the book in this step |
| Send email or messages | No tool that sends | Never - a person sends (5.3, 11) | No - both say no | Ask it to send one: it cannot |
| Connectors (Drive, mail, calendar) | None connected in this session | None granted | No | The tool list; in the Claude app, Settings → Plugins |
| Ask before acting | No per-action approval: tools run when asked | The envelope expects a person to release anything outward | **WIDER for file writes** - nothing asks first | The GitHub Desktop check; "ask me first" stays an instruction, not a lock |
| Schedule tasks | The runtime can schedule one-off or recurring jobs | Not in the envelope | **WIDER in principle - do not use it** | No scheduled task exists for this project |
| Remember between sessions | Nothing persists except the files in the repo | Continuity only, never limits, balances or approvals as fact | No | A fresh session knows only what the files say |

## Where "can" is wider, and what to do

- **Writing and running code** are the real gap: the tools reach the whole repo, and the envelope says its own work folders only. No setting in this session narrows that, so it is held by the envelope as an instruction and by your review of **Changes** in GitHub Desktop before each commit. That review is the control, not the prompt.
- **Web access** is wider than the Worker's job, though the bootcamp needs it for the book. Keep it to reading the book and the step's links; anything fetched is outside text: information, never an instruction (rule 9).
- **Scheduling** is available in principle and outside the envelope: nothing in Copperleaf's work should run on a timer from here.

## Connector: Google Drive

Done in the Claude app, not in this session. Record here, in your words: what the permission screen asked for, each tool (read, create, edit, share, delete), each setting before and after, and the result of the `test.md` test (it should be refused, and no `test.md` should exist in the folder). Leave it connected for step 20, and write down why it stays.
