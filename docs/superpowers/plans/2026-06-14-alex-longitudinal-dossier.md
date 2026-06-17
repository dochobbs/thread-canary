# Alex Longitudinal Dossier Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Create a detailed, Markdown-first synthetic longitudinal dossier for Alex Rivera that gives THREAD much richer context across the first 18 years of life and the current Week 7 college state.

**Architecture:** The canonical source is one human-readable Markdown file under `docs/demo/`. Linked assets under `docs/demo/assets/` hold map/schedule/index artifacts that are easier to reuse or inspect separately. No app-code or schema change is included in this pass.

**Tech Stack:** Markdown, SVG, CSV, existing repo docs.

---

### Task 1: Create Linked Asset Files

**Files:**
- Create: `docs/demo/assets/alex-rivera-campus-map.svg`
- Create: `docs/demo/assets/alex-rivera-class-schedule.csv`
- Create: `docs/demo/assets/alex-rivera-campus-walking-times.csv`
- Create: `docs/demo/assets/alex-rivera-document-index.csv`

- [x] **Step 1: Create a simple synthetic Northview campus map SVG**

The SVG should include Alex's dorm, STEM quad, biology hall, chemistry lab, student health, urgent care shuttle stop, pharmacy, dining, library, rec field, counseling, and safety desk.

- [x] **Step 2: Create class schedule CSV**

The CSV should include course/work/activity, day pattern, time, location, instructor/contact, and agent notes.

- [x] **Step 3: Create walking-times CSV**

The CSV should include route, walking minutes, after-hours notes, and relevance to Week 7 care/routine decisions.

- [x] **Step 4: Create document-index CSV**

The CSV should list synthetic record titles, type, date, source, status, sensitivity, and why THREAD should remember it.

### Task 2: Create Canonical Markdown Dossier

**Files:**
- Create: `docs/demo/alex-rivera-longitudinal-dossier.md`

- [x] **Step 1: Add a clear fictional/demo data note**

State that the file is synthetic demo data and not medical advice.

- [x] **Step 2: Add Alex's life/backstory timeline**

Cover ages 0-18, family context, school/routine patterns, identity/privacy, sports, academics, and transition to college.

- [x] **Step 3: Add longitudinal medical record summaries**

Include ADHD, migraine, bronchospasm, allergy, immunizations, sports/injury, mental health screening, medications, and care preferences.

- [x] **Step 4: Add college operating context**

Include class schedule, campus geography, document vault, finances, insurance, support map, relationship/share rules, and Week 7 state.

- [x] **Step 5: Add agent memory hooks**

Include structured "when Alex asks..." and "do not..." guidance that THREAD can use without over-sharing.

### Task 3: Verify Artifact Integrity

**Files:**
- Inspect: `docs/demo/alex-rivera-longitudinal-dossier.md`
- Inspect: `docs/demo/assets/*`

- [x] **Step 1: Verify links from Markdown to assets exist**

Run `rg -n "docs/demo/assets|assets/" docs/demo/alex-rivera-longitudinal-dossier.md` and `ls docs/demo/assets`.

- [x] **Step 2: Verify no placeholder markers remain**

Run `rg -n "TBD|TODO|placeholder|FIXME" docs/demo/alex-rivera-longitudinal-dossier.md docs/demo/assets`.

- [x] **Step 3: Verify git status shows only expected created files plus any pre-existing untracked output**

Run `git status --short`.
