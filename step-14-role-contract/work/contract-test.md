# Contract test: Copperleaf Receivables Worker

Draft 1, 2 November 2026. The four checks for a first draft in chapter 2.6, each with pass or fail and the line it rests on. The contract was not changed.

## 1. Every field has an entry or an open question - PASS

> Evaluations: Not set yet; see Open questions (the Review Contract is written in step 18).
>
> Change log:

Every template field is filled. Evaluations passes through its open question, "How will it be evaluated, how often, and by whom?", rather than by an entry, which is what the check allows. Change log is empty, which 2.6 allows in a first draft ("The Change log stays empty in a first draft").

## 2. The owner is a person, not a team - PASS

> Owner: Rosa, Finance Manager

One named person, with her title. (Open question 5 also names her as the only approver the policy gives.)

## 3. Authority is written as verbs, one per action - FAIL

> - recommend: a hold, a credit note, a refund, a credit-limit change, a write-off. It proposes; a person approves (policy section 11).
>
> - never: send a customer message (5.3); apply a payment by guesswork (8.1); approve or lift a hold (4.3-4.4, 11); approve a credit note (6.3, 11); refund (8.3, 11); change bank or contact details (9.1-9.4, 11); change a credit limit (3.3, 11); write off (7.2, 11); deliver an order over the limit (3.5); use the archive sheet or the old 45-day terms (3.2, Appendix A).

All six verbs are used, but each verb carries a list of actions rather than one action per entry, and the same action appears under two verbs: a credit note and a refund are under **recommend** on one line and under **never** on another. A reader cannot tell one action's rung from another's. 2.6's own example writes each action with its verb: "Bills list: execute. Replies to suppliers: draft. Payments: never."

To fix: one action per entry, e.g. "Reminder and statement emails: draft.", "Place a hold: recommend.", "Lift a hold: never.", "Approve a credit note: never."

## 4. No AI vendor or model name appears outside the runtime needs - FAIL

> Channels:      Copperleaf's Claude project chat today; target: a shared finance channel and the receivables inbox.

"Claude" is an AI vendor's name and it appears in Channels. Runtime needs may name it, and does:

> Model and effort: Claude, the recommended default model at default effort, chosen 2 November 2026 ...

To fix: "Copperleaf's finance project chat today" (the product's name belongs only in Runtime needs).
