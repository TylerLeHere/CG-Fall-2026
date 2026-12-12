# CSC 305 Final Exam Study Plan

## Read first (Dec 7, office hours): what the prof said in person

This overrides anything below that disagrees.

- **Format: 6 questions on 6 concepts, 3 hours.** 4 questions have sub-parts, 2 are a single question. (Anything below that says "8 questions" is out of date; the eight Practice Book chapters are practice topics, not the exam layout.)
- **Simple hand calculations only, no calculator.** For example: where does a ray hit and which t is the smallest; multiply small matrices; write a single scale, rotate or translate matrix ("scale to half the size along x") and chain them.
- **Ray–object intersection is very important.** Ray–sphere by hand, smallest t, several objects.
- **Algorithms in words** (A4 README style, drawings OK). `shoot_ray` recursion counts as an algorithm. **A1, A4 and A5** are important.
- **Shading: no formulas to memorise and no formula sheet.** Expect what-if questions: camera and point fixed, the light moves: brighter or darker? Know the shadow-ray procedure and how to ray trace a mirror, with **no vector derivations**.
- **Depth of field (A3 bonus) is NOT on the final.** Refraction is the other bonus; skip it too.
- The recap deck is a superset; alpha compositing and barycentric interpolation may or may not appear.
- **Mock Q3 (ortho vs perspective rays) is harder than the real exam.** Use it to understand rays, not to gauge difficulty.

**What changed in the folder (Dec 7, after office hours):** Concept Review Concept 7 is now **lighting what-if questions** (depth of field removed); Practice Book has a new 5.5 (what-ifs), C.7 and PC.3 replaced, and warning boxes on Q3 and Q5; START HERE section 0 lists these points; Exam Focus has an office-hours box, a new **3.4 ray–object intersection by hand** and **3.5 shading what-ifs**, and practice 3.7 is now a two-sphere intersection; decks: every slide 2 says 6 questions, deck 05 has red banners (formula not to memorise, practice only, no derivation, harder than the exam) and deck 07 slide 32 is marked not on the final. Old versions: `Archive/Older study guides (replaced)/* (Dec 7, before office hours)` and `Archive/Decks before Dec 7 office hours/`.

## Read first (Dec 7): the prof's own exam guidance changes the priorities

The instructor posted official guidance:

1. **The 15 - Final recap deck is a superset.** It covers most exam concepts, but not every concept on it will be asked. Use it as a checklist, not a list of questions.
2. **Assignments, especially A1 and A5.** No code (no C++, no pseudocode), but be ready to **describe an algorithm in words**, in the style of the A4 README's "Top-Down Construction" (numbered steps, the decision rule, the stopping case). Drawings are allowed.
3. **Transformations.** **In:** 08 scale, rotate, translate and **chaining** them by matrix multiplication; 09 the spaces and transformations from a 3D world point to the image plane, plus the other raster ideas in 09. **Out:** the exact formulas of the model, camera, projection and viewport matrices (M_cam, M_orth, P, M_vp). Know **what each does**, not its entries.

**What changed in the folder (Dec 7):**

- **New: `Exam Focus from the Prof's Guidance.pdf`** (44 pages, LaTeX). Start page explains how to write an "algorithm in words" answer. Ch. 1 **A1 point in polygon** and Ch. 2 **A5 rasterizing a 3D model** (the two the prof named), Ch. 3 A2, A3 and A4 algorithms in words, Ch. 4 transformations in scope (chaining worked step by step, the five spaces and what each transformation does). Each chapter: yellow formula box, one idea at a time with quick checks, model answers. Then 31 practice questions with work boxes and full solutions.
- **Practice Book Q6** is now "Viewing Pipeline and Transformation Chains": the M_cam formula, the viewport formula and the "push a point through P" question are gone; (d) is now a scale-rotate-translate chain, and P6.5 and P6.6 are an order-matters chain and "which transformation changes when". A guidance box sits under "The exam at a glance". Formula sheet and checklist updated.
- **Concept Review**: guidance box at the start, Q6 solutions rewritten to match.
- **START HERE**: new section 0 with the guidance; G2, G3 and G6 rescoped; new G8 for A5.
- **Decks 09 and 12**: slide 2 rewritten, and every slide with a matrix formula that is no longer required has a red **"Formula NOT required"** banner. **Deck 06, 08 and 14**: slide 2 now flags chaining as must-know.
- The versions before these changes are in `Archive/Older study guides (replaced)/` and `Archive/Decks before Dec 7 prof guidance/`.

## Plan for the days left (replaces the rows below from Dec 7 on)

| Day | Do this | Time |
|---|---|---|
| **Mon Dec 7, evening** | Exam Focus: Start here, then **Ch. 1 A1** and Practice 1. Say the A1 model answer out loud, then write it from memory with a sketch. Then Exam Focus **3.4 ray–object intersection** (very important). | ~2 h |
| **Tue Dec 8** | Exam Focus **Ch. 2 A5** and Practice 2, then **Ch. 4 Transformations** and Practice 4. Practice Book Q6 (new version). Office hours 2 to 3 pm: ask about anything unclear in A1 or A5. | ~3.5 h |
| **Wed Dec 9** | Exam Focus **Ch. 3** (A2, A3, A4 in words) and Practice 3. Concept Review **Concept 7 lighting what-ifs**. Then a **mock exam, 3 h, 6 questions**: Q1 ray–tube, Q6 (transformation chain), C (concepts), one ray–sphere by hand, one "describe an algorithm" from Exam Focus (A1, A4 or A5), and one `shoot_ray` / shadow / mirror procedure in words. Office hours 2 to 3 pm. | ~4 h |
| **Day before** | Redo misses. Re-write the A1 and A5 model answers from memory. Last-day checklist (no formula sheet in the exam: shading is ideas only). | ~1.5 h |

If you have already done the older rows, skip straight to this table.


## Start here (today, Dec 1)

1. Skim **`START HERE - Final Study Guide.pdf`** (sections 1 to 4, 15 minutes). It explains every recap topic and says which deck and slides to study for it. Then open **`Final Exam Practice Book.pdf`**. Read "How to use this book" and "The exam at a glance" (10 minutes). If the math feels rusty, also read Chapter 0, the math toolkit.
2. Then do **Q1 (Ray–Tube Intersection)**: review the deck slides in its "Before you start" box, do the exam question on paper, and check yourself against the worked solution.
3. That's it for today. Everything else is in the day-by-day table.

Every question in the book starts with a **"Before you start"** box that names the exact deck slides to review first. Slide numbers match the decks as updated on Dec 1.

## What a past student says (added Dec 2)

A student who took this course's final with the same slides and assignments remembers it as **conceptual, no code, shorter than expected**: name the rasterization pipeline stages, explain how ray tracing works, draw perspective vs parallel rays, compare ray tracing and rasterization (and when to use each), shadow rays, depth of field (**not on this final**, prof Dec 7), and when ambient, diffuse or specular is at its maximum. All of these are now in the Practice Book's **chapter C (Concept round)**, Depth of field was on slide 32 of the 07 deck, but the prof said on Dec 7 it is **not on the final**. So: keep doing the math, but practise **saying and drawing** each idea in full sentences too.

## New (Dec 6): Concept Review and Detailed Solutions

**`Concept Review and Detailed Solutions.pdf`** is now the best place to start for the conceptual final. Part I takes the eight likely exam concepts one at a time (how ray tracing works, perspective vs parallel rays, the raster pipeline, ray tracing vs rasterization, ambient/diffuse/specular and when each is maximal, shadow rays, lighting what-if questions (replaced depth of field on Dec 7), mirror reflection). Each has a main idea, a yellow "Formulas you need to know" box, a diagram and practice with work boxes. Part II answers that practice. Part III re-solves every Practice Book question (Q1 to Q8, C, backups) step by step, each chapter opening with a formula box.

## New (Dec 7): Assignment Topics for the Final

**`Assignment Topics - Ray-Sphere, AABB Trees, shoot_ray and Shading.pdf`** (31 pages, LaTeX) covers the three assignment topics that cost the most points: ray-sphere intersection (A2, A3), the AABB tree (A4: build, slab test, traversal), and `shoot_ray()` recursion with Blinn-Phong shading and shadow rays (A2, A3). Each chapter opens with a yellow "Formulas you need to know" box, then one idea at a time with a quick check. Practice (18 questions with work boxes) and step-by-step solutions follow. Printed pages: Learn 3-11, Practice 13-20, Solutions 22-29.

## The daily routine (same every day)

1. **Decks first (15 to 20 min).** Open the slides listed in that day's row. On a dark **Practice** slide, answer on paper before you look at the **Model answer** slide.
2. **Read the book chapter in Part I (Learn).** Read the Intuition and Key result boxes slowly, and say each idea out loud.
3. **Do the exam question closed-book in Part II (Practice)** of the book, in the grid box under it or on paper (about 15 min, roughly the time the real exam allows per question).
4. **Check against the worked solution in Part III (Solutions).** Mark what you missed in a different colour, then do the extra practice.
5. **Write every miss on one "Missed" sheet.** Redo yesterday's misses first thing the next morning (15 min).

## Day by day

The recap lists office hours up to Dec 9, so the exam is probably right after. If yours is later, spread these rows out. If it's earlier, do two rows a day.

| Day | Book chapter | Decks to review first (slide numbers) | Time |
|---|---|---|---|
| **Tue Dec 1 (today)** | How to use, Exam at a glance, Ch. 0, **Q1** Ray–tube | `05` slides 3, 5, 12–15, then **16–17 (mock Q1)** · `02` slides 8–9 | ~2 h |
| **Wed Dec 2** | **Q2** Implicit vs explicit, **Q3** Ortho vs perspective rays | `06, 08 and 14` slides 3–7 **(mock Q2)** · `05` slides 6–8, then **9–10 (mock Q3)** · `09` slide 11 | ~2.5 h |
| **Thu Dec 3** | **Q4** Barycentrics and rasterization | `10` slides 9–21 · `Assignment 4` slides 10–14 · `02` slides 15–16 | ~2 h |
| **Fri Dec 4** | **Q5** Shading, shadows and mirror reflection | `05` slides 19–32 | ~2 h |
| **Sat Dec 5** | **Q6** Viewing pipeline and transformation chains (rescoped Dec 7) | `06, 08 and 14` slides 11–17 · `09` slides 3–4, 24–29 · `12` slides 5–9, 25, 29–30 | ~2 h |
| **Sun Dec 6** | **Q7** Images, compositing, z-buffer | `01 and 04` slides 5, 8–9, 16–22 · `10` slides 22–31 · `11` slides 5–17 | ~2 h |
| **Sun Dec 6, evening** | **C · Concept round** (pipeline stages, how ray tracing works, drawing the cameras, ray tracing vs rasterization, lighting maxima, shadow rays) | `11` slides 4–13 · `10` slides 30–31 · `05` slides 3 and 19–32 · `07` slides 29–32 | ~1.5 h |
| **Mon Dec 7** | **Q8** Textures, Perlin noise, parametrization, then **Backup B1–B2** | `13` slides 3–23 · `06, 08 and 14` slides 8–10 and 18–22 · `Assignment 4` slides 16–30 · `02` slides 33–36. **Office hours** ECS 619, 10 to 11:30 am or 2 to 3 pm: bring your Missed sheet | ~3 h |
| **Tue Dec 8** | **Mock exam.** Closed-book, timed, 2.5 h: redo the exam question of each chapter and chapter C on fresh paper, then grade it. Office hours 2 to 3 pm | Only what the mock showed you're weak on | ~3.5 h |
| **Wed Dec 9** | Redo the questions you lost marks on, plus any extra practice you skipped. Office hours 2 to 3 pm | Each deck's **Summary** slide (the last slide) | ~2 h |
| **Day before** | Formula sheet and Last-day checklist (end of the book), then your Missed sheet. No new material | | ~1 h |

## Progress tracker

- [ ] How to use + Exam at a glance + Chapter 0
- [ ] Q1 Ray–tube intersection (mock)
- [ ] Q2 Implicit vs explicit surfaces (mock)
- [ ] Q3 Orthographic vs perspective rays (mock)
- [ ] Q4 Barycentrics and rasterization
- [ ] Q5 Shading, shadows and reflection
- [ ] Exam Focus Ch. 1 A1 point in polygon + Practice 1
- [ ] Exam Focus Ch. 2 A5 rasterization + Practice 2
- [ ] Exam Focus Ch. 3 A2 to A4 in words + Practice 3
- [ ] Exam Focus Ch. 4 Transformations + Practice 4
- [ ] Q6 Viewing pipeline and transformation chains (new version)
- [ ] Q7 Images, compositing and z-buffer
- [ ] Q8 Textures, noise and parametrization
- [ ] C Concept round (past student's topics)
- [ ] Backup B1–B2
- [ ] Mock exam done and graded
- [ ] Missed sheet redone

## What's on the final (recap slide 2)

- **In:** lectures 01 to 14 and **all assignments, including A1**.
- **Out (crossed out):** **05 Ray Tracing II** (path tracing only; shadows and mirror reflection are in 05 Ray Tracing and stay in), **07 Meshes**, the Extra Image Generation deck, and any slide labelled "Extra".
- **Format (prof, Dec 7 office hours):** 6 questions on 6 concepts, 3 hours; 4 with sub-parts, 2 single. No code, no calculator, simple hand calculations. (The older recap note said 8 questions; the prof's in-person answer replaces it.)
- Q1 to Q3 are the instructor's mock questions. **Q4 to Q8 are predictions** from the rest of the recap.
- **Dec 7 guidance:** the recap is a superset; assignments matter most (A1 and A5); describe algorithms in words; transformation matrix formulas are out, chaining is in.

## What's in this folder

| Where | What | Priority |
|---|---|---|
| `START HERE - Final Study Guide.pdf` | **The map.** Every topic of the Final recap lecture, in order: what it is, a full explanation, which exam question it feeds, and which deck slides to study | Read first |
| `Exam Focus from the Prof's Guidance.pdf` | **New Dec 7, open first.** Every assignment algorithm described in words (A1 and A5 first) and the in-scope transformations with chaining practice: formulas, model answers, 31 practice questions, solutions | Highest |
| `Final Exam Practice Book.pdf` | **Main study file**, typeset in LaTeX. Part I teaches each question, Part II has all the questions and extra problems with space to work, Part III has the full worked solutions, then the formula sheet | Main |
| `Assignment Topics - Ray-Sphere, AABB Trees, shoot_ray and Shading.pdf` | Ray-sphere (A2, A3), AABB tree (A4), `shoot_ray()` recursion and shading (A2, A3): formulas, concepts, 18 practice questions, solutions | High |
| `Study plan.md` | This file: the day-by-day calendar | Daily |
| `Decks/05 - Ray Tracing Study Guide.pptx` | Q1, Q3, Q5 (has mock Q1 and Q3) | High |
| `Decks/06, 08 and 14 - Procedural, Transformations and Parametrization Study Guide.pptx` | Q2 (has mock Q2), Q6, Q8 | High |
| `Decks/09 - Viewing Transformations Study Guide.pptx` | Q3, Q6 (spaces and what each transformation does; red-banner formula slides not required) | High |
| `Decks/10 - Rasterization Theory Study Guide.pptx` | Q4, Q7 | High |
| `Decks/12 - Perspective Projection Study Guide.pptx` | Q6 (ideas only; red-banner formula slides not required) | Medium |
| `Decks/13 - Texture Mapping Study Guide.pptx` | Q8 | High |
| `Decks/Assignment 4 - Mesh Ray Tracing and AABB Trees Study Guide.pptx` | Q4, backup B1 | Medium |
| `Decks/07 - Spatial Data Structures Study Guide.pptx` | Backup B1 (in range: only 07 Meshes is out) | Medium |
| `Decks/01 and 04 - Introduction and Images Study Guide.pptx` | Q7 | Medium |
| `Decks/11 - Rasterization Implementation Study Guide.pptx` | Q7 | Medium |
| `Decks/02 - Basic Linear Algebra Study Guide.pptx` | Chapter 0 toolkit, Q4, backup B2 | Medium |
| `Decks/03 - C++ Study Guide.pptx` | No question (no code on the final). Skim only | Low |
| `Archive/` | Backups only. You can ignore it (see below) | Skip |

Every deck's slide 2 is a **Where to focus for the final** slide.

### What's in Archive (you don't need it)

- `Extra practice (optional)/`: your longer 06, 08 and 14 decks, the Ray Tracing Review deck, the ray tracing worked notes and the Study Sets for 12, 13 and 14. Use them only if you finish everything above and want more practice.
- `Older study guides (replaced)/`: the Nov 26 plan, the older final practice drills, the older combined final deck, the oldest ray tracing deck and the Nov 24 exam format note. All replaced by the START HERE guide, this plan and the Practice Book.
- `Sources/`: plain-text sources of the Practice Book and the START HERE guide, and `Sources/LaTeX/` with the LaTeX files the two PDFs are built from.
- The Dec 1 web versions of the two PDFs are in `Older study guides (replaced)/`.
- `Original decks (before Dec 1 review)/`, `Dec 1 decks before focus slides/` and the out-of-range `07 Meshes` deck: backups of earlier versions.

## What changed in the decks (Dec 1 review)

Every deck's slide 2 is now **Where to focus for the final**: which exam questions the deck feeds, the must-know slides, what to skim, and the key facts to remember. Slide numbers elsewhere did not change. The original decks are in `Archive/Original decks (before Dec 1 review)/`.

| Deck | Change |
|---|---|
| 05 Ray Tracing | **Added** the mock Q3 practice + model answer (slides 9–10) and the mock Q1 practice + model answer (slides 16–17). **Removed** the path-tracing appendix (Ray Tracing II, out of range). Mirror reflection stays: it is in 05 Ray Tracing. |
| **06, 08 and 14 (new)** | 23 exam-focused slides for lectures 06, 08 and 14 (the longer full-lecture decks for these are listed under "Your earlier study files" below): implicit vs explicit + CSG + sphere tracing, **mock Q2** with model answer, Perlin noise by hand, 2D transforms (homogeneous coordinates, pivots, inverse-transpose normals) with two practices, good parametrization + harmonic mapping with a practice. |
| Assignment 4 | **Removed** code-only slides (where each TODO sits, the `std::sort` call, vector reallocation, build order, debugging). **Replaced** the "how to use this guide" slide with "What the final asks from this assignment". 36 → 31 slides. |
| 07 Spatial Data Structures | **Dec 7: slide 32 marked NOT on the final** (prof). **Dec 2: restored** slide 32 (Assignment 3 bonus effects: depth of field and refraction), because a past student remembers a depth of field question. Now 33 slides. |
| 07 Meshes | **Moved to Archive**: the whole lecture is out of range. |
| 02 Linear Algebra | **Removed** the Eigen code cheat sheet (no code on the final). |
| 03 C++ | **Removed** the "Extra · Winding numbers" slide ("Extra" slides are out of range). Marked low priority. |
| 11 Rasterization Implementation | **Removed** the live-coding demo slide (code only). |
| 01 and 04, 09, 10, 12, 13 | Content unchanged (all in range). Slide 2 updated. |

## Topics that connect across lectures

These make good "explain a difference" answers:

- Ray tracing (05) vs rasterization (10, 11): image order vs object order.
- Barycentric coordinates in ray–triangle (05, A4), rasterization (10) and texture interpolation (13).
- Implicit surfaces (ray traced directly) vs explicit triangles (rasterized): mock Q2.
- Normal of an implicit surface (gradient, Q1) vs a parametric one (cross product, Q2).
- Normals transform with the inverse transpose (08) and drive shading (05).
- Orthographic (09) vs perspective (12): one extra matrix and one divide.
- Procedural textures (06) vs stored textures with mipmaps (13).
