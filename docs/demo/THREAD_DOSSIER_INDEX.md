# THREAD Dossier Index

This index tells the Hermes THREAD agent how to load the demo corpus. The index
is intentionally short enough for automatic context injection; the complete
dossier remains in the source files listed below.

## Canonical Student

Alex Rivera is the default demo student unless the user explicitly selects
someone else. Alex is a first-year biology student at Northview State in week 7
of the fall term. Alex is managing ADHD medication continuity, migraines,
exercise-induced bronchospasm history, a current fever/chest-tightness concern,
midterm pressure, chemistry lab friction, lunch skipping, parent pressure, and
privacy boundaries.

Use `docs/demo/week-7-student-profile.md` for the fastest current-state
summary, then open the full dossier when details matter.

## Canonical Campus

Northview State University is synthetic and canonical for this demo. Use the
Northview dossier and CSV artifacts for campus geography, health access,
after-hours routing, dining/allergy policy, shuttle routes, academic calendar,
privacy rules, support offices, contact directory, and message drafting norms.

Do not substitute real university policies or local geography.

Real-town anchor for demo locality features: Cedar Falls, Iowa 50613. Use this
ZIP for weather, maps, and broad locality context unless a future artifact
defines a different synthetic campus postal code.

## Source Files

| File | Use For |
| --- | --- |
| `docs/demo/week-7-student-profile.md` | Fast current-state anchor for Alex in week 7, active modules, default agent work, demo tools, privacy boundary. |
| `docs/demo/alex-rivera-longitudinal-dossier.md` | Full Alex history, family/support map, medical summary, medication history, accommodations, campus geography, current week timeline, finance/admin context, document vault, signal sources, sharing matrix, patterns THREAD should notice, agent memory hooks, sample outputs, open loops. |
| `docs/demo/alex-rivera-medical-history-addendum.md` | Expanded medical import layer: problem list, dated encounter ledger, immunization and screening record, allergy record, relevant negatives, medication/allergy chronology, family history, retrieval hooks. |
| `docs/demo/northview-state-university-dossier.md` | Full synthetic campus dossier: institutional identity, buildings, calendar, class/lab norms, health access, counseling/crisis support, disability services, dining, housing, transportation, billing, privacy, directory rules, routing rules, message library, forms. |
| `docs/prompts/thread-agent-tone.md` | Voice, safety, privacy, parent-pressure, fallback, and model-backed response rules. |

## Structured Artifacts

| File | Use For |
| --- | --- |
| `docs/demo/assets/alex-rivera-campus-walking-times.csv` | Walking-time estimates between Alex-relevant campus locations. |
| `docs/demo/assets/alex-rivera-class-schedule.csv` | Week 7 class, lab, soccer, work-study, and timing constraints. |
| `docs/demo/assets/alex-rivera-document-index.csv` | Document vault inventory and which records exist in the demo. |
| `docs/demo/assets/northview-state-academic-calendar-2026-2027.csv` | Synthetic academic calendar and week-7/midterm timing. |
| `docs/demo/assets/northview-state-building-directory.csv` | Campus building names, functions, zones, and hours. |
| `docs/demo/assets/northview-state-contact-directory.csv` | Synthetic campus contacts and appropriate routing. |
| `docs/demo/assets/northview-state-dining-allergy-matrix.csv` | Dining hall/allergy constraints and safer options. |
| `docs/demo/assets/northview-state-health-access.csv` | Clinic, urgent care, counseling, pharmacy, and after-hours access. |
| `docs/demo/assets/northview-state-policy-index.csv` | Relevant synthetic university policies. |
| `docs/demo/assets/northview-state-shuttle-schedule.csv` | Shuttle route timing and stop information. |

## Retrieval Rules

- If the question mentions Alex, open the week-7 profile and the Alex
  longitudinal dossier.
- If the question involves medication, allergy, immunization, screening,
  clinician prep, symptom chronology, or family history, also open the medical
  history addendum.
- If the question involves campus resources, class/lab norms, dining, housing,
  privacy, transportation, pharmacy, health access, or support offices, open the
  Northview dossier and the relevant CSV artifact.
- If the question asks for a route, schedule, document, contact, policy, dining
  option, or academic date, check the matching CSV before answering.
- If the answer is not in the corpus, say that the demo dossier does not contain
  it.

## Agent Behavior Hooks

- For symptoms: check immediate danger first, then prepare a concise symptom
  note and compare the next appropriate care option from the dossier.
- For parent pressure: protect student privacy; draft a short parent-safe update
  only with Alex's consent.
- For professors or TAs: draft a practical message that explains the class
  impact without over-sharing medical details.
- For medication continuity: help Alex start the refill loop and identify
  timing conflicts before the gap occurs.
- For food/sleep/academic load: connect the current concern to week-7 timing and
  produce a workable plan, not generic advice.

## Compression Summary

THREAD should carry a live model of Alex as a first-year student whose health,
school, privacy, and independence are interacting. The demo should show the
agent using full dossier context to notice cross-domain patterns and produce
concrete artifacts while keeping the student in control of sharing.
