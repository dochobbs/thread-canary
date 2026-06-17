# Northview State University Dossier Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Create a deep, synthetic Northview State University source dossier that THREAD can use alongside the Alex and Maya student profiles.

**Architecture:** The canonical artifact is one Markdown dossier under `docs/demo/`, with small linked assets under `docs/demo/assets/` for structured campus facts. The dossier places fictional Northview State in the real town of Cedar Falls, Iowa, while keeping campus buildings, policies, health access, dining, shuttles, and agent routing rules synthetic.

**Tech Stack:** Markdown, CSV, SVG, existing repo docs.

---

### Task 1: Create Canonical Dossier

**Files:**
- Create: `docs/demo/northview-state-university-dossier.md`

- [x] **Step 1: Add a fictional-data notice and linked artifact list**

Create the dossier with a title, a clear synthetic-source disclaimer, and links to all supporting assets.

- [x] **Step 2: Add campus identity and agent contract**

Include Northview's setting, student body, academic structure, current demo date anchor, student privacy model, and hard boundaries for agent behavior.

- [x] **Step 3: Add campus operations sections**

Document buildings, academic calendar, health access, disability services, dining, housing, transport, safety, finance, IT systems, and communication norms.

- [x] **Step 4: Add THREAD-specific routing**

Include agent retrieval rules, Alex/Maya scenario hooks, privacy boundaries, and message-drafting examples.

### Task 2: Create Structured Assets

**Files:**
- Create: `docs/demo/assets/northview-state-campus-map.svg`
- Create: `docs/demo/assets/northview-state-building-directory.csv`
- Create: `docs/demo/assets/northview-state-academic-calendar-2026-2027.csv`
- Create: `docs/demo/assets/northview-state-health-access.csv`
- Create: `docs/demo/assets/northview-state-shuttle-schedule.csv`
- Create: `docs/demo/assets/northview-state-dining-allergy-matrix.csv`
- Create: `docs/demo/assets/northview-state-policy-index.csv`
- Create: `docs/demo/assets/northview-state-contact-directory.csv`

- [x] **Step 1: Add campus map SVG**

Create a synthetic map that includes the places referenced by Alex and Maya: Hawthorne Hall, Maple Hall, Darwin Hall, Kepler Chemistry, Edison Engineering, West Commons, North Market, Carver Library, Mason Rec Field, East Campus Clinic, Counseling Center, Campus Safety, Campus Corner Pharmacy, Shuttle Stop E, and Riverbend Urgent Care route context.

- [x] **Step 2: Add CSV assets**

Create compact CSVs so an agent can retrieve locations, dates, policies, services, and routing behavior without parsing only prose.

### Task 3: Verify Dossier

**Files:**
- Read: `docs/demo/northview-state-university-dossier.md`
- Read: `docs/demo/assets/northview-state-*.csv`
- Read: `docs/demo/assets/northview-state-campus-map.svg`

- [x] **Step 1: Check Markdown links**

Run a link check against all dossier asset links and confirm no linked files are missing.

- [x] **Step 2: Check placeholders and formatting**

Search for placeholder terms and trailing whitespace in the new dossier and assets.

- [x] **Step 3: Validate SVG**

Run `xmllint --noout docs/demo/assets/northview-state-campus-map.svg`.

- [x] **Step 4: Run existing tests**

Run `npm test` to ensure documentation additions do not expose unrelated failures.
