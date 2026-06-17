# Alex Medical History Expansion Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a dated, source-style medical history layer for Alex Rivera, including vaccine dates and series numbers, so THREAD can answer medical-context questions without inventing chronology.

**Architecture:** Keep `docs/demo/alex-rivera-longitudinal-dossier.md` as the original dossier and create `docs/demo/alex-rivera-medical-history-addendum.md` as a self-contained import addendum. The new medical data should be synthetic, date-anchored, and agent-oriented: enough for visit prep, form completion, and context retrieval, without pretending to be a complete EHR export.

**Tech Stack:** Markdown.

---

### Task 1: Add Markdown Medical History Addendum

**Files:**
- Create: `docs/demo/alex-rivera-medical-history-addendum.md`
- Modify: `docs/demo/alex-rivera-longitudinal-dossier.md`
- Modify: `docs/demo/assets/alex-rivera-document-index.csv`

- [x] **Step 1: Create Markdown addendum**

Create a self-contained addendum that can be imported after the original dossier. Include import instructions, student anchor, privacy rules, dated problem list, dated encounter ledger, inline vaccine records, relevant negatives, screening, family history, and medication/allergy chronology.

- [x] **Step 2: Link the artifact**

Add the Markdown addendum to the Alex dossier linked artifacts list and document index.

- [x] **Step 3: Replace high-level vaccine table**

Update the immunization section so the main dossier summarizes compliance status while pointing to the Markdown addendum as the detailed source.

### Task 2: Add Dated Medical History Ledger

**Files:**
- Modify: `docs/demo/alex-rivera-medical-history-addendum.md`
- Modify: `docs/demo/alex-rivera-longitudinal-dossier.md`

- [x] **Step 1: Add encounter ledger**

Add dated source-style rows from birth through Week 7: newborn visit, well-child checks, amoxicillin rash, headaches, bronchospasm, sports physicals, ADHD evaluation, medication follow-ups, migraine visit, mental health screens, college transition visit, ankle sprain, and current illness.

- [x] **Step 2: Add medication and allergy chronology**

Add dated rows for medication trials/current meds and allergy/adverse reaction history. Preserve safety cautions: no dose advice, no allergy delabeling, no invented current inhaler status.

- [x] **Step 3: Add relevant negatives and screening**

Add a concise section for no surgeries, hospitalizations, ED visits for breathing symptoms, psychiatric hospitalization, self-harm behavior, seizure history, and other relevant negatives in available records. Add screening rows for vision/hearing, depression/anxiety, TB risk, and sports clearance where useful.

### Task 3: Verify

**Files:**
- Read: `docs/demo/alex-rivera-longitudinal-dossier.md`
- Read: `docs/demo/alex-rivera-medical-history-addendum.md`
- Read: `docs/demo/assets/alex-rivera-document-index.csv`

- [x] **Step 1: Check links and assets**

Verify the new Markdown link resolves and remaining CSV assets parse.

- [x] **Step 2: Check placeholders and formatting**

Search for placeholder terms and trailing whitespace.

- [x] **Step 3: Run existing tests**

Run `npm test` and confirm the existing suite still passes.
