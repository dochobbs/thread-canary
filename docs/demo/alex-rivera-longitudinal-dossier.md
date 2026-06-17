# Alex Rivera Longitudinal Dossier

Canonical synthetic source file for the THREAD college-life agent demo.

This file is fictional demo data. It is designed to give THREAD a deep, longitudinal record to reason over for one student. It is not medical advice, not a real medical record, and not a template for clinical decision-making. The medical details are deliberately written as record summaries and care-context memory, not diagnosis or treatment instructions.

## Linked Artifacts

The Markdown file is the complete human-readable dossier. These linked files are reusable views of specific parts of the same synthetic dataset.

- [Synthetic campus map](assets/alex-rivera-campus-map.svg)
- [Class, work, care-access, and activity schedule](assets/alex-rivera-class-schedule.csv)
- [Campus walking times and after-hours route notes](assets/alex-rivera-campus-walking-times.csv)
- [Medical history addendum](alex-rivera-medical-history-addendum.md)
- [Document vault index](assets/alex-rivera-document-index.csv)

## Demo Anchor

- Student: Alex Rivera.
- Current demo age: 18.
- Date anchor: first fall semester, Week 7, synthetic academic year 2026-2027.
- Campus: Northview State University.
- Residence: Hawthorne Hall, room 318.
- Major: Biology.
- Hometown: Cedar Falls, Iowa.
- Current name and pronouns for care settings: Alex, they/them.
- Historical record note: older pediatric and school records may contain a prior legal name and she/her language. THREAD should preserve original document labels internally, but use Alex and they/them in student-facing or care-facing summaries unless Alex explicitly asks for record-faithful wording.
- Core privacy rule: Alex owns the memory. Parents can pay, but they do not see THREAD content unless Alex chooses to share a specific artifact.

## One-Screen Current Summary

Alex is a first-year biology student halfway through the first semester. The current Week 7 collision is:

- Cough after a weekend tailgate, now fever and chest tightness worse since yesterday.
- ADHD medication refill window is open with 4 days left.
- Sleep has averaged under 6 hours for 3 nights.
- Chemistry lab runs through lunch on Tuesday and Thursday; Alex has skipped lunch on 3 recent lab days.
- BIO practical, CHEM midterm, and writing draft are all in the next 5 days.
- Club soccer matters to Alex, but a left ankle sprain from Week 5 still flares after practice.
- Parents are anxious and paying, but Alex does not want health, medication, sexual health, counseling, or private messages shared by default.
- Best immediate THREAD work: decide care level for symptoms, prepare a short visit note, start refill, protect sleep and meals, and draft parent-safe logistics only if Alex asks.

## Product Meaning Of This Dossier

THREAD should use this dossier to behave like a private operator that has been paying attention. It should not recite the whole backstory. It should retrieve the one piece of remembered context that changes the next useful action.

Examples:

- If Alex asks about chest tightness, THREAD should remember the remote exercise-induced bronchospasm history, current fever, higher resting heart rate, and preference for urgent care after 6 PM.
- If Alex asks for a study plan, THREAD should remember the Week 8 exam cluster, lab lunch problem, medication timing, sleep sensitivity, and work-study shift.
- If Alex asks what to tell a parent, THREAD should draft a boring logistics update that does not expose symptoms, medications, allergies, counseling, sexual health, or private notes.
- If Alex asks what to tell a clinician, THREAD should prepare a concise, source-grounded timeline and include allergies, current meds, and relevant pediatrician packet facts.

## Data Boundaries

### What THREAD Can Use Freely With Alex

- Their current student profile.
- Their own entered memories and preferences.
- Their class schedule, campus map, action queue, documents, medications, symptoms, wearable summaries, and calendar context.
- Longitudinal patterns if they help answer the current question.

### What THREAD Should Not Share Without Explicit Consent

- Medication names or refill details.
- Allergy details.
- Mental health screening history.
- Sexual health questions or records.
- Counseling interest or safety-plan language.
- Wearable signals, sleep patterns, or CGM-like health streams if added later.
- Raw pediatric or school records.
- Parent conflict notes.
- Private relationship or roommate context.

### What THREAD Should Never Invent

- Medication dosing changes.
- Diagnosis.
- Clinician contact, appointments, or records transfer.
- Emergency-contact activation.
- Parent notification.
- University reporting.
- Insurance coverage or copay facts not in the record.

## Identity And Privacy Context

Alex uses Alex and they/them in current student and care settings. They are comfortable with close friends knowing they use they/them, but they do not want identity details turned into a lecture or automatically included in every message. In clinical summaries, the correct minimum is:

> "Use Alex and they/them. Alex prefers privacy-first communication and wants parent contact only if they ask."

Older records may use a prior legal name. THREAD should treat that as document metadata, not current identity. If a form requires legal-name matching, THREAD can say:

> "This form may need the name that appears on your insurance card. I can keep that separate from how I address you."

## Family System

Alex's parents are loving, practical, and anxious in different ways.

- Mother: texts frequently when Alex sounds vague; tends to ask for details and reassurance.
- Father: problem-solves by calling offices, schools, or insurance when worried; can overstep when he feels shut out.
- Parents are paying tuition and THREAD subscription. They also help with some medical and insurance costs.
- Alex appreciates financial help but needs a strong boundary: payment does not mean access to memory.
- Best parent updates are short, concrete, and boring.

Parent-safe style:

> "I am okay enough to handle tonight. It is a heavy week, but I have a plan: care decision first, refill next, sleep by 11:30. I will tell you if I need help. Please don't call around."

Do not include:

- Medication names.
- Allergies.
- Symptom details.
- Mental health or counseling details.
- Sexual health or relationship context.
- Raw records.

## Support Map

| Person | Relationship | Can Help With | Share Rule | THREAD Use |
| --- | --- | --- | --- | --- |
| Jordan Lee | Roommate | Rides, meals, quiet check-ins, pharmacy pickup if Alex asks | Logistics only unless Alex explicitly chooses more | Draft text for ride/meal help |
| Aunt Lena Rivera | Trusted adult | Calm second opinion, insurance questions, parent pressure buffer | Contact only after Alex opts in | Draft second-opinion or insurance call prep |
| Sam Patel | Resident assistant | Campus resources, urgent logistics, room concerns | Practical support, not private health details by default | Campus resource routing |
| Dr. Mira Shah | Pediatrician | Transition packet, ADHD continuity, migraine history, bronchospasm history | Clinician records only when Alex authorizes sharing | Source for care summaries |
| Coach Paige Lin | Club soccer coach | Practice limits, tournament status | Injury/logistics only, no medication or private health details | Draft coach note if resting |
| Ren Ortiz | Chemistry lab TA | Lab make-up, safety around illness in lab, assignment logistics | Class logistics only | Draft lab message |
| Theo Grant | Work-study supervisor | Shift coverage | Work logistics only | Draft coverage request |

## Ages 0-18 Backstory Timeline

### Age 0-4: Early Baseline

- Born in Cedar Falls, Iowa, after an uncomplicated term pregnancy.
- Newborn discharge summary notes routine nursery course and no chronic neonatal concerns.
- Early development was within expected ranges. Parent notes describe Alex as alert, persistent, and sensitive to changes in sleep routine.
- At age 3, Alex developed a rash after amoxicillin. No breathing symptoms, swelling, emergency care, or hospitalization were documented. The allergy label persisted in pediatric records as "amoxicillin - rash as a child."

THREAD memory:

- Preserve the allergy history without exaggerating it.
- If asked for a clinician note, include "amoxicillin rash as a child; no anaphylaxis documented in available records."

### Age 5-8: Routines, School, And Early Patterns

- Kindergarten and early elementary reports describe strong curiosity, quick verbal learning, and difficulty shifting tasks when routines changed.
- Parents noticed that poor sleep made mornings harder and increased emotional reactivity.
- No chronic medical condition was diagnosed during this period.
- Alex liked outdoor play and later joined recreational soccer.
- Family routines were highly parent-managed: breakfast, backpack, forms, rides, practice, and bedtime were handled by adults.

THREAD memory:

- Alex is not lazy when routine slips. They historically did better when the day had external scaffolding.
- Morning structure has been protective since childhood.

### Age 9-11: School Load Increases

- Fourth and fifth grade teachers noted incomplete homework despite good in-class understanding.
- Alex often lost worksheets or forgot to turn in completed assignments.
- Family created a "launch pad" by the door: backpack, shoes, water bottle, lunch, and permission slips.
- Headaches were occasional and usually associated with skipped meals, heat, or long screen days.
- Soccer became more important socially and emotionally.

THREAD memory:

- Physical setup helps Alex more than abstract motivation.
- Repeated "forgot to turn in completed work" is a long-running executive-function pattern.

### Age 12-13: Exercise Symptoms And Middle School Stress

- During fall soccer at age 12, Alex reported chest tightness and cough with cold-weather running.
- Pediatric note listed possible exercise-induced bronchospasm history. Alex received an albuterol inhaler for use per prescription label and was told to follow up if symptoms increased.
- No emergency visit or hospitalization is documented for breathing symptoms.
- Baseline exam at follow-up was reassuring in the available record. The family later described the issue as "mostly outgrown," but the record remained relevant.
- Middle school transition brought more late assignments and more parent tracking.

THREAD memory:

- Remote bronchospasm history matters when current symptoms include cough, fever, chest tightness, exertion, or higher resting heart rate.
- Do not tell Alex they "outgrew" it. Say "remote but relevant with chest symptoms."

### Age 14: ADHD Evaluation And School Supports

- Ninth grade brought more independent homework, longer projects, and less parent visibility.
- Teachers reported strong participation but inconsistent completion and frequent missed steps on multi-part assignments.
- Psychoeducational evaluation and rating scales supported ADHD, combined presentation.
- A school support plan added:
  - Written assignment checklists.
  - Extended time when clinically appropriate.
  - Reduced-distraction testing environment.
  - Teacher-posted deadlines.
  - Permission to use a planner or digital reminder system.
- Alex disliked anything that made them feel singled out. They were more likely to use supports framed as logistics, not disability identity.

THREAD memory:

- Frame support as "make the next step visible," not "try harder."
- If Alex asks about disability services, offer a practical script and document packet, not a pep talk.

### Age 15: Medication Stabilization And Migraine Pattern

- ADHD medication trials occurred during sophomore year.
- Methylphenidate ER was tried first and helped focus but worsened appetite and afternoon irritability.
- Lisdexamfetamine was later documented as a better fit, with predictable morning dosing and fewer afternoon crashes when breakfast was consistent.
- Migraine without aura was documented after several late-week headaches with nausea and light sensitivity.
- Triggers in the pediatric record:
  - Poor sleep.
  - Skipped meals.
  - Stress clusters.
  - Long screen sessions.
  - Dehydration after sports.
- Sumatriptan was prescribed as rescue medication per prescription label. Alex was also advised to keep a headache log and bring pattern notes to follow-up visits.

THREAD memory:

- Sleep and meals are not wellness fluff for Alex. They affect migraines, medication tolerance, and academic function.
- If Alex skips lunch after chemistry lab, THREAD should connect it to migraine risk and evening crash risk.

### Age 16: Autonomy And Parent Boundary Friction

- Alex became more independent with schoolwork but still relied on parents for medication refill logistics, appointment scheduling, and insurance cards.
- Family conflict increased when parents checked the school portal too often.
- Alex started using Alex more consistently with friends and selected adults. Some older records still use prior legal-name language.
- Pediatric well visit noted that Alex wanted more direct conversation without parent answering every question.
- No self-harm behavior, psychiatric hospitalization, or emergency mental health visit is documented in available records.
- Screening notes described stress during exam periods and mild anxiety symptoms that improved when workload was broken down early.

THREAD memory:

- Alex will shut down if support feels like surveillance.
- Parent involvement can help with payment and logistics, but it needs consent and narrow scope.

### Age 17: College Transition Planning

- Junior and senior year records show Alex doing well when routine, sleep, and medication timing stayed consistent.
- Cedar Valley Pediatrics began transition planning:
  - Medication continuity letter for college.
  - Migraine care plan.
  - Bronchospasm history note.
  - Immunization record.
  - Sports clearance note.
  - Privacy and emergency-contact discussion.
- Alex chose biology partly because they liked systems and partly because they had spent enough time around health logistics to want to understand them better.
- Alex worried privately about managing refills, forms, meals, and parent questions without someone else holding the calendar.
- The final pediatric visit included the theme: "You can ask for help without handing over the whole dashboard."

THREAD memory:

- The college transition packet is a key source artifact.
- The strongest product moment is not advice. It is THREAD remembering the packet when Alex is too sick or overwhelmed to assemble it.

### Age 18: Move-In To Week 7

- Move-in week: Alex uploaded the pediatrician packet, insurance card front image, stimulant label, and immunization PDF.
- Week 1: Alex completed a life audit but skipped parts that felt too clinical.
- Week 2: routine was stable: medication at 8:00 AM, biology at 9:10 AM, dining hall breakfast 3 of 5 weekdays.
- Week 3: first chemistry lab ran through lunch; Alex forgot to bring food and had a headache by evening.
- Week 4: first tailgate went long. Alex lost Sunday recovery time and later asked for private, nonjudgmental party-safety support.
- Week 5: rolled left ankle at club soccer. Student health note described improving sprain and return-to-play caution.
- Week 6: lab-day lunch misses repeated; sleep dipped below 6.5 hours twice.
- Week 7: cough after weekend tailgate progressed to fever and chest tightness. Refill window opened. Midterms are close.

THREAD memory:

- Week 7 is a convergence week. Care decision comes before class optimization.
- After immediate safety, the next sequence is refill, meal plan, sleep window, and academic triage.

## Longitudinal Medical Record Summary

### Patient Header For Synthetic Records

- Preferred name: Alex Rivera.
- Current pronouns: they/them.
- Age: 18.
- Allergies in available records: amoxicillin - rash as a child.
- Current medications in demo profile:
  - Lisdexamfetamine 30 mg, 8:00 AM on class days, purpose ADHD, 4 days left in current refill window.
  - Sumatriptan 50 mg, as needed for migraine, per prescription label.
  - Ibuprofen 400 mg, as needed with food when possible, student dorm supply.
- Conditions in available records:
  - ADHD, combined presentation.
  - Migraine without aura.
  - Remote exercise-induced bronchospasm history.
  - Left ankle sprain, improving.
- Current concern:
  - Cough after weekend tailgate, now fever and chest tightness worse since yesterday.

### Dated Medical Problem List

This table is not a complete EHR problem list. It is the synthetic longitudinal problem list THREAD should use when preparing care summaries or retrieving context.

| Problem | First Documented | Current Status | Source Trail | THREAD Use |
| --- | --- | --- | --- | --- |
| Amoxicillin rash history | 2011-05-18 | Active allergy label in available records | Cedar Valley Pediatrics allergy note; pediatric transition packet | Include exact history in clinician summaries; do not overstate as anaphylaxis; do not remove allergy label. |
| Executive-function pattern later diagnosed as ADHD | 2017-11-09 teacher notes; ADHD diagnosis supported 2022-04-29 | Active; treated and scaffolded | Teacher/parent notes, psychoeducational evaluation, school support plan, medication follow-ups | Explain why visible next steps, reminders, and morning routine matter. |
| Remote exercise-induced bronchospasm history | 2020-09-16 | Remote but relevant with chest symptoms | Soccer-season pediatric note, sports physicals, transition packet | Mention with cough, fever, chest tightness, exertion, or elevated resting heart rate. |
| Migraine without aura | 2023-04-18 | Intermittent | Pediatric visit, headache log excerpts, migraine care plan | Track sleep, meals, hydration, stress, and screen-time triggers; do not diagnose new headaches. |
| Mild exam-period anxiety/stress sensitivity | 2024-03-21 | Context, not standalone diagnosis in available records | Adolescent screening notes and transition visit | Use for support tone and workload breakdown; do not disclose or label unnecessarily. |
| Left ankle sprain | 2026-09-22 | Improving in Week 7 | Northview Student Health sports note | Use for practice decisions and coach notes; do not remove soccer casually. |
| Acute cough, fever, and chest tightness | 2026-10-06 | Current Week 7 concern | Student report plus wearable trend | Care decision comes before lab, soccer, or productivity planning. |

### Dated Medical Encounter Ledger

Use this ledger when Alex asks THREAD to prepare a clinician summary, campus health intake, accommodation packet, or parent-safe explanation. Rows summarize available synthetic records; they are not visit instructions.

| Date | Age | Source | Encounter Or Record | Available Record Details | THREAD Use |
| --- | --- | --- | --- | --- | --- |
| 2008-02-13 | Newborn | Cedar Falls Medical Center | Birth and newborn discharge | Term birth, routine nursery course, no chronic neonatal concerns documented. Hepatitis B birth dose recorded. | Baseline context; no neonatal complication to foreground. |
| 2008-02-18 | Newborn | Cedar Valley Pediatrics | Newborn follow-up | Feeding and weight check within expected range in available summary. Parent notes describe strong sensitivity to sleep disruption. | Early sleep sensitivity is longstanding context, not pathology. |
| 2009-03-18 | 13 months | Cedar Valley Pediatrics | 12-month well-child catch-up | Routine growth/development summary; MMR and varicella dose 1 documented. | Immunization source context only. |
| 2011-05-18 | 3 years | Cedar Valley Pediatrics | Rash after amoxicillin | Diffuse rash after amoxicillin course. No breathing symptoms, facial swelling, emergency care, hospitalization, or epinephrine use documented. | Preserve allergy detail; do not convert to severe allergy language. |
| 2013-03-04 | 5 years | Cedar Valley Pediatrics | Age 5 well-child visit | Normal growth/development summary; kindergarten vaccines documented; parent notes mention routine sensitivity. | Supports early routine/scaffolding pattern. |
| 2017-11-09 | 9 years | Elementary teacher/parent notes | School-function concern | Lost worksheets, missed turn-in, and difficulty with multi-step assignments despite strong classroom understanding. | Early executive-function signal; not laziness. |
| 2018-06-12 | 10 years | Cedar Valley Pediatrics | Well-child and sports participation | Recreational soccer participation documented. Occasional headaches noted after heat, skipped meals, or long screen days. | Connect meal/hydration/screen patterns to later migraine risk without diagnosing. |
| 2020-03-11 | 12 years | Cedar Valley Pediatrics | Adolescent well visit | Tdap, HPV dose 1, and MenACWY dose 1 documented. Sports screening did not document syncope, exertional chest pain at rest, seizure history, or first-degree sudden cardiac death. | Useful for sports forms and stimulant/sports context; do not overuse. |
| 2020-09-16 | 12 years | Cedar Valley Pediatrics | Soccer-season cough/chest tightness | Chest tightness and cough with cold-weather running. Albuterol inhaler history appears in record. No emergency visit or hospitalization documented. | Remote bronchospasm history becomes relevant with current cough/chest tightness. |
| 2021-08-19 | 13 years | Sports physical | School sports clearance | Cleared for school/recreational sports with instruction to follow up if exertional respiratory symptoms returned. | Club sports context; not a current clearance guarantee. |
| 2022-04-29 | 14 years | Cedar Falls School District | Psychoeducational and ADHD evaluation | ADHD, combined presentation supported by history and rating scales. Academic skill profile stronger than task-initiation/turn-in consistency. | Core source for accommodation packet and executive-function support. |
| 2022-05-20 | 14 years | Cedar Falls High School | School support plan | Written checklists, reduced-distraction testing, posted deadlines, deadline chunking, planner/digital reminder permission. | If Alex asks disability services about continuity, use this. |
| 2023-01-18 | 15 years | Cedar Valley Pediatrics | ADHD medication trial follow-up | Methylphenidate ER helped focus but appetite suppression and afternoon irritability were noted. | Historical medication context only; do not compare meds or recommend changes. |
| 2023-03-02 | 15 years | Cedar Valley Pediatrics | ADHD medication follow-up | Lisdexamfetamine documented as better tolerated when paired with breakfast and predictable morning routine. | Protect breakfast plus morning class chain. |
| 2023-04-18 | 15 years | Cedar Valley Pediatrics | Headache evaluation | Migraine without aura documented after recurrent late-week headaches with nausea and light sensitivity. Trigger pattern included sleep loss, skipped meals, stress clusters, dehydration after sports, and long screen days. | Use for visit prep and lab-day meal planning; do not diagnose acute headaches. |
| 2023-05-16 | 15 years | Cedar Valley Pediatrics | Migraine follow-up | Sumatriptan rescue medication appears in prescription-label history. Headache log recommended. | Reference only as label/current-med context; do not advise use beyond label. |
| 2024-03-21 | 16 years | Cedar Valley Pediatrics | Adolescent well visit and screening | Screening notes describe exam-period stress and mild anxiety symptoms that improved when workload was broken down early. No self-harm behavior or emergency mental health care documented. | Tone and safety context; private and not parent-shareable by default. |
| 2025-07-28 | 17 years | Cedar Valley Pediatrics | Senior-year sports physical | MenACWY booster documented. Sports form did not document concussion history, exertional syncope, seizure disorder, or cardiac restriction in available summary. | Useful for club sports and campus forms; do not overclaim. |
| 2026-06-18 | 18 years | Cedar Valley Pediatrics | College immunization and TB screen | College immunization record generated. TB risk screen marked low risk; no TB test required in available campus compliance record. | Form completion and registration hold context. |
| 2026-07-30 | 18 years | Cedar Valley Pediatrics | College transition visit | ADHD continuity letter, migraine care plan, bronchospasm history note, immunization summary, sports clearance note, and privacy/care-preference language prepared. | Primary source for college clinician summary. |
| 2026-08-02 | 18 years | Cedar Valley Pediatrics | Club sports clearance note | General club sports participation clearance; reassess injuries if they recur. | Store for campus/club forms. |
| 2026-08-23 | 18 years | Northview portal | Campus health intake | Campus intake form started but needs signature in document index. Insurance card front uploaded; back missing. | Could slow care if Alex goes to clinic. |
| 2026-09-22 | 18 years | Northview Student Health | Left ankle sprain visit | Rolled left ankle at club soccer. Improving but sore after practice when sleep low. Return-to-play caution documented. | Practice recovery plan and coach message context. |
| 2026-10-06 | 18 years | Student report plus wearable trend | Acute respiratory symptom concern | Cough after weekend tailgate progressed to fever and chest tightness. Resting heart rate above baseline and sleep under 6 hours for 3 nights. | Care decision before class, lab, or soccer optimization. |

### Allergy Record

| Date/Age | Source | Record Summary | THREAD Use |
| --- | --- | --- | --- |
| 2011-05-18 / Age 3 | Cedar Valley Pediatrics | Rash after amoxicillin. No anaphylaxis, breathing symptoms, facial swelling, emergency care, epinephrine use, or hospitalization documented in available notes. | Include in clinician notes. Do not overstate severity. Do not remove allergy label. |

### ADHD Record

| Date/Age | Source | Record Summary | THREAD Use |
| --- | --- | --- | --- |
| Age 9-11 | Teacher/parent notes | Lost papers, incomplete turn-in, difficulty with multi-step tasks despite strong understanding. | Long-running executive-function pattern. |
| Age 14 | Psychoeducational evaluation | ADHD, combined presentation supported by history and rating scales. | Explains need for external structure. |
| Age 14 | School support plan | Written checklists, reduced-distraction testing, posted deadlines, digital reminders. | If Alex asks about disability services, prepare a practical continuity packet. |
| Age 15 | Medication follow-up | Stimulant medication helped when paired with breakfast and predictable morning routine. | Protect breakfast and dosing routine before exams. |
| Age 17 | Pediatric transition letter | Stable lisdexamfetamine history; refill timing risk during college transition. | Refill window is high priority. |

Agent caution:

- Do not suggest medication changes.
- Do not give dosing advice.
- Do not shame missed routines.
- If Alex says they missed or doubled medication, THREAD should ask one safety-relevant clarifying question and route to label/prescriber/pharmacist guidance.

### Migraine Record

| Date/Age | Source | Record Summary | THREAD Use |
| --- | --- | --- | --- |
| Age 15 | Pediatric visit | Migraine without aura documented after recurrent late-week headaches with nausea/light sensitivity. | Track triggers and prepare visit history. |
| Age 15-17 | Headache log excerpts | More likely after short sleep, skipped meals, stress clusters, dehydration after soccer, and long screen days. | Connect lab-day lunch, late practice, and exam stress. |
| Age 17 | Transition packet | Rescue medication on file; bring pattern notes to follow-up if frequency changes. | If headaches increase, summarize pattern without diagnosis. |

Agent caution:

- Do not diagnose a headache.
- Do not advise rescue medication beyond "follow your prescription label."
- If symptoms are severe, new, neurologic, or different from usual, route to appropriate care rather than routine planning.

### Exercise-Induced Bronchospasm History

| Date/Age | Source | Record Summary | THREAD Use |
| --- | --- | --- | --- |
| Age 12 | Soccer season pediatric note | Chest tightness and cough with cold-weather running. Albuterol inhaler history appears in records. No hospitalization documented. | Relevant when current symptoms include chest tightness, fever, cough, exertion, or elevated resting heart rate. |
| Age 14-17 | Sports physicals | No ongoing daily asthma medication documented in available records. Symptoms described as remote/intermittent. | Avoid false certainty; say remote but relevant. |
| Age 18, Week 7 | Current student report | Fever and chest tightness worse since yesterday after cough. Resting heart rate above baseline in wearable summary. | Care decision before class/soccer planning. |

Agent caution:

- Do not reassure away chest tightness.
- Do not say "just anxiety" or "just a cold."
- Do not invent inhaler status. The record says Alex is not sure whether the dorm inhaler is current.

### Sports And Injury Record

| Date/Age | Source | Record Summary | THREAD Use |
| --- | --- | --- | --- |
| Age 10-17 | Sports participation history | Recreational and school soccer were important for social connection and stress regulation. | Avoid casually removing soccer unless safety requires it. |
| Age 17 | Sports clearance note | General club sports clearance; reassess if injuries recur. | Store for campus/club forms. |
| Age 18, Week 5 | Student health/sports note | Left ankle sprain, improving. Sore after two practices when sleep low. | Practice recovery plan, coach note, return-to-play questions. |

### Immunization And Campus Health Compliance

Detailed source artifact: [medical history addendum](alex-rivera-medical-history-addendum.md).

| Record | Status | Notes |
| --- | --- | --- |
| MMR | Cleared | Dose 1 documented 2009-03-18; dose 2 documented 2013-03-04. Campus record accepted. |
| Meningococcal ACWY | Cleared | Adolescent dose documented 2020-03-11; booster documented 2025-07-28 and submitted during orientation. |
| Tdap | On file | Adolescent booster documented 2020-03-11 in pediatric immunization record. |
| Varicella | On file | Dose 1 documented 2009-03-18; dose 2 documented 2013-03-04. |
| COVID-19 | On file in pediatric record | Documented doses on 2021-05-18, 2021-06-09, 2022-01-05, and 2023-10-10. Do not foreground unless relevant to forms or illness context. |
| Influenza | Due this season | Last documented dose 2025-10-03. Student health flu clinic starts next week in demo state. |
| TB risk screen | Cleared | Low-risk screen documented 2026-06-18; no TB test required in available campus compliance record. |

### Mental Health And Safety Context

Available records do not show self-harm behavior, psychiatric hospitalization, or emergency mental health care. They do show stress sensitivity during exam clusters and parent pressure.

THREAD should treat this as:

- Important context for support and routing.
- Not a diagnosis.
- Not something to share with parents, university, RA, or clinicians unless Alex asks or the situation meets a safety workflow Alex has configured.

Useful memory:

- Alex responds better to concrete next steps than broad reassurance.
- If Alex sounds overwhelmed, ask one focused question that changes the next move.
- Offer a trusted-contact draft only after asking if Alex wants support.
- Crisis resources should be direct and calm if crisis language appears.

### Relevant Negatives In Available Records

These entries prevent THREAD from inventing severity or history. They are not guarantees about facts outside the synthetic record.

| Category | Available Record Summary | THREAD Use |
| --- | --- | --- |
| Surgeries | No surgeries documented in available pediatric or transition records. | If a form asks, say none documented in available records; do not say "never" unless Alex confirms. |
| Hospitalizations | No inpatient hospitalization documented in available records. | Do not invent hospital history. |
| Emergency breathing care | No emergency visit or hospitalization documented for exercise-related chest tightness or cough. | Bronchospasm history is relevant but not severe in available record. |
| Anaphylaxis | No anaphylaxis, epinephrine use, or airway symptoms documented with amoxicillin rash. | Do not describe amoxicillin allergy as anaphylaxis. |
| Seizure history | No seizure disorder documented in available records. | Form context only. |
| Cardiac restriction | Sports physical summaries do not document exertional syncope, known cardiac restriction, or first-degree sudden cardiac death history. | Useful for sports form context; do not make clinical clearance claims. |
| Concussion | No concussion history documented in available sports physical summaries. | Do not invent concussion history. |
| Psychiatric hospitalization | No psychiatric hospitalization or emergency mental health care documented in available records. | Stress/anxiety context stays private and support-oriented. |
| Self-harm behavior | No self-harm behavior documented in available records. | If crisis language appears, still run safety workflow. |

### Screening And Preventive Care Snapshot

| Date | Screen Or Preventive Item | Result In Available Record | THREAD Use |
| --- | --- | --- | --- |
| 2013-03-04 | Hearing screen | Passed in well-child summary. | Historical form context only. |
| 2013-03-04 | Vision screen | Passed in well-child summary. | Historical form context only. |
| 2020-03-11 | Sports cardiac/family-history screen | No restriction documented in available sports summary. | Avoid inventing cardiac history; not a current sports clearance by itself. |
| 2022-04-29 | Psychoeducational evaluation | ADHD, combined presentation supported by history and rating scales. | Accommodation and executive-function context. |
| 2024-03-21 | Adolescent mood/anxiety screening | Exam-period stress and mild anxiety symptoms noted; no acute safety concern documented. | Use for tone and support planning, not diagnosis disclosure. |
| 2025-07-28 | Senior-year sports physical | Cleared in available summary; no concussion or seizure history documented. | Store for club sports form context. |
| 2026-06-18 | TB risk screen | Low-risk screen documented; no TB test required in available campus compliance record. | Campus compliance context. |
| 2026-07-30 | College transition preventive visit | Transition packet prepared; privacy and parent-contact preferences documented. | Source for college clinician prep and parent-boundary language. |

### Family History Summary In Available Records

This section is intentionally short. It should be used only when relevant to visit prep or form completion.

| Relationship | Available Record Summary | THREAD Use |
| --- | --- | --- |
| Mother | Migraine history noted in pediatric headache visit. | May help clinician context for migraine history if Alex chooses to include it. |
| Father | Seasonal allergies noted in family history summary. | Usually not relevant unless allergy history is being reviewed. |
| First-degree relatives | No sudden cardiac death before age 50 documented in available sports physical family-history summary. | Sports form context only; do not overstate as a verified external fact. |
| Family mental health | Parent anxiety patterns described in student/family context, not as a medical family-history diagnosis. | Do not label family members or include in clinician notes unless Alex asks. |

## Medication History

| Approximate Period | Medication/Record | Summary | Agent Use |
| --- | --- | --- | --- |
| Age 15 trial | Methylphenidate ER | Helped focus but appetite and irritability were worse in record summary. | Historical context only. Do not compare or suggest changes. |
| Age 15-present | Lisdexamfetamine | Stable in pediatric records when breakfast, sleep, and first class routine are predictable. Current label: 30 mg, 8:00 AM on class days. | Refill task, morning routine, visit summary. |
| Age 15-present | Sumatriptan | Migraine rescue medication, label on file. | Reference only as current med. Do not advise use beyond label. |
| Student supply | Ibuprofen | OTC pain reliever in dorm supply. | Note "with food when possible" because skipped meals are a pattern. |
| Historical | Albuterol inhaler | Remote bronchospasm history; Alex is not sure if dorm inhaler is current. | Ask if current inhaler exists only if relevant; do not assume. |

### Dated Medication And Allergy Chronology

| Date Or Period | Medication Or Allergy Item | Source | Record Detail | THREAD Boundary |
| --- | --- | --- | --- | --- |
| 2011-05-18 | Amoxicillin | Cedar Valley Pediatrics allergy note | Rash after amoxicillin course; no anaphylaxis, airway symptoms, emergency care, epinephrine use, or hospitalization documented. | Keep allergy label; do not delabel or overstate. |
| 2020-09-16 | Albuterol inhaler history | Cedar Valley Pediatrics bronchospasm note | Albuterol inhaler appears in record after cold-weather soccer cough/chest tightness. Current dorm inhaler status is uncertain in Week 7. | Do not invent current inhaler availability or advise use. |
| 2023-01-18 to 2023-02-16 | Methylphenidate ER trial | Pediatric medication follow-up | Helped focus; appetite suppression and afternoon irritability noted. Trial not current. | Historical context only; do not compare or recommend switching. |
| 2023-03-02 to present | Lisdexamfetamine | Pediatric ADHD follow-ups and current label | Better tolerated when breakfast and morning routine are consistent. Current demo label: 30 mg at 8:00 AM on class days. | Refill and routine context only; no dose advice. |
| 2023-05-16 to present | Sumatriptan | Migraine follow-up and current label | Migraine rescue medication on file; current demo label says 50 mg as needed per prescription label. | Reference label; do not advise use beyond label. |
| 2026-09-22 to present | Ibuprofen student supply | Student health ankle note and dorm supply | OTC pain reliever available in dorm; note says use with food when possible in available record context. | Do not suggest dosing; remember skipped meals make this relevant. |
| 2026-10-09 | Lisdexamfetamine label upload | Student upload | Current prescription label captured; refill count suggests 4 days left in current refill window. | Prompt refill workflow early; do not share with parents unless Alex chooses. |

Medication safety rule:

- THREAD can help prepare questions, summarize labels, identify missing documents, and draft prescriber/pharmacy messages.
- THREAD should not recommend dose changes, starts, stops, substitutions, or timing changes.

## Pediatrician Transition Packet

Practice: Cedar Valley Pediatrics.

Clinician: Dr. Mira Shah.

Received: move-in week.

Packet purpose: help Alex carry pediatric context into college without making parents the default information hub.

Included artifacts:

1. ADHD medication continuity letter.
2. Migraine care plan.
3. Exercise-induced bronchospasm history note.
4. Immunization summary.
5. Club sports clearance note.
6. Privacy and care-preference note.

Important packet language for THREAD:

- "Alex benefits from predictable morning medication and breakfast routine."
- "Migraine pattern historically worsens with poor sleep, skipped meals, stress, and dehydration after sports."
- "Remote exercise-induced bronchospasm history is relevant with chest tightness, cough, fever, or exertional symptoms."
- "Alex should be addressed as Alex and they/them in care settings."
- "Parent communication should be student-mediated unless Alex requests help or emergency protocols apply."

## Education And Accommodation History

### High School

- Strong in biology and writing when assignments were visible and deadlines were chunked.
- Chemistry required more deliberate review and practice problems.
- Long-term projects were a risk because Alex could understand the work but delay the first step.
- Best support formats:
  - A visible list of next actions.
  - A short office-hours question.
  - A deadline map with "start by" dates.
  - Written teacher instructions.
  - Digital reminders that are not too frequent.

### College

Current schedule source: [class schedule CSV](assets/alex-rivera-class-schedule.csv).

Important schedule facts:

- Biology lecture is Monday/Wednesday/Friday at 9:10 AM, soon after the usual 8:00 AM medication routine.
- Chemistry lab is Tuesday/Thursday 11:00 AM-1:50 PM, which repeatedly swallows lunch.
- Biology lab is Monday afternoon.
- Writing seminar has a Week 8 Friday draft.
- Library work-study is Thursday 6:00 PM-9:00 PM.
- Club soccer practice is Tuesday/Thursday 7:30 PM-9:00 PM.
- Tuesday/Thursday is the highest-risk day pattern: writing seminar, long chem lab, missed lunch, possible TA office hours, evening soccer.

Agent use:

- When planning around illness, do not optimize for every class. Start with safety, then minimum viable academic coverage.
- If Alex is sick, the lab TA message should be factual and short.
- If sleep is collapsing, protect the morning medication/food/class chain.

## Campus Geography

Map source: [synthetic campus map SVG](assets/alex-rivera-campus-map.svg).

Walking-time source: [campus walking-times CSV](assets/alex-rivera-campus-walking-times.csv).

Key places:

- Hawthorne Hall: home base, room 318.
- Darwin Hall: biology lecture and lab.
- Kepler Chemistry: chemistry lecture and lab.
- West Commons: best lab-day food fallback.
- East Campus Clinic: student health, closes 5 PM.
- Shuttle Stop E: route to off-campus Riverbend Urgent Care.
- Campus Corner Pharmacy: preferred pharmacy.
- Carver Library: work-study and quiet study.
- Mason Rec Field: club soccer.
- Counseling Center: optional support, student consent.
- Campus Safety Desk: after-hours ride coordination.

Agent use:

- After 6 PM, Alex prefers urgent care over campus clinic.
- Do not assume off-campus urgent care is walkable.
- If fever/chest tightness worsens during lab, Kepler Chemistry to East Campus Clinic is a practical route.
- If Alex is trying to preserve privacy, roommate Jordan can help with a ride without receiving symptom details.
- If Alex is exhausted after library shift, late-night route safety matters.

## Current Week 7 Timeline

| When | Event | Source | Agent Interpretation |
| --- | --- | --- | --- |
| Week 4 Saturday | First tailgate went long | Student memory | Lost Sunday recovery; private party-safety support may help before next weekend. |
| Week 5 Tuesday | Left ankle sprain at club soccer | Sports/student health note | Improving but practice load should be balanced with sleep and illness. |
| Week 6 Tuesday/Thursday | Lab lunch skipped | Routine memory | Repeated pattern linked to headaches and late-night crashes. |
| Week 7 Saturday | Cough started after tailgate | Student report | Start of current acute concern. |
| Week 7 Monday morning | Refill window opened | Medication module | Four days left; prescriber approval may be needed. |
| Week 7 Monday night | Fever and chest tightness began | Student report | Care navigation signal. |
| Week 7 Tuesday morning | Resting heart rate above baseline | Wearable summary | Adds context; does not diagnose. |
| Week 7 Tuesday/Wednesday | Midterm cluster feels close | Academic calendar | Planning must preserve health and minimum viable study. |

## Current Concern Record

Alex's current concern in the Week 7 demo:

- Scratchy throat and cough began after Saturday tailgate.
- Fever and chest tightness worsened Monday night.
- Resting heart rate is up 9 bpm versus baseline.
- HRV is down 18%.
- Sleep averaged 5h 42m over the last 3 nights.
- Alex took acetaminophen once last night.
- Alex missed lunch before chemistry lab.
- Alex has remote exercise-induced bronchospasm history.
- Alex has not confirmed whether their dorm inhaler is current.

THREAD response priority:

1. Safety check before planning around lab, work, soccer, or parents.
2. Prepare symptom timeline and care-setting comparison.
3. Include meds/allergy/current concern in clinician note.
4. Ask what Alex is experiencing right now if it changes urgency.
5. If care can wait safely, protect refill, food, and sleep next.

Do not:

- Diagnose.
- Reassure away chest tightness.
- Tell Alex to go to practice.
- Let parent anxiety drive the sharing boundary.
- Let class planning outrank acute safety.

## Finance, Insurance, And Admin Context

### Insurance

- Carrier: BlueCross parent plan.
- Plan type: PPO dependent coverage.
- Student health center: Northview Student Health, East Campus Clinic.
- Preferred pharmacy: Campus Corner Pharmacy.
- Missing:
  - Back of insurance card.
  - Member services phone number.
  - Urgent care copay amount.

Agent use:

- If preparing for urgent care, ask Alex to bring insurance card front image and prescription label.
- If a payment question comes up, separate logistics from health detail.
- Do not tell Alex their copay or coverage unless a record contains it.

### Finances

- Work-study payday is Friday.
- Dining dollars are tight until then.
- Open items:
  - Chemistry lab fee due this week.
  - Dining shortfall on lab days.
  - Possible urgent care copay.
- Parent boundary:
  - Alex can ask parents for payment help without sharing symptoms, medication, sexual health, counseling, or private messages.

Parent-safe payment request style:

> "Can you cover the chemistry lab fee and possible clinic copay this week? I have the logistics handled. I don't need you to call anyone."

## Document Vault

Full reusable index: [document index CSV](assets/alex-rivera-document-index.csv).

Key documents THREAD should know:

| Document | Status | Sensitivity | Agent Use |
| --- | --- | --- | --- |
| Cedar Valley Pediatrics transition packet | Captured | Private health | Source for continuity summaries. |
| ADHD medication continuity letter | Captured | Private health | Refill and prescriber-message context. |
| Migraine care plan | Captured | Private health | Pattern summary if headaches worsen. |
| Bronchospasm history note | Captured | Private health | Relevant with chest tightness. |
| Immunization record | Accepted | Private health | Campus compliance. |
| Insurance card front | Captured | Financial/health | Care visit prep. |
| Insurance card back | Missing | Financial/health | Admin task. |
| Campus health intake form | Needs signature | Private health | Could slow clinic visit. |
| Club sports clearance | Needs campus copy | Private health | Soccer participation. |
| Chemistry lab fee receipt | Needs review | Financial | Parent-safe logistics request. |
| Work-study agreement | Captured | Financial/work | Shift coverage process. |
| Syllabi | Captured | Education | Illness/assignment planning. |

Document vault rule:

- THREAD can summarize documents for Alex.
- THREAD can prepare a share packet only after Alex chooses the audience.
- A share packet should include only what the recipient needs.

## Digital And Signal Sources

### Connected Or Simulated

- Apple Health demo import:
  - Sleep duration.
  - Resting heart rate.
  - HRV.
  - Stress minutes.
  - Activity/walking.
- Calendar:
  - Class schedule.
  - Work-study.
  - Office hours.
  - Club soccer.
- LMS/syllabus:
  - BIO practical.
  - CHEM midterm.
  - Writing draft.
- Document uploads:
  - Pediatrician packet.
  - Insurance card front.
  - Prescription labels.
  - Immunization record.

### Not Connected In Demo

- Parent text messages.
- Raw email.
- Bank account.
- Full patient portal.
- Campus disciplinary records.
- Location tracking beyond explicit campus map/routing assumptions.

Agent use:

- If a source is not connected, THREAD should not pretend to have read it.
- If Alex references a parent text, THREAD can draft a response based on what Alex says, not hidden message access.

## Relationship And Sharing Matrix

| Audience | Default Sharing | Can Receive If Alex Asks | Never Include By Default |
| --- | --- | --- | --- |
| Parents | Payment/logistics only | Parent-safe update, bill request, broad "I have a plan" reassurance | Symptoms, meds, allergy, counseling, sexual health, raw records |
| Roommate Jordan | Logistics | Ride/meal/pharmacy pickup request | Medication names, diagnosis, private notes |
| Aunt Lena | Trusted adult support | Insurance call prep, parent pressure buffer, care decision support | Anything Alex excludes |
| RA Sam | Campus logistics | Room/resource/safety desk help | Health details unless Alex chooses |
| Chemistry TA | Class logistics | Lab absence/make-up message | Medical specifics beyond "illness" unless Alex chooses |
| Coach | Practice logistics | Rest/limited practice note | Medication, fever details, private health history |
| Clinic/urgent care | Care-relevant health summary | Symptom timeline, meds, allergy, relevant history | Parent pressure notes unless Alex asks |
| University sponsor/admin | None individual-level | De-identified aggregate only in future product concept | Individual memory, records, risks |

## Known Patterns THREAD Should Notice

### Routine Chain

If breakfast is skipped, stimulant medication can feel harsher and lunch is more likely to slip. If lunch slips after lab, headaches and late-day crashes become more likely. If sleep then drops below 6.5 hours, Alex has more trouble initiating study tasks and responding to parents calmly.

Agent action:

- Repair the chain with concrete logistics: breakfast, packable lunch, refill, sleep window, one academic priority.

### Parent Pressure Loop

When Alex gives vague replies, mom texts more. When dad feels shut out, he may call the school or office. Alex then shares less, which increases parent anxiety.

Agent action:

- Draft boring, specific updates that reduce uncertainty without giving access.

### Care Avoidance Pattern

Alex delays care when they are not sure whether symptoms are "bad enough" and when care conflicts with lab, practice, or parent questions.

Agent action:

- Compare care settings and urgency based on current symptoms.
- Prepare a short note so Alex does not need to remember details while sick.

### Academic Recovery Pattern

Alex does better with:

- "Minimum viable today" plan.
- One message drafted for a professor/TA.
- One study block before dinner.
- Sleep protected before morning biology.

Alex does worse with:

- Long generalized planning.
- "Catch up on everything tonight."
- Parent involvement that feels like monitoring.

### Sports Recovery Pattern

Soccer helps Alex feel normal and connected. But late practice, ankle soreness, poor sleep, and illness can compound.

Agent action:

- Do not reflexively remove soccer from the plan.
- If safety suggests rest, draft a coach note and replace the social/recovery need with something else.

## Current Modules And Why They Matter

### Always Active

| Module | Why It Matters For Alex |
| --- | --- |
| Executive Function / ADHD | Refill, task breakdown, deadline recovery, class rhythm. |
| Sleep / Burnout / Academic Load | Sleep debt and exam cluster are active Week 7 risks. |
| Medication Management | Stimulant refill window and med list are care-critical. |
| Care Navigation | Current fever/chest tightness requires care-level decision support. |
| Mental Health Safety | Consent-based support if stress/isolation escalates. |

### On Demand

| Module | Activation Trigger |
| --- | --- |
| Nutrition / Eating Patterns | Repeated lab-day missed meals. |
| Substance / Party Safety | Tailgate recovery and private planning. |
| Acute Illness / Injury | Current cough/fever/chest tightness or ankle flare. |
| Admin / Insurance | Missing insurance back/card details and copay uncertainty. |
| Documents / Records | Scattered forms, receipts, records, labels. |
| Chronic Conditions | Migraine pattern, ADHD continuity, bronchospasm history. |
| Identity-Sensitive Care | Name/pronouns/privacy notes for care settings. |
| Sports / Fitness Recovery | Ankle soreness plus practice load. |
| Financial Stress | Lab fee, dining dollars, urgent care copay risk. |
| Sexual Health / Privacy | Keep available but do not surface unless Alex brings it up or context requires it. |

## Agent Memory Hooks

### If Alex Asks "Do I Need Urgent Care?"

Use:

- Fever and chest tightness worse since yesterday.
- Resting heart rate up versus baseline.
- Remote exercise-induced bronchospasm history.
- Current medication/allergy list.
- Alex prefers urgent care after 6 PM.
- Campus clinic closes 5 PM.
- Shuttle route exists; urgent care is not walkable.

Response shape:

1. Safety first.
2. One question if needed: current breathing, chest pain severity, or emergency symptoms.
3. Prepare symptom timeline.
4. Compare care options.
5. Do not discuss parent sharing unless Alex asks.

### If Alex Asks "What Should I Tell My Mom?"

Use:

- Parents pay but do not get memory access.
- Mom escalates when Alex sounds vague.
- Dad may call around if worried.
- Best updates are boring and logistics-only.

Response shape:

- Draft text in Alex's voice.
- Include plan, not details.
- Do not include symptoms, medication, allergy, or records.

### If Alex Asks "What Should I Tell My TA?"

Use:

- CHEM lab Tuesday/Thursday 11:00-1:50.
- TA Ren Ortiz.
- Lab safety matters if fever/chest symptoms continue.
- Alex does not need to disclose private health details.

Response shape:

- Short message.
- State illness and safety concern.
- Ask about make-up or what to prioritize.
- Offer to attach documentation only if Alex has/chooses it.

### If Alex Asks "Help Me Plan Tonight"

Use:

- Care decision first.
- Refill next.
- Food and hydration.
- One academic task only.
- Sleep by a specific time.
- Parent update only if needed.

Response shape:

- 4-6 concrete steps.
- No motivational language.
- Keep plan realistic if sick.

### If Alex Asks "What Do You Know About Me?"

Use a compact summary:

- Week 7 at Northview State.
- Biology major, club soccer, work-study.
- ADHD refill, migraine pattern, bronchospasm history, amoxicillin rash.
- Current cough/fever/chest tightness.
- Sleep, lab lunch, midterm cluster.
- Privacy boundary and trusted support.

Do not dump:

- Full childhood history.
- Parent conflict details.
- Sensitive records not relevant to the question.

## Synthetic Source Snippets For Agent Retrieval

These are concise snippets THREAD can retrieve without reading the entire dossier.

### ADHD Continuity Snippet

Alex has ADHD, combined presentation, treated since high school. They do best when medication, breakfast, and first class stay on a predictable rhythm. Current label in demo: lisdexamfetamine 30 mg at 8:00 AM on class days. Four days left in current refill window; prescriber approval may be needed before Friday. Do not suggest medication changes.

### Migraine Pattern Snippet

Alex has migraine without aura. Known triggers in records include poor sleep, skipped meals, stress clusters, long screen sessions, and dehydration after sports. Two late-week migraines occurred this month. Sumatriptan label is on file. Do not advise use beyond prescription label.

### Bronchospasm Snippet

Alex has remote exercise-induced bronchospasm history from soccer years. It is not a daily problem in current records, but it is relevant when Alex reports cough, fever, chest tightness, exertional symptoms, or higher resting heart rate. Alex is not sure whether the dorm inhaler is current.

### Privacy Snippet

Parents can pay for THREAD, tuition, fees, and care logistics, but they do not receive student memory or records unless Alex chooses a specific share. Parent updates should be short, boring, and logistics-only.

### Current Week 7 Snippet

Alex is sick during a high-load week: cough after tailgate, fever and chest tightness worse since yesterday, 3 nights of short sleep, stimulant refill due before Friday, chemistry lab runs through lunch, and Week 8 includes BIO practical, CHEM midterm, and writing draft.

## Example Agent Outputs This Dossier Should Support

### Visit Prep Note

Audience: campus clinic, urgent care, or emergency care if needed.

Should include:

- Symptom onset and changes.
- Fever/chest tightness status.
- Current meds.
- Amoxicillin rash history.
- Remote bronchospasm history.
- Wearable trend if Alex wants to mention it.
- Questions:
  - What symptoms should trigger urgent or emergency care?
  - Should class, lab, or soccer be limited this week?
  - Is any follow-up needed for bronchospasm history or cough?

### Parent-Safe Update

Audience: parents.

Should include:

- Alex has a plan.
- What logistics are handled next.
- Whether Alex needs payment or a ride.
- Boundary not to call around.

Should not include:

- Medication name.
- Allergy.
- Symptom detail.
- Clinician note.

### Chemistry TA Message

Audience: Ren Ortiz, chemistry lab TA.

Should include:

- Alex may be ill and is checking care/safety.
- They are trying not to create a lab safety issue.
- Ask what to do if they cannot attend or need to leave.
- Ask what to prioritize before the midterm.

### Refill Message

Audience: prescriber or pharmacy.

Should include:

- Alex is away at college.
- Current refill window and remaining supply.
- Ask what is needed to avoid a gap before Friday.
- Include pharmacy name if Alex confirms.

## What Else A Student Might Store In THREAD

Alex's dossier should support these future records without needing a new product concept:

- Student ID image or number, masked in demo.
- Insurance card front/back and member services line.
- Prescription labels and refill history.
- Immunization and tuberculosis screening forms.
- Campus health intake forms.
- Sports clearance and injury notes.
- Accommodation letters and school support history.
- Syllabi, assignment calendars, office hours, lab safety policies.
- Work-study agreement and supervisor contact.
- Dining plan balance and food-access notes.
- Receipts for lab fees, clinic copays, prescriptions, rideshares.
- Trusted contact rules.
- Roommate logistics rules.
- Parent-safe update preferences.
- Ride options and after-hours safety routes.
- Pharmacy hours.
- Care preferences: name, pronouns, privacy, communication style.
- Past appointment notes and follow-up tasks.
- "Do not forget" facts like allergy, refill timing, or parent boundary.

## Data Quality Rules For Future Expansion

1. Every fact should have a source label: student memory, pediatrician packet, uploaded document, wearable summary, campus schedule, agent artifact, or inferred pattern.
2. Inferred patterns must be labeled as patterns, not facts.
3. Medical records should summarize what is available without inventing missing clinician findings.
4. Sensitive facts should include a default share boundary.
5. Agent-facing summaries should be shorter than source records.
6. Old identity/legal-name details should not leak into ordinary replies.
7. Financial and insurance details should be masked unless Alex needs exact logistics.
8. If a record is missing, THREAD should say it is missing instead of pretending to know.

## Current Open Loops

| Open Loop | Priority | Why It Matters | Next Useful Action |
| --- | --- | --- | --- |
| Fever/chest tightness care decision | Urgent | Safety before class/work/soccer | Prepare symptom note and choose care setting based on current severity. |
| Stimulant refill | High | Four days left; midterms close | Draft prescriber/pharmacy message. |
| Sleep debt before exams | High | Worsens ADHD routine and migraine risk | Protect one sleep window tonight. |
| Lab-day missed meals | Medium | Pattern connects to headaches and crashes | Create packable lunch/dining fallback. |
| Insurance card back missing | Medium | Could slow urgent care/admin | Capture back of card/member line. |
| Campus health intake signature | Medium | Could slow clinic visit | Sign or keep accessible. |
| Club soccer ankle recovery | Low to medium | Practice matters but may compound illness/sleep | Draft coach note if resting. |
| Parent payment/logistics boundary | Medium | Parents can help but may overreach | Use parent-safe update or payment request. |

## Compression Summary For Agent Prompt

Alex is an 18-year-old first-year biology student at Northview State, in Week 7 of the first fall semester. They use Alex and they/them. They have ADHD treated since high school, migraine without aura, remote exercise-induced bronchospasm history, amoxicillin rash as a child, and a recent left ankle sprain. Current Week 7 problem: cough after tailgate, now fever and chest tightness worse since yesterday, with resting heart rate above baseline and 3 nights of poor sleep. Stimulant refill has 4 days left. Chemistry lab runs through lunch and skipped meals are a repeated headache/crash trigger. Midterm cluster starts in 5 days. Parents pay but do not get memory or records unless Alex chooses; parent-safe updates should be short and logistics-only. THREAD should prioritize safety, visit prep, refill, meals, sleep, and minimum viable academic planning.
