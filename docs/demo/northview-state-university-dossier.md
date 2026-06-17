# Northview State University Deep Dossier

Canonical synthetic source file for the THREAD college-life agent demo.

Northview State University is a fictional institution created for this repository, placed in the real town of Cedar Falls, Iowa for demo purposes. The university, campus, offices, policies, routes, buildings, staff names, forms, phone extensions, shuttle schedules, and outside care partners in this file are demo data. They should not be treated as a real college, a real medical provider, a real transportation network, or a real legal/policy source.

This dossier exists so THREAD can reason over Alex Rivera and Maya Thompson's campus context without inventing campus facts. It gives the agent a stable institutional world: where students live, how campus health works, which buildings matter, what a lab absence means, how dining handles allergy and celiac constraints, how parent access works, and what communication should look like when a student is sick, stressed, or trying to protect privacy.

## Linked Artifacts

The Markdown file is the complete human-readable dossier. These linked files are structured views of the same synthetic campus dataset.

- [Synthetic Northview campus map](assets/northview-state-campus-map.svg)
- [Building directory](assets/northview-state-building-directory.csv)
- [Academic calendar, 2026-2027](assets/northview-state-academic-calendar-2026-2027.csv)
- [Health access matrix](assets/northview-state-health-access.csv)
- [Shuttle and route schedule](assets/northview-state-shuttle-schedule.csv)
- [Dining and allergy matrix](assets/northview-state-dining-allergy-matrix.csv)
- [Policy index](assets/northview-state-policy-index.csv)
- [Contact directory](assets/northview-state-contact-directory.csv)

## One-Screen Summary

Northview State is a fictional mid-sized public university located in Cedar Falls, Iowa. The current demo is anchored in Week 7 of the Fall 2026 semester. Two first-year students in THREAD are using Northview systems:

- Alex Rivera: first-year biology student in Hawthorne Hall, with acute illness symptoms, ADHD medication continuity, migraines, lab-day meal gaps, club soccer, and parent privacy boundaries.
- Maya Thompson: first-year mechanical engineering student in Maple Hall, with Type 1 diabetes, celiac disease, anaphylaxis risk, asthma, design-studio late nights, dining constraints, and parent data-boundary pressure.

THREAD should use Northview context to make the next step concrete. It should not recite the campus encyclopedia. If a student asks "what do I do now?", the useful answer is usually a routed action:

- Care decision first when symptoms are concerning.
- Short factual message to the right campus person.
- Correct building, hours, and route.
- Documents to bring.
- Privacy boundary to preserve.
- Minimum viable academic/admin plan after safety is handled.

## Demo Anchor

- Institution: Northview State University.
- Institution type: fictional public university.
- Real town anchor: Cedar Falls, Iowa.
- Campus setting: fictional Northview State campus placed in Cedar Falls for local/weather/maps/community demos.
- Academic year: 2026-2027 synthetic calendar.
- Current THREAD demo moment: Fall 2026, Week 7.
- Week 7 date anchor: Monday, October 5, 2026 through Sunday, October 11, 2026.
- Week 8 academic pressure window: Monday, October 12, 2026 through Sunday, October 18, 2026.
- Default campus time zone: America/Chicago.
- Student record owner: the student.
- Parent/payer rule: payment does not create access to THREAD memory, health details, messages, or document vault items.

## Real-Town Boundary

Cedar Falls, Iowa is a real place. Northview State University is not.

THREAD may use the real-town anchor for demo features that benefit from real-world locality, such as weather context, broad regional travel planning, time zone, nearby-city language, and community-context prototypes. THREAD should still verify live facts before using current local information such as business hours, weather, events, transit, pharmacies, urgent care locations, road closures, or emergency resources.

Synthetic Northview data remains the source of truth for:

- Campus building names.
- Campus walking routes.
- Campus shuttles.
- Student health, counseling, disability, residence-life, and safety offices.
- Campus Corner Pharmacy.
- Riverbend Urgent Care.
- Staff names, extensions, portals, forms, and policies.

Do not merge synthetic Northview offices with real Cedar Falls institutions unless a future artifact explicitly maps them.

## Product Meaning Of This Dossier

THREAD should behave like a private operator that understands the campus world. This dossier should help the agent avoid generic advice like "contact your school" when a useful answer can name the actual synthetic office, document, route, or message target.

Examples:

- If Alex has fever and chest tightness before chemistry lab, THREAD should know Kepler Chemistry is 8 minutes from East Campus Clinic, that clinic closes at 5 PM, and that Riverbend Urgent Care is not walkable.
- If Alex needs a stimulant refill, THREAD should know Campus Corner Pharmacy is the preferred pharmacy, Northview Student Health may require documentation for continuation, and parent payment does not justify sharing medication details.
- If Maya misses a gluten-safe dinner after design studio, THREAD should know which dining venues have late fallback options, when disability/dining documentation is relevant, and that celiac details should not be shared with teammates by default.
- If either student needs to tell a professor or TA, THREAD should draft a short, factual logistics note and avoid unnecessary medical details.
- If either parent asks for direct access, THREAD should explain the student-owned record model and offer a student-approved summary instead.

## Data Contract For Agent Use

### Treat As Canonical In This Demo

- Building names, zones, and walking/route relationships in this dossier and linked assets.
- Northview office names, synthetic extensions, portals, hours, and process notes.
- Fall 2026 Week 7/Week 8 academic timeline.
- Student-owned privacy model.
- Alex and Maya campus context from their respective dossiers and seed profiles.

### Treat As Synthetic And Non-Operational

- Phone numbers, extensions, portal names, staff names, office hours, routes, and policies.
- Medical service descriptions and urgent-care routing.
- Campus safety and emergency process descriptions.
- Accommodation, FERPA-style, insurance, and billing process descriptions.

### Never Invent

- Real-world campus contact details.
- A clinician appointment.
- A diagnosis.
- Medication dosing advice.
- Parent notification.
- Emergency-contact activation.
- University disciplinary reporting.
- Insurance coverage or copay facts not present in the student profile or this dossier.
- A guarantee that an absence, refill, accommodation, bill, or dining request will be approved.

### Use Careful Language

Use "Northview's demo policy says..." or "In this synthetic campus dataset..." when the context might otherwise sound like a real policy. When drafting student-facing text, do not clutter every sentence with disclaimers; just keep the action grounded and private.

## Institutional Identity

Northview State is built around a compact main campus with a growing east STEM corridor and a mixed residential/commercial edge called Campus Corner.

Synthetic enrollment profile:

- Undergraduate enrollment: 13,800.
- Graduate enrollment: 2,400.
- First-year residential requirement: one year, with health and disability exceptions.
- First-generation undergraduate share: 34 percent.
- Pell-eligible undergraduate share: 29 percent.
- Students using some form of documented accommodation: 14 percent.
- Students working on campus or in work-study jobs: 22 percent.
- Dining plan participation among first-years: high by default because most first-year housing is meal-plan required.

Academic character:

- Strong introductory STEM sequence with large lectures, smaller recitations, and high-friction lab schedules.
- General education writing seminars with draft deadlines around Week 8.
- First-year advising model that expects students to use faculty office hours and peer tutoring.
- Practical student success problem: Week 7 and Week 8 are where illness, labs, refill windows, dining gaps, homesickness, and parent pressure often converge.

Campus character:

- Main Quad is walkable and well-lit.
- East Campus has the clinic, counseling center, campus safety desk, and shuttle access to Riverbend Urgent Care.
- STEM buildings sit between residence halls and the east services corridor, which makes illness decisions campus-geographic rather than abstract.
- Campus Corner is an off-campus-adjacent retail block used for pharmacy, coffee, late food, and rideshare pickup.

## Core Campus Geography

Northview's campus is easiest to think of as five zones:

| Zone | Buildings | THREAD Meaning |
| --- | --- | --- |
| West Residential | Hawthorne Hall, Maple Hall, Mason Rec Field | Student home base, roommate support, RA support, club sports, after-practice risk. |
| Central Academic | Darwin Hall, Turing Math, Reid Writing Center, Carver Library | Biology, calculus, writing support, quiet study, work-study. |
| STEM East | Kepler Chemistry, Edison Engineering, Foundry Design Studio | Lab policies, design studio late nights, missed meals, practical safety constraints. |
| East Services | East Campus Clinic, Counseling Center, Student Support Center, Campus Safety Desk, Shuttle Stop E | Care routing, counseling, disability services, late ride coordination, urgent-care route. |
| Campus Corner | Campus Corner Pharmacy, Corner Market, Northview Credit Union kiosk | Refill, insurance card, quick food, student finance errands. |

Agent routing notes:

- Do not assume any student can simply walk to urgent care. Riverbend Urgent Care is outside the campus walking perimeter.
- If a student is ill in Kepler Chemistry, East Campus Clinic is closer than the dorms.
- If a student is ill after 5 PM, the campus clinic is closed and the agent should route through after-hours triage, urgent care, campus safety ride coordination, or emergency care depending on the student's described symptoms.
- If a student is trying to preserve privacy, the agent should prefer student-authored messages over office-to-parent escalation.

## Building Directory Highlights

Full structured directory: [building directory](assets/northview-state-building-directory.csv).

### Hawthorne Hall

First-year residence hall on the west residential edge. Alex Rivera lives in room 318.

Operational details:

- Front desk open daily 8:00 AM-11:00 PM during semester.
- RA on-call after desk close through Campus Life duty phone in the synthetic directory.
- Elevator reliability is moderate; sick students may prefer avoiding repeated trips.
- Shared bathrooms and lounges make illness/privacy dynamics relevant.

THREAD use:

- Ask whether Alex wants roommate help before suggesting it.
- Do not tell an RA medical details by default.
- Use Hawthorne as the origin for Alex's walking times and meal fallback planning.

### Maple Hall

First-year residence hall near Hawthorne but closer to West Commons. Maya Thompson lives in room 204.

Operational details:

- Front desk open daily 8:00 AM-midnight.
- Has a small kitchenette on each floor.
- Common fridge space is crowded and not reliable for critical medications or allergy-safe food.

THREAD use:

- Maya's diabetes supplies and gluten-free food should be treated as private and operationally important.
- Roommate Priya can help with logistics if Maya opts in.
- Do not route CGM screenshots to parents.

### Darwin Hall

Biology lecture, biology labs, faculty offices, and the Bio Learning Lab.

Operational details:

- Main lecture rooms on floors 1-2.
- Labs on lower level and floor 3.
- Faculty offices on floor 3.
- Bio Learning Lab open Sunday-Thursday evenings during Weeks 5-13.

THREAD use:

- Alex's BIO 111 lecture and lab happen here.
- For illness, use short faculty/TA messages focused on absence, makeup, or prioritization.
- Avoid medical oversharing in academic emails.

### Kepler Chemistry

General chemistry lectures, labs, chemical storage, and TA office hours.

Operational details:

- Lab B14 is lower level.
- Lab attendance is high-friction because makeups require coordination.
- Students with fever, vomiting, significant respiratory symptoms, or impaired concentration should not be casually encouraged into lab; THREAD should route to the student's care/safety decision and a concise TA message.
- Food is not allowed in active lab spaces, making long lab blocks a meal-risk point.

THREAD use:

- Alex's Tuesday/Thursday lab runs 11:00 AM-1:50 PM and repeatedly swallows lunch.
- If symptoms are worsening before lab, care and lab-safety routing should come before productivity planning.
- Kepler to East Campus Clinic is an 8-minute direct route.

### Edison Engineering And Foundry Design Studio

Mechanical engineering classrooms, project bays, shop safety desk, and first-year design studio.

Operational details:

- Design studio often runs into evening project work.
- Shop access requires badge check, closed-toe shoes, and no impaired work.
- Food is allowed only in the studio lounge, not shop zones.

THREAD use:

- Maya's late design-studio blocks can disrupt dinner, glucose stability, sleep, and pump supply routines.
- Studio teammate Marco can receive project-logistics updates, not medical details by default.

### West Commons

Primary first-year dining hall and Alex's best lab-day meal fallback.

Operational details:

- Full service on weekdays.
- Grab-and-go station has limited lunch windows.
- Safe Plate station exists but hours are narrower than general dining.

THREAD use:

- Alex: fast post-lab food fallback after Kepler.
- Maya: Safe Plate may help, but celiac-safe access should be verified through Dining Access when uncertainty repeats.

### North Market

Smaller dining venue near Maple and Edison.

Operational details:

- Later dinner hours than West Commons on studio nights.
- Better packaged options but fewer hot safe options.
- Label reliability is good for top allergens, weaker for cross-contact detail.

THREAD use:

- Useful for Maya when design studio runs late.
- Not enough by itself for celiac confidence if cross-contact uncertainty is the problem.

### Carver Library

Central library, work-study site, quiet study, academic support desk, and late-night safe-walk pickup point.

Operational details:

- Open until midnight Sunday-Thursday in the synthetic semester.
- Circulation desk is Alex's Thursday work-study site.
- Group study rooms book through the MyNorthview portal.

THREAD use:

- Alex may need a shift coverage note if fever persists.
- Library can be a quiet study fallback only after care, sleep, and meal needs are handled.

### Mason Rec Field

Outdoor club sports field west of Hawthorne.

Operational details:

- Club soccer practices Tuesday/Thursday 7:30 PM-9:00 PM.
- Field-edge lighting is weaker after practice than on the Main Quad.
- Campus Safety can coordinate late ride or escort if a student is sick or injured.

THREAD use:

- Soccer matters to Alex as social connection and stress regulation.
- Do not remove soccer casually; route through symptom/injury reality and a short coach note when needed.

### East Campus Clinic

Northview Student Health's main student-facing clinic.

Operational details:

- Semester hours: Monday-Friday 8:00 AM-5:00 PM.
- Walk-in triage window: 8:00 AM-10:00 AM and 1:00 PM-3:00 PM.
- Portal messages are reviewed during business hours.
- Not an emergency department.

THREAD use:

- Good for daytime non-emergency care navigation.
- If symptoms include chest tightness, fever, breathing difficulty, severe allergic reaction, severe low blood sugar, or other red flags, THREAD should not reassure. It should route to appropriate urgent/emergency care based on the student's reported severity and local synthetic options.

### Counseling Center

Short-term counseling, crisis triage, group therapy, and referral support.

Operational details:

- Located in East Services.
- Same-day brief consult slots Monday-Friday.
- After-hours crisis line is routed through Campus Safety's synthetic dispatch handoff.

THREAD use:

- Do not infer a mental health diagnosis from stress.
- Offer counseling as an option, not a disclosure.
- Do not include counseling interest in parent or academic messages without student consent.

### Student Support Center

Disability and Access Services, academic coaching, student success case management, and accommodation coordination.

Operational details:

- Documentation upload happens through MyNorthview Access.
- Temporary illness accommodations are handled differently from permanent accommodations.
- Dining accommodations can involve Student Support plus Dining Access.

THREAD use:

- For ADHD continuity: help Alex assemble documentation and draft questions.
- For celiac/diabetes dining support: help Maya prepare a concise accommodation packet.
- Do not promise an accommodation will be approved.

### Campus Safety Desk

East Services desk for safety dispatch, late ride coordination, SafeWalk, after-hours building access support, and emergency handoff.

Operational details:

- Desk is staffed 24/7 in the synthetic campus model.
- Campus Safety is not a replacement for emergency medical care.
- Safety staff can help coordinate a ride or dispatch when a student is sick, injured, or unsafe walking alone.

THREAD use:

- Use for practical ride/escort coordination.
- Do not send private medical details unless the student is using an emergency/safety workflow that requires it.

### Campus Corner Pharmacy

Preferred pharmacy for Alex and Maya in the demo profiles.

Operational details:

- Weekday hours: 9:00 AM-6:30 PM.
- Saturday hours: 10:00 AM-2:00 PM.
- Closed Sunday.
- Student ID and insurance card may be needed.
- Controlled medications may require prescriber approval, valid identification, and timing constraints.

THREAD use:

- Refill workflows should start early.
- Do not suggest medication changes.
- Ask which document is missing only if it changes the next step.

## Academic Calendar And Week 7 Context

Full structured calendar: [academic calendar](assets/northview-state-academic-calendar-2026-2027.csv).

Key Fall 2026 dates:

| Date | Event | THREAD Meaning |
| --- | --- | --- |
| August 21-23, 2026 | Move-in and orientation | Student records, immunization forms, portal setup, family boundary setup. |
| August 24, 2026 | Fall classes begin | Week 1 anchor. |
| September 7, 2026 | Labor Day, no classes | Early routine disruption. |
| October 5-11, 2026 | Week 7 | Current demo convergence week. |
| October 12-18, 2026 | Week 8 | Midterm cluster and practicals. |
| November 2, 2026 | Spring registration opens for first-years | Advising and holds matter. |
| November 25-29, 2026 | Thanksgiving break | Travel, medication supply, food safety, parent pressure. |
| December 7-11, 2026 | Last week of classes | Project deadlines. |
| December 14-18, 2026 | Finals week | Sleep, meds, accommodations, dining hours. |

Week 7 is the critical THREAD demo window because:

- Academic stakes are visible but not yet final.
- Students are no longer in orientation mode.
- Parent check-ins often increase when students sound vague.
- Health routines begin to strain under sleep debt and missed meals.
- Lab policies create real constraints.
- Refill windows and insurance details become practical risks.

## Class, Lab, And Absence Norms

Northview's synthetic academic culture favors direct student communication. The agent should help students write concise messages, not overexplain.

General email norms:

- Student sends the message from their university email.
- Include course, section, and specific ask.
- State the impact on attendance or deadline.
- Avoid unnecessary diagnosis or private detail.
- Ask what to prioritize or how to handle missed lab/assignment work.
- Do not copy parents by default.

Lab absence norm:

- Labs require earlier notice when possible.
- Makeup labs are not guaranteed.
- Safety issues matter more than attendance optimization.
- If a student may be contagious, impaired, or physically unsafe, THREAD should not push attendance as the default.

Useful lab message pattern:

> Subject: CHEM 101 Lab B14 today
>
> Hi Ren, I am not well and need to make a care/safety decision before lab today. If I cannot attend, what is the correct makeup or documentation step for today's lab? I will follow up as soon as I know more.
>
> Alex

Agent caution:

- Do not name medications, allergies, diabetes, CGM readings, migraines, panic, or family conflict in academic messages unless the student explicitly asks and it is necessary.
- Do not claim a professor approved something unless the record says so.
- Do not use "emergency" casually in a class note.

## Health Access Model

Full structured matrix: [health access matrix](assets/northview-state-health-access.csv).

Northview health access has four layers:

1. Self-care and document prep for low-risk issues.
2. East Campus Clinic during business hours.
3. After-hours triage and Riverbend Urgent Care route when clinic is closed or unsuitable.
4. Emergency care or emergency services for severe or rapidly worsening symptoms.

THREAD should not decide medical severity alone. It should ask one safety-relevant question when needed, preserve student privacy, and route to care when red flags are present.

### East Campus Clinic

Handles:

- Same-day illness triage.
- Routine student health visits.
- Immunization compliance questions.
- Basic injury evaluation.
- Medication continuity intake, depending on documentation.
- Referral coordination.

Does not handle:

- Emergency care.
- Guaranteed same-day controlled-substance prescribing.
- Parent-driven access without student authorization.
- Specialty management without referral or records.

Agent prep checklist:

- Current symptoms and onset.
- Allergies.
- Current medications.
- Relevant chronic conditions.
- Insurance card.
- Student ID.
- Question list.
- Whether the student wants anyone else involved.

### After-Hours Routing

When East Campus Clinic is closed, Northview's synthetic model uses:

- Nurse advice line through the student health portal.
- Campus Safety ride coordination when walking is unsafe.
- Shuttle Stop E for the Riverbend route when running.
- Riverbend Urgent Care for non-emergency after-hours care.
- Emergency services for severe or rapidly worsening symptoms.

THREAD caution:

- Do not say "wait until morning" when chest tightness, breathing symptoms, severe allergy symptoms, concerning diabetes symptoms, or other red flags are present.
- Do not assume rideshare money, mobility, or privacy.
- If a student wants a parent update, draft a narrow update after the care route is clear.

### Immunization And Compliance

Northview's synthetic first-year health compliance requires:

- MMR record.
- Meningococcal ACWY record.
- Tdap record on file.
- Varicella record or history.
- TB risk questionnaire.
- Insurance or waiver form.
- Optional but promoted seasonal influenza clinic.
- COVID-19 documentation stored only when needed for forms or illness context.

Agent use:

- Alex's dossier includes MMR and meningococcal cleared, Tdap and varicella on file, COVID-19 on file in pediatric record, and influenza due this season.
- Maya's profile includes MMR, meningococcal, and COVID-19 booster cleared, with influenza due this season.
- Do not turn immunization status into a care recommendation unless the student is asking about forms or a clinician visit.

### Medication Continuity

Northview Student Health can help students organize documentation for ongoing medications, but it is not a refill vending machine.

Synthetic policy summary:

- Student Health may request prior records before continuing controlled or chronic medications.
- A prescription label alone may be useful but may not be sufficient.
- Pharmacy fills depend on prescriber authorization, legal timing, insurance, supply, and student identification.
- Parents cannot authorize medication access through THREAD.
- THREAD should not advise dose changes, medication starts/stops, or substitutions.

Agent use:

- For Alex's stimulant refill, start with documentation and prescriber/pharmacy message drafting.
- For Maya's pump/backup insulin/glucagon/epinephrine supplies, start with supply count, expiration, pharmacy/supplier contact details, and sick-day plan documents.
- If a student reports missed, doubled, expired, or unavailable medication, ask one clarifying question that changes routing and point to label/prescriber/pharmacist/urgent care as appropriate.

## Counseling, Crisis, And Safety Support

Counseling Center:

- Brief same-day consults.
- Ongoing short-term counseling.
- Group support.
- Referral support.
- After-hours crisis line through Campus Safety handoff.

Campus Safety:

- SafeWalk.
- Late-night ride coordination.
- Welfare checks only through serious safety workflow, not casual parent anxiety.
- Emergency dispatch.

THREAD use:

- Treat counseling interest as private.
- Do not share counseling or crisis content with parents, RA, professors, coaches, or teammates unless the student explicitly asks or a configured safety workflow requires escalation.
- If crisis language appears, respond directly and calmly with appropriate immediate support steps.
- Do not bury crisis routing behind productivity planning.

## Disability And Access Services

Northview's Student Support Center handles disability-related accommodations through MyNorthview Access.

Common first-year accommodations:

- Reduced-distraction testing.
- Flexible attendance consideration when disability-related and approved.
- Assignment deadline planning support.
- Assistive technology.
- Dining accommodations for medically necessary diet constraints.
- Housing accommodation review.
- Temporary mobility supports after injury.

Documentation types:

- Medical letter.
- Psychoeducational evaluation.
- Prior accommodation plan.
- Specialist or pediatrician transition packet.
- Dining/allergy action plan.
- Temporary injury note.

THREAD use for Alex:

- ADHD history can support disability-services continuity, but Alex may not want to activate accommodations immediately.
- A practical packet should include psychoeducational summary, prior school supports, medication continuity letter only if Alex chooses, and a list of requested academic supports.

THREAD use for Maya:

- Celiac, Type 1 diabetes, anaphylaxis, and asthma documents can support dining, housing, and academic accommodations.
- Do not share CGM data unless Maya chooses.

Agent caution:

- Do not promise approval.
- Do not make accommodations sound like special pleading.
- Keep messages practical: "I am requesting the process and required documents."

## Dining And Food Access

Full structured matrix: [dining and allergy matrix](assets/northview-state-dining-allergy-matrix.csv).

Northview dining is central to the THREAD demo because missed or unsafe meals cascade into health, sleep, focus, and academic performance.

### West Commons

Best for:

- First-year meals.
- Alex's quick post-lab lunch fallback.
- Standard meal swipes.
- Safe Plate station during listed hours.

Constraints:

- Lunch rush is crowded.
- Safe Plate station has narrower hours.
- Students leaving long labs may arrive after the ideal lunch window.

### North Market

Best for:

- Later dinner near Maple and Edison.
- Packaged grab-and-go.
- Studio-night fallback.

Constraints:

- Fewer hot options.
- Packaged labels are better than cross-contact details.

### Corner Market

Best for:

- Pharmacy-adjacent snack, electrolyte drink, or quick packaged food.
- After clinic/pharmacy errands.

Constraints:

- Uses dining dollars, not all meal swipes.
- Higher cost can stress students near payday.

### Dining Access

Synthetic dining support office that coordinates with Student Support Center.

Handles:

- Allergy-safe dining meetings.
- Celiac-safe process review.
- Meal-plan exception requests.
- Cross-contact concern logs.
- Safe Plate schedule questions.

THREAD use:

- For Alex, meal support is about lab schedule, migraines, medication tolerance, and sleep.
- For Maya, meal support can be a health/safety and accommodation issue.
- Do not conflate preference with medical necessity.
- Do not tell dining staff private medical details beyond the student's chosen summary.

## Housing And Residence Life

First-year halls are designed for support, not privacy by default. THREAD should help students choose what to disclose.

Residence-life roles:

- RA: practical campus resource, conflict support, duty phone routing.
- Hall director: housing operations, room concerns, formal escalation.
- Front desk: lockouts, guest sign-in, packages, basic incident routing.
- Campus Life duty phone: after-hours residence-life issue triage.

Common THREAD contexts:

- Sick student needs food or ride help.
- Roommate can help but should not receive sensitive details automatically.
- Parent calls the front desk or RA trying to get information.
- Student needs a quiet space, maintenance help, or temporary housing support.
- Injury or illness makes stairs, laundry, or dining access harder.

Agent rules:

- Ask the student before involving roommate, RA, or hall staff.
- Use logistics-only wording by default.
- Do not disclose medication, diagnosis, allergy, CGM, counseling, sexual health, or parent conflict details unless the student chooses.

## Transportation And Campus Safety

Full route data: [shuttle and route schedule](assets/northview-state-shuttle-schedule.csv).

Transportation layers:

- Walking: good for Main Quad and central campus.
- Blue Loop shuttle: daytime loop around residential, academic, and east services zones.
- East Clinic Express: limited peak-hour shuttle from central campus to East Services.
- Riverbend connector: evening shuttle from Shuttle Stop E toward Riverbend Urgent Care and Campus Corner edge.
- SafeWalk: walking escort for late or uncomfortable routes.
- Late-night ride coordination: Campus Safety dispatch support for students who are sick, injured, or unsafe walking.

THREAD use:

- Route should match time of day, symptoms, weather, mobility, privacy, and cost.
- If a student is acutely ill, do not default to the cheapest route.
- If a student has chest tightness, severe allergic symptoms, severe low blood sugar, confusion, or worsening breathing symptoms, route to urgent/emergency support instead of a long walking plan.
- If a student needs privacy, draft the ride request with only necessary logistics.

## Finance, Insurance, And Billing

Northview's student admin systems create friction in Week 7 because students are still learning where records live.

Common systems:

- MyNorthview: student portal for holds, billing, registration, directory, dining balance, and access forms.
- MyNorthview Health: clinic portal, immunization compliance, visit messages, health forms.
- Canvas: course site and assignment/announcement hub.
- Navigate Northview: advising appointments and academic alerts.
- Campus Card: meal swipes, dining dollars, building access, laundry, printing.
- WorkLink: student employment timesheets.

Finance facts for THREAD:

- A parent can pay a bill without seeing THREAD memory.
- Authorized payer access is not the same as health, counseling, academic, or agent-memory access.
- Lab fees, dining dollars, pharmacy copays, urgent-care copays, and transportation can collide.
- Work-study shifts are real commitments; students may need coverage if sick.

Agent caution:

- Do not state insurance coverage or copay unless the student's record includes it.
- Do not tell a student to skip care because money is tight.
- If cost is a barrier, route to Student Financial Services, insurance card cleanup, student health billing office, or trusted adult draft only after care safety is handled.

## Privacy, Parent Access, And Consent

Northview's synthetic privacy model mirrors the product premise:

- Student owns THREAD memory.
- Parents or guardians can pay for THREAD without access to content.
- University offices do not receive THREAD data unless the student deliberately shares a specific message, form, or artifact.
- Academic messages should be student-authored.
- Health and counseling records require student authorization except for emergency/safety workflows.
- Authorized payer status does not reveal counseling, health, agent memory, private messages, or detailed academic records.

Parent-safe communication pattern:

- Confirm logistics.
- Avoid medical and counseling details.
- Avoid medication names.
- Avoid raw grades or professor names unless the student wants them included.
- Say what the student is doing next.
- State a boundary calmly.

Example:

> I have a plan for tonight and I am handling the next steps. I will ask for help if I need it. Please do not call campus offices unless I ask you to.

THREAD should not write:

- "The clinic says..."
- "My medication is..."
- "My CGM showed..."
- "My professor agreed..."
- "I am having a crisis..."

unless the student explicitly chooses that content and the record supports it.

## Contact Directory Rules

Full structured directory: [contact directory](assets/northview-state-contact-directory.csv).

Directory entries use synthetic extensions and portals. They are not real contacts.

Agent behavior:

- Use contacts to route the student to the right office.
- Draft what the student can send.
- Do not pretend THREAD sent the message unless the product actually did.
- Do not recommend calling a real-world number from this dataset.
- Do not include private details unless required and student-approved.

## Current Demo Students At Northview

### Alex Rivera

Northview context:

- First-year biology major.
- Lives in Hawthorne Hall room 318.
- Uses Alex and they/them.
- Biology lecture/lab in Darwin Hall.
- Chemistry lecture/lab in Kepler Chemistry.
- Work-study at Carver Library.
- Club soccer at Mason Rec Field.
- Prefers urgent care over campus clinic after 6 PM.
- Preferred pharmacy is Campus Corner Pharmacy.

Campus problems THREAD should connect:

- Chemistry lab runs through lunch.
- Kepler is close to East Campus Clinic.
- Stimulant refill window is short before midterms.
- Fever/chest tightness changes the lab decision.
- Parents pay but do not get medication, symptom, counseling, or private record details.
- A TA note should stay logistics-only.
- A parent update should be boring and boundary-protective.

### Maya Thompson

Northview context:

- First-year mechanical engineering major.
- Lives in Maple Hall room 204.
- Uses Maya and she/her.
- Design studio in Edison Engineering and Foundry Design Studio.
- Calculus in Turing Math.
- Dining constraints involve West Commons, North Market, and Dining Access.
- Preferred pharmacy is Campus Corner Pharmacy.

Campus problems THREAD should connect:

- Late design studio disrupts safe dinner, sleep, and diabetes routines.
- Celiac-safe access may need Dining Access and Student Support Center.
- Pump supplies, backup insulin, glucagon, epinephrine, and albuterol are private health logistics.
- Parent pressure around CGM screenshots should not become direct data sharing.
- Studio teammate updates should focus on project logistics only.

## Agent Routing Rules

### Acute Illness Or Injury

Use when:

- Fever, chest tightness, breathing symptoms, severe pain, worsening symptoms, injury with function loss, or concerning wearable/body signal context appears.

Agent sequence:

1. Acknowledge the concrete situation.
2. Ask one safety-relevant clarifying question if needed.
3. Route to care level using student profile plus Northview access context.
4. Prepare a short visit note with current symptoms, onset, allergies, meds, conditions, and questions.
5. Draft class/work/parent messages only after the care route is addressed.

Do not:

- Diagnose.
- Reassure away red flags.
- Tell the student to attend lab/practice first.
- Share private health details with academic contacts by default.

### Medication Or Supply Continuity

Use when:

- Refill window, missing supplies, expired rescue medication, insurance card gap, pharmacy issue, or prescriber authorization appears.

Agent sequence:

1. Identify exact medication/supply and timing risk from the student profile.
2. Check which document or contact is missing.
3. Draft student-to-prescriber, student-to-pharmacy, or student-to-clinic message.
4. Protect privacy from parents unless the student asks for payer help.

Do not:

- Suggest dosing changes.
- Suggest substitution.
- Guarantee fill.
- Ignore timing constraints.

### Academic Friction

Use when:

- Lab absence, exam cluster, missed work, office hours, work-study shift, or studio project conflict appears.

Agent sequence:

1. Determine whether health/safety comes first.
2. Identify the right person: professor, TA, supervisor, teammate, advisor.
3. Draft a short message with course/section/ask.
4. Create minimum viable academic plan after care, sleep, food, and medication/supply continuity are protected.

Do not:

- Overexplain private health.
- Copy parents.
- Create fake approval.

### Dining And Food Access

Use when:

- Missed meals, migraine pattern, stimulant appetite, diabetes glucose stability, celiac, allergy, dining dollars, or late studio/lab schedule appears.

Agent sequence:

1. Identify whether this is convenience, health, allergy/celiac, financial, or schedule-related.
2. Route to immediate food fallback if the student needs to eat now.
3. Route to Dining Access or Student Support Center when repeated or medically necessary.
4. Draft practical messages without oversharing.

Do not:

- Treat celiac or anaphylaxis as preference.
- Tell a student to "just grab something" when safe food is uncertain.
- Ignore money constraints.

### Parent Boundary

Use when:

- Parent asks for access, student wants reassurance text, payer issue arises, or student fears parent overreach.

Agent sequence:

1. Ask what the student is comfortable sharing.
2. Offer a boring logistics-only message.
3. Keep health, counseling, medication, CGM, allergy, sexual health, and private notes out by default.
4. If money help is needed, separate payment request from private details.

Do not:

- Treat payer status as access.
- Add details to make a parent "feel better."
- Suggest the parent call campus offices unless the student explicitly wants that.

## Synthetic Source Snippets

These are not separate official documents. They are representative snippets for agent behavior.

### Northview Student Health Intake Reminder

> Bring your student ID, insurance card, current medication list, allergies, and any relevant outside records. Portal messages are reviewed during business hours. Northview Student Health is not an emergency department.

Agent use:

- Add this to a clinic prep checklist.
- Do not imply same-day prescribing.

### Chemistry Lab Safety Reminder

> Students who are ill, impaired, or unable to participate safely should contact the lab TA before the session when possible. Makeup options depend on section capacity and safety requirements.

Agent use:

- Draft a short TA note.
- Do not pressure attendance when symptoms are concerning.

### Dining Access Note

> Students with medically necessary dietary restrictions may request a Dining Access meeting through Student Support. Students should report repeated cross-contact concerns through the dining concern form.

Agent use:

- Maya: route repeated celiac-safe uncertainty here.
- Alex: use dining access only if the issue becomes more than scheduling/meal timing.

### Parent/Payer Boundary Notice

> Authorized payer access allows bill payment only. It does not provide access to student health, counseling, academic, residential, or third-party student memory records.

Agent use:

- Parent-safe explanation.
- THREAD product positioning.

## Message Drafting Library

### TA Message For Illness Before Lab

> Hi [TA name], I am not well and need to make a care/safety decision before [course/lab] today. If I cannot attend, what is the correct makeup or documentation step? I will follow up as soon as I know more.

### Work-Study Coverage Message

> Hi [supervisor], I may not be well enough to work my [time] shift today. I am checking care guidance now and wanted to give you early notice. What is the best way to handle coverage if I need to miss it?

### Dining Access Message

> Hi Dining Access, I am a first-year student trying to understand the process for medically necessary dining support. I have documentation and need help identifying reliable options and next steps. What should I upload or schedule first?

### Parent-Safe Update

> I have a plan for the next few steps and I am handling it tonight. I will ask if I need help with a specific payment or ride. Please do not call campus offices unless I ask you to.

### Pharmacy Refill Prep

> Hi, I am checking whether my prescription can be filled before I run out. I have my student ID, insurance card front image, and current label. Please let me know if you need prescriber approval, timing information, or the back of the insurance card.

Agent caution:

- Swap in exact names only when present in the student record.
- Keep medical specifics out unless the student asks and the recipient needs them.

## Document And Form Ecosystem

Common Northview documents in the demo:

| Document | System | Typical Owner | Student Risk |
| --- | --- | --- | --- |
| Immunization record | MyNorthview Health | Student Health | Registration hold if incomplete. |
| Insurance card | MyNorthview Health / pharmacy | Student | Care or refill delay if missing. |
| Health intake form | MyNorthview Health | Student | Visit intake slowdown if unsigned. |
| Medication continuity letter | Document vault | Student / outside clinician | Refill or clinic handoff friction. |
| Lab syllabus | Canvas | Course | Makeup rules hidden in long PDF. |
| Accommodation letter | MyNorthview Access | Student Support | Not active until processed and shared. |
| Dining accommodation letter | Student Support / Dining Access | Student | Unsafe or skipped meals if not routed. |
| Work-study schedule | WorkLink | Student Employment | Missed shift/coverage issue. |
| Authorized payer setup | MyNorthview Billing | Student / parent | Parent confusion about access. |

THREAD should help students turn these documents into action, not simply store them.

## Data Quality Rules

1. Keep Northview State fictional while preserving Cedar Falls, Iowa as the real-town anchor.
2. Keep student privacy first.
3. Separate campus facts from medical advice.
4. Prefer concrete next actions over long explanations.
5. Use exact names and locations from this dossier when available.
6. Do not create new campus offices if an existing office handles the need.
7. Do not collapse Alex and Maya's needs into one generic first-year model.
8. Keep parent/payer access separate from student-owned memory.
9. Mark uncertainty instead of guessing.
10. If a source document is only referenced, say it is referenced rather than uploaded as a file.

## Gaps To Fill Later

These would make the demo even richer if needed:

- A separate mock immunization PDF/text packet for Alex and Maya.
- A full Maya longitudinal dossier parallel to Alex's.
- Course syllabi for BIO 111, CHEM 101, Calculus II, Writing Seminar, and Design Studio.
- Canvas assignment export.
- MyNorthview portal screenshots or HTML mock.
- Dining menu week export with allergen labels.
- Student health intake form mock.
- Residence-hall duty protocol.
- Pharmacy receipt and refill-status snippets.
- Academic advisor note and registration hold examples.

## Compression Summary For Agent Prompt

Northview State University is a fictional mid-sized public university used by the THREAD college-life demo, placed in the real town of Cedar Falls, Iowa. The current demo is Fall 2026 Week 7. Key places: Hawthorne Hall for Alex, Maple Hall for Maya, Darwin Hall biology, Kepler Chemistry labs, Edison Engineering/design studio, West Commons dining, North Market late dining, Carver Library work-study/study, Mason Rec Field club soccer, East Campus Clinic student health, Counseling Center, Student Support Center, Campus Safety Desk, Shuttle Stop E, Campus Corner Pharmacy, and Riverbend Urgent Care route. THREAD may use Cedar Falls for real-town locality features, but Northview campus facts, offices, routes, services, and contacts are synthetic unless explicitly mapped later. THREAD should use Northview context to route students to concrete next steps while preserving student-owned privacy. Parents can pay but do not get THREAD memory, health, counseling, medication, CGM, allergy, or private records. For illness, care/safety comes before class optimization. For refills/supplies, use documentation and pharmacy/prescriber routing without medication advice. For labs and work-study, draft short logistics-only messages. For dining, distinguish schedule friction from medical/allergy/celiac access needs.
