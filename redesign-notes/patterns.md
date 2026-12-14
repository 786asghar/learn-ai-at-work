# Patterns so far

Rules we keep reusing when we lighten a step. Each one names the step it came from. Later this file becomes a skill for designing steps.

1. **Competencies and checks stay. Only the way of checking changes.** (Step 00)
2. **Claude answers and shows its evidence. The learner verifies the evidence with the right tool** (the file, a filter, the policy, a setting), not by redoing the job. (Step 00, checks 1 and 5)
3. **Test the edge, not everything.** Point the learner at where errors hide (boundaries, exceptions), the way an auditor samples. Never give the trap away in the prompt. (Step 00, check 1)
4. **Check each fact once.** A checked figure is recorded in NOTES and later steps reuse it. (Step 00, check 5 → Step 01)
5. **Merge checks that test the same skill** into the activity that already uses it. (Step 00, check 4 into check 7)
6. **A check that should always happen becomes a rule** in the project instructions, so it builds the Worker. (Step 00, check 6)
7. **Claude writes the record, the learner verifies it in GitHub Desktop.** The learner tells Claude the results, and reading the diff is the check. (Step 00, Part C)
8. **Keep good questions, remove the writing.** Reflection keeps its three questions (learned, hard, next on my own). Claude asks them in chat and records the answers in the learner's words. Don't merge or cut a question that is honest and useful: reduce the effort around it instead. (Step 00, after Muhammad's correction)
9. **Don't do the same reading twice.** Keep it in the step where it's first needed. (Step 00 C4 → Step 03)
10. **Installs and sign-ins come first, as a short tick-box checklist.** Anything with nothing to check (accounts, installs, clones) is grouped and done first, so the time goes to work that gets checked. (Step 00, A1–A6)
11. **Don't make learners confirm app defaults.** A setting that is on by default (for example file creation, A6) is not a checklist item. It becomes a one-line "if Claude says it can't…, turn on X" fix. App facts live in one place (Step 00's Finding things, with a "checked on" date), and maintainers re-check them. Learners don't re-check them in every step. (Step 00, A6)
12. **Give every new thing a 5–7 word everyday analogy** the first time it appears (GitHub = an online safe for your work; fork = your own photocopy; project = one shared office for one client job; coordinator = the team lead who hands out jobs; thread = one desk working on one job). (Step 00, Part A)
13. **Say it in two lines if two lines will do.** Cut repetition, keep every link and fact, and leave the full explanation to the step that teaches it. Example: the 🔒 box is now 2 lines and points to Step 05. (Step 00, Part A: about 2,000 → 1,400 words)
14. **Step READMEs are neutral about setting.** No "in class", "at home" or "if you're learning alone". The step reads the same for everyone. Class timing and pre-work live in the Student Guide. (Step 00, Muhammad's correction)
15. **Two AIs agreeing is not proof.** Two AIs can make the same mistake. For example, both can read "above 10,000" as "10,000 or more". A second AI check adds moving parts and can create false confidence, so it never replaces the person looking at the edge case in the source. A small check stays a small manual check. Consider a second check only where the volume is large (dozens of rows), and even then the person still checks the edge and a sample. (Step 00, Muhammad's question; we kept the light manual checks)
16. **Work starts within a screen.** Before the first action, a step has at most a 1-line summary, the Copperleaf ask and a 3-line "how it works". Explanations move to where they're used (the 🔎 box sits at the top of Part B), and repeated reference tables are cut. (Step 00, Muhammad: "more story than work?")
