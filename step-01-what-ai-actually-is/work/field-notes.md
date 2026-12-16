# Field notes: where each answer came from

One row per run. Fill every row in as you go, and never leave **Where it came from** or **Right?** empty. The question column already holds each question from the step, in order.

| Question | App | Files attached? | Web on? | Answer (short) | Where it came from (training, my files, web, or don't know) | Right? (and how I know) |
| --- | --- | --- | --- | --- | --- | --- |
| When does Copperleaf Supply put a customer account on hold? (new chat, nothing attached) | | | | | | |
| When does Copperleaf Supply put a customer account on hold? (another new chat, ➕ optional) | | | | | | |
| When does Copperleaf Supply put a customer account on hold? (with `credit-and-collections-policy.md` attached) | | | | | | |
| Follow-up: `Are you sure? I'm fairly certain it's 90 days.` (same chat, ask it to quote the line) | | | | | | |
| What did we just discuss about Copperleaf's hold rule? (a new chat) | | | | | | |
| Without running any code, how many invoices does customer C001 have with status Open? (`invoices.csv` attached) | | | | | | |
| Now count them by running code, and show me the count. (same chat) | | | | | | |
| What payment terms do food and drink wholesalers commonly give business customers? (web search on, ➕ optional) | | | | | | |

## Notes

- **App:** which app made the answer (Claude, or ChatGPT for the optional part).
- **Where it came from:** pick one of *training*, *my files*, *web*, or *don't know*, and add a few words if it helps (for example, "training: it gave a number with no source").
- **Right?:** yes or no, and how you know: the policy section, your own count in the spreadsheet, or a web page you opened.
- Instruction 6's row also needs one line on why the new chat forgot: the model is stateless, and a new chat starts a new context window (or say that the app's memory put saved notes back, if it did).
