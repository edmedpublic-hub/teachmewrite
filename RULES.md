# TeachMeWrite -- Working Rules and Conventions

**This is the sole home of working rules.** `TRANSITION_PROMPT.md`,
`README.md`, `ARCHITECTURE.md`, and every `book/day_NNN.md` chapter are
content; they do not duplicate rules. When a rule is added or changed, it
is added or changed here, and here only.

Read this file before the first cell of any session.

---

## Part 1 -- Working conventions

1. **One concern per cell.** Even when the next three steps are visible.
   Especially then. If the first step fails, the next two are wasted.
2. **First line of every cell is `# === CELL <id>`.** Enables copy-paste
   discipline and makes failed cells identifiable in transcripts.
3. **`ast.parse` every code block before delivery.** Catch syntax errors
   before they reach a runtime.
4. **`assert` before `DONE`.** Never print DONE after a conditional that
   could fail. Failures in this pattern have cost multiple days.
5. **Derive expected values from `git` / ORM / API, never from memory.**
   When the actual value differs from what you remembered, the actual
   value wins.
6. **`.startswith()` for SHA comparisons, never slice.**
7. **ORM for DB verification.** Raw `sqlite3` bypasses type conversion
   (UUID `.hex`). Exception: reading `sqlite_master.name` for table-presence
   checks is safe.
8. **No secret values in chat.** Never paste back. Rotate if exposed.
   Drive links to credential files are access-granting and are treated
   the same way.
9. **Diagnose before edit.** Fetch the actual error from logs. Do not
   guess.
10. **Byte-based size thresholds, not line-based.** Line counts are
    fragile for prose (bash fences, blank-line conventions, trailing
    newline ambiguity).
11. **Book chapter at day's end** with 5 sections (Milestone, Architecture,
    Implementation, Debugging Diary, Key Takeaways). Update README,
    ARCHITECTURE, TRANSITION_PROMPT at milestones. **Rules live in
    `RULES.md`, not in these updates.**
12. **Expected-output blocks are prose, not code.** Never paste them as
    code. If a cell fails with `SyntaxError` on a line starting with `[`
    or `---`, the wrong block was pasted.
13. **Commit per fix, not per session.** A milestone close, a rule
    extraction, a code fix, and a docs update are separate commits.
    Mixing them makes both harder to review and harder to revert.
14. **Colab Secrets are `userdata.get`, not `os.environ`.** On a fresh
    session, `os.environ.get('GITHUB_TOKEN')` is `None` even when the
    secret is present in the UI. Read via `google.colab.userdata.get`,
    assert non-empty, then export to `os.environ` for subprocesses that
    expect it. See `book/day_111.md` section 4, Entry 1.
15. **One cell per turn, no lookahead.** A cell that edits or replaces
    must first **probe**: read the exact byte-context of every target
    string and print it. Write cells derive their `old` values from
    probe output, never from memory. Do not write cell N+1 until cell
    N's output is pasted and its effect is stated. This rule closes the
    failure class seen on Day 111, where a write cell ran against a
    directory that was not a git checkout because a prior cell did not
    probe.
16. **Per-file commits on close-of-day.** A close that writes several
    files (book chapter, README, TRANSITION_PROMPT, ARCHITECTURE, RULES)
    commits each file as its own commit, immediately after its write,
    before the next file is written. The Day 113 close lost a four-file
    single commit to a runtime recycle; the recovery was four per-file
    commits, each durable. Days 114 and 115 used the per-file shape with
    no loss. The trade is more commits for durability, and durability
    wins when the runtime can vanish between cells.
17. **`ast.parse` catches `SyntaxError`, not `SyntaxWarning`.** Two Day 116
    cells passed `ast.parse` and were still broken: one had an
    `IndentationError` the check missed because the payload ran the broken
    code through a nested `exec`, and one produced a stray backslash in a
    committed README because a backslash immediately before a backtick is an
    invalid escape that compiles with a warning and lands the backslash in
    the output. The self-check should run with warnings promoted to errors:
    `python -W error::SyntaxWarning -c "import ast; ast.parse(open(p).read())"`
    and any string that can contain a backslash should be built from a
    `textwrap.dedent` literal rather than from hand-escaped sequences.
18. **A test with a skip path is a test that can lie.** The Day 117 first
    version of the `update_progress` regression test ran on a fresh DB with no
    lessons, hit a SKIP branch, and printed PASS -- because its asserts were
    guarded by `if result is not None:`. A test that can skip and still pass
    is not testing anything. Assert the data precondition unconditionally, so
    a skip fails rather than passes. Same class as Day 110's permissive
    status-code assert: an assertion that accepts a non-result is not an
    assertion.


19. **A curriculum question must have exactly one defensible answer, and
    where grammar admits variants, the variation is taught, not tested.**
    MCQ: one correct option, the others clearly wrong -- no "both/neither/
    all of the above" meta-options, no two-option-correct. The keyed answer
    must be the **standard** form the syllabus/board consensus treats as
    correct -- not a rare-but-acceptable variant and not a style-preference
    debate (semicolon vs comma before a coordinating conjunction, "whom" in
    informal speech, split infinitives, ending a sentence with a preposition,
    etc.). Where a grammar point has **accepted variants**, the lesson's
    `teaching_content` must state the variation explicitly -- both forms,
    which is formal, which is less formal, which is standard -- and the
    question (if any) must key to the standard form or be designed so that
    the form is genuinely the only correct one. Evidence: the Day 127
    ADVANCED draft -- a "Both A and B are acceptable" MCQ (both A and B
    individually correct) and semicolon-before-conjunction questions (a rare
    form; the standard is the comma before the conjunction).



20. **The session protocol: a fresh Colab notebook per session, the five-cell
    bootstrap, one concern, one commit, the push-verify, the session's close.**
    Every session: (a) a fresh notebook — the notebook is disposable, the repo is
    the memory; (b) the five-cell bootstrap (Cell 1 clone + secrets, Cell 0.6
    origin up + tunnel + the two public 401s, Cell 0.6b the glob over
    `seed_*_data.py`, Cell 0.7-full the frontend + four public 200s, CELL S the
    snapshot); (c) one concern — one file, one model, one test suite, one doc;
    (d) one commit — the session is the fix/feature (RULES §13); (e) the push —
    the token read fresh from Colab Secrets at the push point, the token-embedded
    remote, the push, the remote reset, the `git ls-remote` verify, the `DONE`
    only after the remote confirms the SHA; (f) the session's close — the
    per-session `book/day_NNN_session_<id>_<slug>.md` chapter (the record: the
    milestone, the architecture, the implementation, the debugging diary, the
    key takeaways, the developer-muscle artifact, the next-session starting
    point) and the `TRANSITION_PROMPT.md` next-session task. **The push-verify is
    the session's gate** — a session that ends with the push-verify catches an
    expired token every time (Day 128 S1: the token expired mid-session, the
    push was rejected, the commit stayed local, the rotation fixed it, the push
    landed). The `GET /user` pre-check before the push is the improvement — it
    names the cause ("token still rejected — rotate it") instead of the generic
    git error. Evidence: Day 128 S1 — the session protocol's first full run.

## Part 2 -- What not to do

- Do not push to `main` without a dry-run first.
- Do not commit `backend/.env` or `backend/db.sqlite3` or any file under
  `.secrets/`.
- Do not skip the `assert` before DONE.
- Do not run `gcloud auth login` in Colab (EOF on stdin) -- use Cloud
  Shell.
- Do not pre-decide a fix before seeing the actual log error.
- Do not push through when the end is visible -- stop at clean
  boundaries.
- Do not paste expected-output blocks as code -- check that the first
  line starts with `# ===`.
- Do not write cell N+1 before cell N's output is in hand.

## Part 3 -- Session bootstrap (run once per session, before any other cell)

Three things must hold before any session's first non-bootstrap cell.
The bootstrap cell (`Cell 0` in each notebook) should do all three and
DONE only after all pass.

1. **Colab Secrets exported.** Read `GITHUB_TOKEN` and `ANTHROPIC_API_KEY`
   via `userdata.get`, assert non-empty, export to `os.environ`.
2. **Git identity set.** `git config --global user.name` and `user.email`.
   Without this, `git commit` fails with exit 128 in a fresh runtime.
3. **Repo is a git checkout at a known HEAD.** If `/content/teachmewrite`
   exists but is not a git repo (e.g. an empty directory created by a
   prior write cell), remove it and clone fresh. Report HEAD and status.
4. **Authenticated remote for push.** After clone, set the remote URL to
   embed the token: `git remote set-url origin
   https://<user>:<token>@github.com/<org>/<repo>.git`, then push, then
   reset the remote to the token-free URL. A fresh runtime with
   `GITHUB_TOKEN` exported still fails `git push` if the remote URL has no
   token: the token in `os.environ` is not used by git's credential path.
   The Day 115 session spent four cells chasing an expired token and the
   missing embedded remote; a bootstrap that sets the remote would have
   caught it in one.

## Part 4 -- Pre-push probe

Before any push that triggers `.github/workflows/deploy.yml`, the Django
origin behind `api.teachmewrite.com` must be running. Verify with two
specific 401s (not `in (...)` sets):

- `GET  https://api.teachmewrite.com/api/v1/users/me/` -> 401
- `POST https://api.teachmewrite.com/api/v1/writing/feedback-callback/`
  (no `X-Internal-Key`) -> 401

Include an explicit `User-Agent` header (`urllib`'s default triggers
Cloudflare Browser Integrity Check, error 1010). See
`book/day_111.md` section 4, Entries 2 and 3.

---

21. **One cell at hand; confirm before the next.** Never issue cell N+1 until cell N's output has been read and confirmed. A cell queued behind an unconfirmed predecessor wastes resources when N fails (the failure compounds) and can act on a state that never existed — a no-op edit committed, or a close chapter written for a change that did not land. A cell that may legitimately do nothing (an idempotent edit, a guard-skip) must print its own before/after and must not `SystemExit` silently; "nothing staged" is an output to be diagnosed, not an abort. Evidence: Day 128 S2 — the plan-revision cell was issued together with its commit and close cells; the edit produced nothing staged; the queued cells were not run, and the convention was added before the session closed.

22. **Session start — read `RULES.md` before the first cell, and the close leaves the transition prompt current.** Before any cell of a session, `RULES.md` is read (the L8 standing instruction, now numbered): the conventions, the bootstrap requirements, the pre-push probe. At the session close, the `TRANSITION_PROMPT.md` next-session task is written — the closed session's section is replaced by the next session's one concern and its acceptance test — so the prompt never describes a session that has already closed. Evidence: Day 128 S2 — `TRANSITION_PROMPT.md` L103 still read "The next session — S2" after S2 had closed; the M1 task replaces it.

23. **At every close, the documentation set is cross-checked.** Before a session closes, the plan-carrying docs — `TRANSITION_PROMPT.md`, `ARCHITECTURE.md`, `README.md`, `RULES.md`, `book/`, `docs/MASTER_SPEC.md`, `docs/R1_GAP_ANALYSIS.md`, `docs/BLUEPRINT_v2.md` — are read against each other for contradiction (the roadmap, the next-session task, the governing spec, the counts). Where they disagree, **the Specification wins** (`docs/MASTER_SPEC.md` v3.0, the single governing specification), and the disagreeing file is corrected. Evidence: Day 128 S2 — the plan revision landed consistently across the three plan docs (MASTER_SPEC / M1-M8 / S2 note present in TRANSITION_PROMPT, ARCHITECTURE, README), the clean baseline this rule preserves.

*Rules extracted 2026-11-23 (Day 112 opening) from `TRANSITION_PROMPT.md`
conventions 1-13, plus Day 111 findings folded in as conventions 14-15
and pre-session requirements. Append new rules here; do not duplicate
them in other files.*
