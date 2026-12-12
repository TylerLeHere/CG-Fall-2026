# CSC 305 Final Exam Study Plan

## Start here (today, Dec 1)

1. Skim **`START HERE - Final Study Guide.pdf`** (sections 1 to 4, 15 minutes). It explains every recap topic and says which deck and slides to study for it. Then open **`Final Exam Practice Book.pdf`**. Read "How to use this book" and "The exam at a glance" (10 minutes). If the math feels rusty, also read Chapter 0, the math toolkit.
2. Then do **Q1 (Ray–Tube Intersection)**: review the deck slides in its "Before you start" box, do the exam question on paper, and check yourself against the worked solution.
3. That's it for today. Everything else is in the day-by-day table.

Every question in the book starts with a **"Before you start"** box that names the exact deck slides to review first. Slide numbers match the decks as updated on Dec 1.

## What a past student says (added Dec 2)

A student who took this course's final with the same slides and assignments remembers it as **conceptual, no code, shorter than expected**: name the rasterization pipeline stages, explain how ray tracing works, draw perspective vs parallel rays, compare ray tracing and rasterization (and when to use each), shadow rays, depth of field, and when ambient, diffuse or specular is at its maximum. All of these are now in the Practice Book's **chapter C (Concept round)**, and depth of field is back on slide 32 of the 07 deck. So: keep doing the math, but practise **saying and drawing** each idea in full sentences too.

## New (Dec 6): Concept Review and Detailed Solutions

**`Concept Review and Detailed Solutions.pdf`** is now the best place to start for the conceptual final. Part I takes the eight likely exam concepts one at a time (how ray tracing works, perspective vs parallel rays, the raster pipeline, ray tracing vs rasterization, ambient/diffuse/specular and when each is maximal, shadow rays, depth of field, mirror reflection). Each has a main idea, a yellow "Formulas you need to know" box, a diagram and practice with work boxes. Part II answers that practice. Part III re-solves every Practice Book question (Q1 to Q8, C, backups) step by step, each chapter opening with a formula box.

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
| **Sat Dec 5** | **Q6** Viewing pipeline and perspective (the most math) | `09` slides 4–27 · `12` slides 4–25 · `06, 08 and 14` slides 11–17 | ~3 h |
| **Sun Dec 6** | **Q7** Images, compositing, z-buffer | `01 and 04` slides 5, 8–9, 16–22 · `10` slides 22–31 · `11` slides 5–17 | ~2 h |
| **Sun Dec 6, evening** | **C · Concept round** (pipeline stages, how ray tracing works, drawing the cameras, ray tracing vs rasterization, lighting maxima, shadow rays, depth of field) | `11` slides 4–13 · `10` slides 30–31 · `05` slides 3 and 19–32 · `07` slides 29–32 | ~1.5 h |
| **Mon Dec 7** | **Q8** Textures, Perlin noise, parametrization, then **Backup B1–B2** | `13` slides 3–23 · `06, 08 and 14` slides 8–10 and 18–22 · `Assignment 4` slides 16–30 · `02` slides 33–36. **Office hours** ECS 619, 10 to 11:30 am or 2 to 3 pm: bring your Missed sheet | ~3 h |
| **Tue Dec 8** | **Mock exam.** Closed-book, timed, 2.5 h: redo the exam question of Q1 to Q8 and chapter C on fresh paper, then grade it. Office hours 2 to 3 pm | Only what the mock showed you're weak on | ~3.5 h |
| **Wed Dec 9** | Redo the questions you lost marks on, plus any extra practice you skipped. Office hours 2 to 3 pm | Each deck's **Summary** slide (the last slide) | ~2 h |
| **Day before** | Formula sheet and Last-day checklist (end of the book), then your Missed sheet. No new material | | ~1 h |

## Progress tracker

- [ ] How to use + Exam at a glance + Chapter 0
- [ ] Q1 Ray–tube intersection (mock)
- [ ] Q2 Implicit vs explicit surfaces (mock)
- [ ] Q3 Orthographic vs perspective rays (mock)
- [ ] Q4 Barycentrics and rasterization
- [ ] Q5 Shading, shadows and reflection
- [ ] Q6 Viewing pipeline and perspective
- [ ] Q7 Images, compositing and z-buffer
- [ ] Q8 Textures, noise and parametrization
- [ ] C Concept round (past student's topics)
- [ ] Backup B1–B2
- [ ] Mock exam done and graded
- [ ] Missed sheet redone

## What's on the final (recap slide 2)

- **In:** lectures 01 to 14 and **all assignments, including A1**.
- **Out (crossed out):** **05 Ray Tracing II** (path tracing only; shadows and mirror reflection are in 05 Ray Tracing and stay in), **07 Meshes**, the Extra Image Generation deck, and any slide labelled "Extra".
- **Format:** 8 questions, 10 marks each, no code. Parts are like (a) derive or compute, (b) explain a case, (c) explain a difference.
- Q1 to Q3 are the instructor's mock questions. **Q4 to Q8 are predictions** from the rest of the recap.

## What's in this folder

| Where | What | Priority |
|---|---|---|
| `START HERE - Final Study Guide.pdf` | **The map.** Every topic of the Final recap lecture, in order: what it is, a full explanation, which exam question it feeds, and which deck slides to study | Read first |
| `Final Exam Practice Book.pdf` | **Main study file**, typeset in LaTeX. Part I teaches each question, Part II has all the questions and extra problems with space to work, Part III has the full worked solutions, then the formula sheet | Main |
| `Assignment Topics - Ray-Sphere, AABB Trees, shoot_ray and Shading.pdf` | Ray-sphere (A2, A3), AABB tree (A4), `shoot_ray()` recursion and shading (A2, A3): formulas, concepts, 18 practice questions, solutions | High |
| `Study plan.md` | This file: the day-by-day calendar | Daily |
| `Decks/05 - Ray Tracing Study Guide.pptx` | Q1, Q3, Q5 (has mock Q1 and Q3) | High |
| `Decks/06, 08 and 14 - Procedural, Transformations and Parametrization Study Guide.pptx` | Q2 (has mock Q2), Q6, Q8 | High |
| `Decks/09 - Viewing Transformations Study Guide.pptx` | Q3, Q6 | High |
| `Decks/10 - Rasterization Theory Study Guide.pptx` | Q4, Q7 | High |
| `Decks/12 - Perspective Projection Study Guide.pptx` | Q6 | High |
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
| 07 Spatial Data Structures | **Dec 2: restored** slide 32 (Assignment 3 bonus effects: depth of field and refraction), because a past student remembers a depth of field question. Now 33 slides. |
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
