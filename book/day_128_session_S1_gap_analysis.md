# Day 128, Session S1 — The R1 Gap Analysis: the Specification v3.0 Against the Existing System

**Date:** 2026-12-31
**Session:** S1 of the Day 128 plan (the first session under the Specification v3.0)
**Commit:** `3b44f31` — `docs/R1_GAP_ANALYSIS.md` (the gap analysis document, 23278 bytes)
**Status:** The gap analysis is written and pushed. The Specification v3.0 (`docs/MASTER_SPEC.md`, `439d4df`) and the Blueprint v2.0 (`docs/BLUEPRINT_v2.md`, `bae1289`) are in the repo; the gap analysis (`docs/R1_GAP_ANALYSIS.md`, `3b44f31`) maps the existing 127-day system against the Specification's R1. The session protocol (fresh notebook, the five-cell bootstrap, one concern, one commit, push-verify, the per-session book chapter, the TRANSITION_PROMPT next-session task) is established.

---

## 1. The Milestone

Session S1's one concern was the **R1 gap analysis** — the document that maps the existing 127-day system (the prototype) against the Specification's R1. It is the bridge between the record (`book/`) and the governing specification (`docs/MASTER_SPEC.md`).

**The three lenses** (adopted at the Day 128 close): the developer-muscle lens (the 6-month confident AI-product developer), the 6-month Pakistan lens (a class-usable, exam-aligned, Urdu-explained writing tutor — the R1.5 slice), the evolving-needs lens (the destination as the editable plan, the domain package as the versioned curriculum, the evidence stores the version it was assessed against).

**The efficiency arbiter:** does this change make an unseen writing task more likely to be performed correctly, unaided? (The Specification's success definition, section 2.)

**What the gap analysis found:** the existing system is a working Writing-domain sentence-level quiz plus an AI feedback pillar plus a deployment. Its pieces map cleanly to the Specification's terms — the `concept_mastery` to the concept-level signal, the `QuestionBank.tags` to the concept layer, the 124 questions to the SEN strand's task bank, the `learning_engine.py` to the evidence engine, the AI feedback pillar to the specialist's first version, the golden-set gate to the specialist's test set. The gaps: the competency model, the rubric, the specialist bundle, the eight-stage cycle, the concept/relation layer, the PAR/CMP strands, the admin/editor, the R1 tenancy, PostgreSQL. The conflicts: the practice gate (REQ-PED-001), the mastery model (the 80% test pass vs. the §10.5 rule), the tiers vs. the strands, the exact-match vs. the rubric, SQLite vs. Postgres, the public FastAPI (REQ-ARC-002), the per-tag vs. per-competency.

**The sequence:** the Specification's M1–M8 (Foundations, Domain engine, Writing package, Learner model, Assessment, Writing specialist, Learner experience, Expansion proof) — plus the R1.5 Pakistan slice (the teacher class view, the Class 9–10 exam destination, the Urdu explanations). Each milestone carries the developer-muscle skill + artifact.

## 2. The Architecture (Why)

### The authority and the reconciliation

The Specification v3.0 is the governing document (`docs/MASTER_SPEC.md`); the Blueprint v2.0 is the vision (`docs/BLUEPRINT_v2.md`); the `book/` is the record. Where the existing system and the Specification disagree, the Specification wins — the gap analysis lists the disagreements (the conflicts) and proposes the resolutions.

### The conflict resolutions — the substance of the gap analysis

- **The practice gate (REQ-PED-001):** the practice becomes formative — it drills and selects (the due-tag priority is the 'guide' stage) but does not gate; the evidence (the apply task + the verify task) raises the competency level. The practice gate is retired.
- **The mastery model (§10.5):** the `COMPLETED` status becomes a derived view (all competencies of the strand at level 3+), not a test-pass flag; the competency level is the new source of truth.
- **The tiers vs. the strands:** the BASIC/INTERMEDIATE/ADVANCED tiers are the SEN strand's depth; the Writing domain's strands (LNG, SEN, PAR, CMP, GEN, ADV) are the structure.
- **The exact-match vs. the rubric (§10.1):** the objective tasks (MCQ/JUMBLE/COMPLETION/IDENTIFY) keep `_check_answer`; the paragraph/composition tasks get the rubric. The two coexist.
- **SQLite vs. Postgres (§6, §13):** the Postgres migration is M1's work.
- **The public FastAPI (REQ-ARC-002):** the service token is M1's work; the Cloud Run's public reach is the interim state.
- **The per-tag vs. per-competency:** the `concept_mastery` becomes the concept-level signal the competencies aggregate from; the new model is the competency level.

### The developer-muscle register (the session's artifact)

The skill built: **systems analysis — reading a governing specification, mapping an existing system against it, naming the conflicts and the gaps, and proposing the sequence.** The artifact: `docs/R1_GAP_ANALYSIS.md` — the map from the existing system to the Specification's R1.

## 3. The Implementation (How)

### Files changed and committed

- `docs/R1_GAP_ANALYSIS.md` (`3b44f31`) — the gap analysis, 23278 bytes, 223 lines: the three lenses, the existing system, the R1 requirement inventory (the REQ-IDs, status), the mapping, the gaps, the conflicts + resolutions, the M1–M8 + R1.5 sequence, the decisions, the traceability table.

### What was deliberately not changed

- The existing system — the gap analysis is a document; no code changed. The existing 127-day system stays as the prototype; the M1 build is the next session's work.
- The `TRANSITION_PROMPT.md` / `README.md` / `ARCHITECTURE.md` — the plan revision is the next session's work (S2).
- The `RULES.md` — the session protocol (convention 20) is the next close cell.

## 4. The Debugging Diary

### Entry 1 — the expired GITHUB_TOKEN

The S1 gap analysis cell committed `3b44f31` locally, then the push failed: `remote: Invalid username or token. Password authentication is not supported for Git operations.` The diagnostic: `GITHUB_TOKEN in os.environ: present (len=40)`, the remote still the token-embedded URL, the commit local at HEAD, the remote still at `bae1289`. The `GET /user` check: `401 Bad credentials`. **The token was expired/revoked.** The fix: the user rotated the token in Colab Secrets; the `PUSH-FIX` cell read the new token via `userdata.get`, verified it against `GET /user` (`login='edmedpublic-hub'`), pushed `3b44f31`, reset the remote to the token-free URL, and the remote confirmed.

**The lesson:** the push-verify at the end of the session is the token-validity check — the expired token was caught at the gate, the commit stayed local, nothing was lost. **The `GET /user` pre-check before the push is the improvement** — check the token before the push so the error names the cause ('token still rejected — rotate it') rather than the generic git error. The Day 115 lesson (an expired token cost four cells) is now a one-cell check.

### Entry 2 — the session protocol's first full run

The session (fresh notebook): the five-cell bootstrap (Cell 1, Cell 0.6, Cell 0.6b, Cell 0.7-full, CELL S — all green), the S1 gap analysis write cell (`docs/R1_GAP_ANALYSIS.md`), the commit `3b44f31`, the push-failure (the token), the token rotation, the push-verify, the remote confirmation. **The session protocol's gates worked** — the bootstrap proved the runtime; the gap analysis cell committed; the push-verify caught the token; the fix landed the commit.

## 5. Key Takeaways

**5.1 — The gap analysis is the bridge.** The existing 127-day system maps cleanly onto the Specification's terms — the engine to the evidence engine, the question bank to the SEN strand, the AI pillar to the specialist's first version. The gaps are the competency model, the rubric, the specialist bundle, the eight-stage cycle, the concept layer, the PAR/CMP strands, the admin/editor, the tenancy, Postgres. The conflicts have proposed resolutions — the practice gate (formative), the mastery model (the competency level, not the test pass), the tiers (the SEN strand's depth), the exact-match + the rubric (coexist), Postgres + the tenant column (M1), the service token (M1).

**5.2 — The session protocol's first run.** A fresh notebook, the five-cell bootstrap, one concern (the gap analysis), one commit, the push-verify, the session's close. The notebook is disposable; the repo is the memory.

**5.3 — The expired token caught at the push-verify.** The commit `3b44f31` stayed local; the `GET /user` check named the cause; the rotation fixed it; the push landed. The push-verify is the token check.

**5.4 — What remains for the next session (S2).**

1. **The plan revision** — `TRANSITION_PROMPT.md` → the Specification's §19 (M1–M8), the R1.5 Pakistan slice, the 'governing documents' section; the `ARCHITECTURE.md` header note (the existing is the prototype's map; the Specification's `/docs/ARCHITECTURE.md` is the R1 target).
2. **`RULES.md` convention 20** — the session protocol (fresh notebook, the five-cell bootstrap, one concern, one commit, push-verify, the per-session book chapter, the TRANSITION_PROMPT next-session task).
3. **The M1 build** (the next session after S2) — the Foundations: the `tenant_id` + default manager, the `AuditLog`, the service token, the secret manager, CI.
4. **The decisions** — the second reviewer (OPEN-06 — the long pole), the R1.5 scope, the Postgres hosting (OPEN-03), the AI budget (OPEN-02), the legal review (OPEN-08).

---

## Appendix — Session artifacts

**Commits on origin/main from S1:** `3b44f31` — `docs/R1_GAP_ANALYSIS.md` (the gap analysis, 23278 bytes).

**The prior Day 128 commits:** `439d4df` — `docs/MASTER_SPEC.md` (the Specification v3.0); `bae1289` — `docs/BLUEPRINT_v2.md` (the Blueprint v2.0).

**The session's bootstrap:** Cell 1 (clone at `bae1289`), Cell 0.6 (origin up, two 401s), Cell 0.6b (the glob — 124 questions, 15 lesson units, 3 tiers), Cell 0.7-full (frontend, four 200s, deterministic hashes `BDN_dY9s` / `CXxn1Z_L`), CELL S (the snapshot — 15 units, 3 tiers, all `(none)`).

**The token incident:** the `GITHUB_TOKEN` (len=40) was expired — `GET /user` 401; the user rotated it; `GET /user` 200 (`login='edmedpublic-hub'`); the push landed `3b44f31`.

*End of Day 128, Session S1.*
