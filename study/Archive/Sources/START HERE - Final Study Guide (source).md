---
title: "CSC 305 Final: Start Here"
subtitle: "One guide, in the order of the Final recap lecture (15 - Final.pdf)"
---

::: {.lead}
This is the **only guide you need to open first**. It walks through the Final recap lecture topic by topic. For every topic it tells you what the idea is, explains it from scratch, says which exam question it feeds, and points to the exact deck and slides to study.
:::

# 1. How to use this folder

Your `study` folder now has only three things at the top, plus the decks:

| What | What it is for | When to open it |
|---|---|---|
| **START HERE - Final Study Guide.pdf** (this file) | The map. Every recap topic explained, with where to study it. | First, and whenever you're unsure what to study next. |
| **Final Exam Practice Book.pdf** | The workbook. All 8 likely exam questions (Q1 to Q8) with worked solutions and extra practice. | Every day, after reading the matching topic here. |
| **Study plan.md** | The calendar. What to do each day from Dec 1 to the exam. | Each morning, to see today's row. |
| **Decks/** | 12 slide decks, one per lecture (some lectures share one). Each deck's slide 2 is a "Where to focus" slide. | When this guide sends you to specific slides. |
| **Archive/** | Older and duplicate guides, kept only as a backup. | You can ignore it. |

**The routine for any topic:** read the topic in this guide, open the slides it lists, then do the matching question in the Practice Book closed-book, then check the worked solution.

# 2. The exam at a glance

- **8 questions, 10 marks each.** Parts usually look like (a) derive or compute, (b) explain a case, (c) explain a difference.
- **No code.** It tests concepts, math and reasoning. Nontrivial formulas are supplied, but you must know what each symbol means and how to use it.
- **In person, 50% of your grade, and you must pass it to pass the course.** AI level A: no AI.
- **Q1 to Q3 are the instructor's mock questions** (recap slides 59 to 72). **Q4 to Q8 are predictions** from the rest of the recap.
- **Office hours** (ECS 619): Dec 7 10 to 11:30 am and 2 to 3 pm, Dec 8 2 to 3 pm, plus the times listed on recap slide 3.

**In range:** lectures 01 to 14 and all assignments, including A1.
**Out of range:** 05 Ray Tracing II (path tracing), 07 Meshes, Extra: Image Generation, and any slide labelled "Extra". Note that **07 Spatial Data Structures is in range**; only 07 Meshes is out.

# 3. Which deck is in charge of what

Every deck lives in `Decks/`. Open slide 2 of any deck for its own "Where to focus" summary.

| Deck | In charge of | Exam questions | Priority |
|---|---|---|---|
| **05 Ray Tracing** | Rays, cameras, ray–sphere and ray–tube, shading, shadows, mirrors. Has mock Q1 and Q3. | Q1, Q3, Q5 | Highest |
| **06, 08 and 14** (combined) | Implicit vs explicit surfaces, CSG, Perlin noise, 2D transforms, normals, parametrization. Has mock Q2. | Q2, Q6, Q8 | Highest |
| **09 Viewing Transformations** | Camera frame, camera matrix, orthographic matrix, viewport, the full pipeline. | Q3, Q6 | High |
| **12 Perspective Projection** | The perspective matrix P, divide by w, field of view parameters. | Q6 | High |
| **10 Rasterization Theory** | Barycentric coordinates, triangle rasterization, z-buffer, ray tracing vs rasterization. | Q4, Q7 | High |
| **13 Texture Mapping** | UV mapping, bump vs displacement, bilinear filtering, mipmaps. | Q8 | High |
| **Assignment 4** | Ray–triangle, AABB trees, slab test, field of view. | Q4, backup B1 | Medium |
| **07 Spatial Data Structures** | Spatial index vs BVH, k-d trees, grids, slab test. | Backup B1 | Medium |
| **01 and 04 Introduction and Images** | Pixels, RGB vs CMYK, gamma, alpha compositing. | Q7 | Medium |
| **11 Rasterization Implementation** | The GPU-style pipeline, shaders, blending order. | Q7 | Medium |
| **02 Basic Linear Algebra** | Dot, cross, frames, determinants, point in polygon. | Toolkit for all, backup B2 | Medium |
| **03 C++** | Language background only. No exam question. | none | Low (skim) |

# 4. The recap at a glance

The recap lecture is built around one diagram, the **rendering procedure**: *Input* (camera, geometry, materials, lights) goes into a *Renderer* (ray tracer or rasterizer) and comes out as an *Output* image. The lecture walks through each box in turn, then shows the mock questions. This guide follows the same order.

| Part | Recap slides | Topics | Exam |
|---|---|---|---|
| A. The big picture | 4–7 | Areas of graphics, ray tracing vs rasterization, the rendering procedure | Q7 |
| B. Output: images | 8–11 | Pixels, RGB vs CMYK, alpha compositing | Q7 |
| C. Input: the camera | 12–16 | Camera frame, field of view, orthographic vs perspective rays | Q3, Q6 |
| D. Input: geometry | 17–26 | Rays, triangles, barycentric coordinates, implicit surfaces | Q1, Q2, Q4 |
| E. Input: materials and textures | 27–37 | Shading vectors, diffuse vs specular, Perlin noise, bump vs displacement, UVs, parametrization | Q5, Q8 |
| F. Renderer 1: ray tracing | 38–46 | Shading equation, shadows, the ray tracing algorithm, acceleration structures | Q5, B1 |
| G. Renderer 2: rasterization | 47–57 | Pipeline, viewing transformation, perspective, triangle rasterization, z-buffer | Q4, Q6, Q7 |
| H. Mock questions | 59–72 | Q1 ray–tube, Q2 implicit vs explicit, Q3 orthographic vs perspective rays | Q1–Q3 |

---

# Part A. The big picture (recap 4–7)

## A1. The three areas of graphics

**What it is.** Graphics splits into **rendering** (turning a scene into an image), **geometry** (representing and processing shapes) and **animation** (making things move). This course is mostly rendering, with some geometry.

**Explanation.** Think of a film studio. Geometry builds the props, animation moves them, and rendering is the camera crew that produces each frame. Almost every exam question is about rendering or about the geometry a renderer needs.

**Study:** `01 and 04` slides 3–4 and 6. Low priority; read once.

## A2. Ray tracing vs rasterization

**What it is.** The two ways to render an image.

- **Ray tracing (per pixel, "image order"):** `for each pixel: for each object` find what the pixel sees.
- **Rasterization (per object, "object order"):** `for each object (triangle): for each pixel it covers` draw it.

**Explanation.** A ray tracer starts at the eye and asks, for each pixel, "what is the first thing I hit in this direction?" Because it follows light paths, it extends naturally to shadows, mirrors and other physical effects, but it is expensive. A rasterizer starts from the triangles: it projects each one onto the screen and fills the pixels it covers. That maps perfectly to graphics hardware, so it is fast and used for games and interactive apps. It can't model complex light effects directly; it approximates them.

| | Ray tracing | Rasterization |
|---|---|---|
| Loop order | each pixel, then each object | each object, then each pixel |
| Speed | expensive | fast, built into GPUs |
| Hardware | easy to parallelize, hard to map to hardware | easy to map to hardware |
| Effects | shadows, reflections, refraction directly | approximated |
| Used for | high-quality images (film) | interactive apps (games) |
| Visibility | keep the nearest hit t | z-buffer keeps the nearest depth |

**On the exam:** a classic "explain the difference" part, likely in **Q7**, and useful for Q2(c).

**Study:** `01 and 04` slide 5 · `10` slides 30–31 (practice) · Practice Book Q7.

## A3. The rendering procedure

**What it is.** The diagram the whole recap is organised around.

- **Input:** camera (eye position, view direction, up vector, field of view, image resolution), geometry (triangles, implicit surfaces), materials (colours, shininess, textures) and lights.
- **Renderer:** a ray tracer or a rasterizer.
- **Output:** an image, a grid of pixel colours (the framebuffer).

**Explanation.** When an exam question says "describe the algorithm", place it on this diagram first: what goes in, what the renderer does step by step, what comes out. That alone earns structure marks.

**Study:** `01 and 04` slide 6.

---

# Part B. Output: images (recap 8–11)

## B1. Raster images and pixel coordinates

**What it is.** A raster image is a grid of pixels; each pixel stores a colour (and often alpha and depth).

**Explanation.** Pixel `(i, j)` is a little square. Its **centre** is at `(i + 0.5, j + 0.5)`, so the first pixel's centre is `(0.5, 0.5)`. That `+0.5` appears every time you shoot a ray "through a pixel". Watch out: **y is flipped in some APIs** (row 0 at the top instead of the bottom). Memory size is `width × height × channels × bytes per channel`.

**On the exam:** the `+0.5` is needed in Q3 (ray generation). Memory size and flipped y are good short parts in Q7.

**Study:** `01 and 04` slides 8–11.

## B2. RGB vs CMYK

**What it is.** Two colour models. **RGB is additive** (screens emit light). **CMYK is subtractive** (inks absorb light on paper).

**Explanation.** On a screen you start from black and add red, green and blue light; all three at full give white. On paper you start from white and each ink removes (absorbs) some light: cyan absorbs red, magenta absorbs green, yellow absorbs blue. All three together should give black but in practice give a muddy dark brown, so printers add a real black ink, **K**.

**On the exam:** an "explain the difference" part in **Q7**.

**Study:** `01 and 04` slides 16–18.

## B3. Alpha compositing

**What it is.** A way to represent transparency. Each pixel has an alpha `α` between 0 (fully transparent) and 1 (fully opaque).

**Key formula (the "over" operator):** `c = α · c_new + (1 − α) · c_old`

**Explanation.** You paint the new layer on top of what is already there. With `α = 0.5`, the result is half new colour and half old colour. **Order matters:** compositing red over blue is not the same as blue over red, because the alpha belongs to the layer on top. That is why transparent objects must be drawn **back to front**, even with a z-buffer.

**Worked example.** Red `(1,0,0)` with `α = 0.5` over opaque blue `(0,0,1)`: `0.5·(1,0,0) + 0.5·(0,0,1) = (0.5, 0, 0.5)`.

**Related (lecture 04, in range):** **gamma correction.** Displays are nonlinear: a stored value `x` is shown roughly as `x^γ`. To show a target brightness, store `x^(1/γ)`. Blend in linear light, then gamma-encode.

**On the exam:** a compute part in **Q7**, and "why does order matter".

**Study:** `01 and 04` slides 13–15 (gamma), 20–22 (alpha) · `11` slides 15–17 (blending order).

---

# Part C. Input: the camera (recap 12–16)

## C1. The camera frame (camera transformation)

**What it is.** From the eye position `e`, the gaze direction `g` and the view-up vector `t`, build three perpendicular unit vectors `u, v, w` that describe the camera.

**Key formulas:**

- `w = −g / ‖g‖` (points **backwards**, away from what you're looking at)
- `u = (t × w) / ‖t × w‖` (points to the camera's right)
- `v = w × u` (the true up)

**Explanation.** You need a coordinate system attached to the camera, like your own body: right, up, and backwards. `w` is minus the gaze because by convention the camera looks along `−w`. The up hint `t` doesn't have to be exactly perpendicular to `g`; the cross products clean it up. It must **not be parallel** to `g`, or `t × w = 0` and there is no "right" direction.

**On the exam:** step one of **Q3** and of the viewing pipeline in **Q6**.

**Study:** `09` slides 11–14 · Practice Book Q3 and Q6.

## C2. Field of view

**What it is.** The vertical field of view `θ` decides how tall the image plane is.

**Key formula:** with the image plane at distance `f`, the half height is `h = f · tan(θ/2)`, and the half width is `a = h · (n_x / n_y)`.

**Explanation.** Draw a right triangle from the eye to the centre of the image plane (length `f`) and up to its top edge (length `h`). The angle at the eye is **half** the field of view, so `tan(θ/2) = h / f`. The aspect ratio keeps pixels square. This was Exercise 1 in Assignments 2 and 3 (`image_y` in the code).

**On the exam:** part (a) of **Q3**.

**Study:** `Assignment 4` slides 6–8 · `12` slides 19–21 · Practice Book Q3.

## C3. Orthographic vs perspective rays (mock Q3)

**What it is.** Two ways to generate one ray per pixel.

**Key formulas:** pixel centre on the image plane `x_s = −a + 2a(i + 0.5)/n_x`, `y_s = −h + 2h(j + 0.5)/n_y`.

- **Orthographic:** origin `e + x_s u + y_s v`, direction `−w`. All rays are parallel.
- **Perspective:** origin `e`, direction `x_s u + y_s v − f w`. All rays start at the eye.

**Explanation.** In orthographic projection every pixel looks straight ahead from its own spot, like looking through a bundle of parallel straws: objects keep the same size at any distance and parallel lines stay parallel. In perspective every ray fans out from one point, like a real eye or camera: far objects look smaller (foreshortening) and parallel lines converge to a vanishing point.

**On the exam:** this *is* mock **Q3**.

**Study:** `05` slides 6–10 (slides 9–10 are mock Q3 with a model answer) · `09` slides 15–19 · Practice Book Q3.

---

# Part D. Input: geometry (recap 17–26)

## D1. Rays

**What it is.** A ray in parametric form: `p(t) = e + t·d` for `t ≥ 0`.

**Explanation.** `e` is where the ray starts, `d` is its direction, and `t` says how far along you are. `t = 0` is the start; negative `t` is behind it and doesn't count. If `d` is a unit vector, `t` is an actual distance. Every intersection test is the same idea: plug `p(t)` into the shape's equation and solve for `t`.

**Study:** `05` slide 5 · `02` slides 8–10 (if vectors feel rusty).

## D2. Triangles (explicit parametrization)

**What it is.** Every point of a triangle with vertices `a, b, c` can be written as `f(u, v) = a + u(b − a) + v(c − a)`, with `u ≥ 0`, `v ≥ 0` and `u + v ≤ 1`.

**Explanation.** Start at corner `a`, walk `u` of the way toward `b` and `v` of the way toward `c`. The three conditions keep you inside the triangle. To intersect a ray with a triangle, set `e + t d = a + u(b − a) + v(c − a)`. That is three equations (x, y, z) in three unknowns `t, u, v`, a 3×3 linear system. Accept the hit only if `t > 0`, `u ≥ 0`, `v ≥ 0` and `u + v ≤ 1`.

**On the exam:** part of **Q4**; it was the core of Assignment 4.

**Study:** `05` slide 18 · `Assignment 4` slides 10–14 · Practice Book Q4.

## D3. Barycentric coordinates

**What it is.** A second way to name a point in a triangle: `p = α a + β b + γ c` with `α + β + γ = 1`.

**Key facts:**

- Unique for any non-degenerate (non-collinear) triangle.
- **Ratio of areas:** `α = area(p, b, c) / area(a, b, c)`, and similarly for `β`, `γ`. Each weight is the area of the small triangle *opposite* its vertex.
- `p` is **inside** the triangle exactly when all three weights are ≥ 0. A negative weight means you're outside, past the opposite edge.
- They are linear functions of `p`, so they're cheap to update pixel by pixel.
- Link to D2: `β = u`, `γ = v`, `α = 1 − u − v`.

**Explanation.** Imagine three magnets at the corners. `α, β, γ` say how strongly each corner pulls `p`. If `p` sits on corner `a`, then `α = 1` and the others are 0. At the centroid all three are 1/3. The same weights let you **interpolate anything** stored at the corners: colour, normals, UVs, depth.

**On the exam:** the heart of predicted **Q4**, and they reappear in texture mapping (Q8).

**Study:** `10` slides 10–14 (and 15–17 for interpolation) · `02` slides 15–16 (triangle area with the cross product) · Practice Book Q4.

## D4. Implicit surfaces and the sphere

**What it is.** An implicit surface is all points where `f(p) = 0`, with `f: R³ → R`.

**Key facts:**

- `f(p) < 0` inside, `f(p) > 0` outside, `f(p) = 0` on the surface.
- By construction it is a **closed, watertight** shape.
- Sphere: `f(x, y, z) = x² + y² + z² − R²`.
- **Normal = gradient:** `n = ∇f / ‖∇f‖`. For the sphere, `∇f = 2p`, so `n = p / R`.

**Explanation.** An implicit function is a test: give it any point and it tells you which side of the surface you're on. That makes inside/outside questions trivial, and it's exactly what a ray tracer needs. Substitute `p(t) = e + t d` into `f = 0` and solve for `t`. For a sphere, or any quadric such as a tube, cone or ellipsoid, you get a quadratic `A t² + B t + C = 0`. The discriminant `Δ = B² − 4AC` tells you how many hits: none if `Δ < 0`, one (tangent) if `Δ = 0`, two if `Δ > 0`. Keep the **smallest `t > 0`**.

**On the exam:** this is mock **Q1** (ray–tube) and part (a) of **Q2**.

**Study:** `05` slides 12–17 (16–17 is mock Q1) · `06, 08 and 14` slides 4–5 · Practice Book Q1.

## D5. Implicit vs explicit: pros and cons (mock Q2)

**What it is.** Comparing the two ways to describe a surface.

| | Implicit (`f(p) = 0`) | Explicit / parametric (triangles, `f(u, v)`) |
|---|---|---|
| What it gives you | a **test**: is this point inside? | a **list**: here are points on the surface |
| Strengths | compact; CSG is easy; inside/outside is free; good for fluids and solids; easy to ray march | easy to generate points; easy to rasterize; easy to texture with UVs; GPU friendly |
| Weaknesses | hard to rasterize; hard to list points or texture | inside/outside is hard; booleans (CSG) are hard |

**CSG (constructive solid geometry)** with `f < 0` inside: union = `min(f_A, f_B)`, intersection = `max(f_A, f_B)`, difference `A − B = max(f_A, −f_B)`.

**Why implicit surfaces suit ray tracing but not rasterization.** A ray tracer asks "where does this ray meet the surface?" That means solving `f(e + t d) = 0`, which is a closed formula for quadrics and **ray marching / sphere tracing** in general. A rasterizer needs explicit triangles to project onto the screen, and an implicit function only *tests* points, it doesn't *list* them. So for rasterization you first have to convert it to triangles (for example with marching cubes).

**On the exam:** this *is* mock **Q2**.

**Study:** `06, 08 and 14` slides 4–7 (slides 6–7 are mock Q2 with a model answer) · Practice Book Q2.

---

# Part E. Input: materials and textures (recap 27–37)

## E1. Shading variables

**What it is.** The three unit vectors at a surface point that every shading formula uses:

- `l`: toward the **light**
- `v`: toward the **viewer** (camera)
- `n`: the surface **normal**

Plus the **half vector** `h = (v + l) / ‖v + l‖`, halfway between the light and view directions.

**Explanation.** Always draw these four arrows starting *at* the surface point, and normalize them. Most mistakes come from an arrow pointing the wrong way (for example `l` from the light instead of toward it) or from forgetting to normalize.

**Study:** `05` slide 20.

## E2. Diffuse vs specular

**What it is.** Two kinds of reflection.

- **Diffuse (Lambert):** `k_d · I · max(0, n · l)`. A matte surface. Brightness depends only on the angle to the light, **not on the viewer**.
- **Specular (Blinn–Phong):** `k_s · I · max(0, n · h)^p`. A shiny highlight that **moves when the viewer moves**. A bigger exponent `p` gives a smaller, sharper highlight. From glossy to a perfect mirror, the highlight gets tighter.

**Explanation.** Chalk looks the same from every angle: that's diffuse. A shiny apple has a bright spot that slides as you walk around it: that's specular. The `max(0, …)` stops lights *behind* the surface from making it darker.

**On the exam:** **Q5** loves "which term changes when the camera moves?" (only specular).

**Study:** `05` slides 21–22 and 26–27 · Practice Book Q5.

## E3. Noise and Perlin noise

**What it is.** A way to make natural-looking random patterns (marble, clouds, wood) with a function instead of an image.

**What we want from noise:** controllable appearance, compact, continuous, **non-periodic**, fast, and usable on 3D objects (mapped to the surface or as a 3D function).

**Perlin noise algorithm (2D):**

1. A regular grid (lattice) has a random **unit gradient vector** `v(c_i)` at every corner.
2. For a point `p`, find the 4 corners of its cell, `c_1 … c_4`.
3. For each corner, compute the dot product `v(c_i) · (p − c_i)`.
4. Return the **bilinear interpolation** of those 4 dot products at `p`.

**Explanation.** Each corner has an arrow that says "increase in this direction". The dot product measures how far `p` lies in that direction from the corner. Blending the four values smoothly gives a value that changes gently from point to point. Pure random pixels look like TV static; Perlin noise looks like a landscape. Two facts often asked: the value is **0 at every lattice corner** (because `p − c_i = 0` there), and summing **octaves** (the same noise at double the frequency and half the amplitude) adds detail and hides that grid pattern. A smooth fade such as `3w² − 2w³` instead of a straight line removes visible creases at cell edges.

**On the exam:** part of predicted **Q8**; it was Assignment 3.

**Study:** `06, 08 and 14` slides 8–10 (Perlin by hand) · Practice Book Q8.

## E4. Bump mapping vs displacement mapping

**What it is.** Two ways to add surface detail.

- **Bump (and normal) mapping:** the texture stores **normals** (or normal offsets). Only the **shading** changes; the geometry stays flat.
- **Displacement mapping:** the texture stores **offsets** that actually **move the surface**, usually along the normal.

**Explanation.** Bump mapping is a lighting trick: a flat wall looks bumpy because each pixel is lit as if tilted. But look at its edge (the **silhouette**) and it's still a straight line, and the bumps cast no real shadows. Displacement mapping really moves the vertices, so the silhouette is bumpy too, but you need a finely subdivided mesh and it costs more.

**On the exam:** an "explain the difference" part in **Q8**.

**Study:** `13` slides 5–7 · Practice Book Q8.

## E5. Texture mapping with UV coordinates

**What it is.** Gluing an image onto a surface. Each vertex stores a texture coordinate `(u, v)` into the image.

**How it works (recap "What do you need?"):**

1. Each triangle vertex has a 3D position and a 2D `(u, v)`.
2. For a pixel inside the triangle, **interpolate the UVs** with barycentric weights (D3).
3. **Look up** the texture at that `(u, v)`. The texture value itself is interpolated (filtered) before the shader uses it.

**Filtering.** **Nearest** picks the closest texel (blocky). **Bilinear** blends the 4 nearest texels: lerp along `u` on both rows, then lerp along `v`. When one pixel covers **many** texels (far away, minification) you get shimmering and moiré, which **mipmaps** fix: pre-shrunk copies at 1/2, 1/4, …, costing only about **4/3** of the original memory. When one texel covers **many** pixels (close up, magnification) bilinear filtering smooths it.

**On the exam:** "describe texture mapping" and a bilinear computation in **Q8**.

**Study:** `13` slides 9–14 (UV mapping), 16–18 (bilinear), 19–23 (mipmaps) · Practice Book Q8.

## E6. What makes a good parametrization

**What it is.** A parametrization is the map between a 3D surface and the flat UV domain. "Good" usually means:

- **Low geometric distortion:** shapes and areas are preserved, so a checkerboard stays square and evenly sized.
- **Bijectivity:** one-to-one, so no triangles fold over or overlap in UV space.
- **Few cuts and charts:** fewer seams where the texture can show breaks.

**Explanation.** Think of peeling an orange and flattening the peel. You can't flatten a sphere without stretching or cutting it. More cuts (more charts) means less stretching but more seams. One cut means fewer seams but more stretching. That trade-off is a classic "explain" question.

**Study:** `06, 08 and 14` slides 19 and 21–22 · Practice Book Q8.

## E7. Harmonic mapping

**What it is.** A standard way to compute UVs for a disk-shaped patch of mesh.

**How it works:** pin the boundary vertices onto a convex shape (for example a circle or square) in UV space. Every interior vertex's UV is set to the **weighted average of its neighbours**: `u_i = Σ k_ij u_j / Σ k_ij`. That gives one sparse linear system; solve it.

**Explanation.** Picture the mesh edges as rubber bands. Nail the outer ring to a circle on a table and let the inside settle; each interior point comes to rest where its neighbours' pulls balance. With **positive weights and a convex boundary**, the result has no fold-overs (Tutte's theorem). Uniform weights are simple; cotangent weights follow the 3D shape better but can turn negative, which removes the guarantee.

**Study:** `06, 08 and 14` slide 20 · Practice Book Q8.

---

# Part F. Renderer 1: ray tracing (recap 38–46)

## F1. The final shading equation

**Key formula:**

`L = k_a I_a + k_d I max(0, n · l) + k_s I max(0, n · h)^p`

i.e. **ambient + diffuse + specular**. With several lights, compute the diffuse and specular terms for each visible light and **add them up**; add ambient once.

**Explanation.** Ambient is a constant floor so nothing is pitch black. Diffuse depends on the light angle. Specular depends on the light *and* the viewer. Point lights often fade with distance (`I / r²`). Compute each RGB channel separately.

**On the exam:** the compute part of predicted **Q5**. Expect to evaluate it for given vectors.

**Study:** `05` slides 23–25 · Practice Book Q5.

## F2. Shadows and shadow rays

**What it is.** A point is in shadow for a light if something blocks the straight path from the point to that light.

**Algorithm (Assignment 3, Ex 2 `is_light_visible`):** from the hit point `p`, cast a ray toward the light. If it hits anything **before reaching the light**, skip that light's diffuse and specular terms (keep ambient).

**The epsilon trick.** Because of rounding, the computed `p` can sit just below its own surface, so the shadow ray would "hit itself" at `t ≈ 0` and everything would look shadowed (**shadow acne**). Start the shadow ray at `t = ε` (or at `p + ε n`). Also, only count hits with `t` less than the distance to the light: a blocker *behind* the light doesn't cast a shadow.

**On the exam:** the "explain a case" part of **Q5**.

**Study:** `05` slide 29 · Practice Book Q5.

## F3. Mirror reflection

**Key formula:** `r = d − 2(d · n) n` with `n` a unit normal.

**Explanation.** Split the incoming direction into a part along the surface and a part along the normal. A mirror keeps the along-surface part and flips the normal part. A ray tracer then traces the reflected ray recursively and adds its colour, weighted by how reflective the surface is, with a maximum bounce count so it stops. (Mirror reflection is in 05 Ray Tracing and **in range**; only path tracing from Ray Tracing II is out.)

**Study:** `05` slides 30–32 · Practice Book Q5.

## F4. The basic ray tracing algorithm

**The three steps:**

1. **Generate** a ray for each pixel (Part C).
2. **Intersect** it with every object; keep the **closest** hit, the smallest `t > 0`.
3. **Shade** the hit point: shading equation, shadow rays, reflection.

**Explanation.** Practise saying this as a full answer: input (camera, objects, lights, materials), the loop, the closest-hit rule, the shading, the output (the image). That is the "describe an algorithm" format the instructor uses.

**Study:** `05` slides 3 and 33–34 · Practice Book Q5.

## F5. Acceleration: spatial index vs bounding volume hierarchy

**What it is.** With many objects, testing every one per ray is slow (O(n)). The recap gives two main ideas:

1. **Index space itself (spatial index):** grids, k-d trees, octrees, BSP trees. Space is cut into cells; an object can land in several cells, but cells never overlap.
2. **Group the primitives (bounding volume hierarchy, BVH):** a tree of boxes around groups of objects. Each object is stored once, but sibling boxes can overlap.

**The AABB tree (Assignment 4).** Each node stores an axis-aligned box around all triangles below it. Build top-down: split the triangles (for example at the median along the longest axis), recurse, and make each parent box the union of its children. Traverse: if the ray misses a box, skip everything inside. If it hits, go down. Keep the closest `t` found so far, and **don't stop at the first box hit**: boxes overlap, and a box hit is only a candidate.

**Slab test (ray vs box).** For each axis, `t_1 = (min − e)/d` and `t_2 = (max − e)/d`; swap so `t_1 ≤ t_2`. Then `t_enter = max of the t_1`, `t_exit = min of the t_2`. The ray hits the box if `t_enter ≤ t_exit` and `t_exit ≥ 0`. If a direction component is 0, the ray is inside that slab for all `t` or for none.

**On the exam:** **backup B1** in the Practice Book; could replace one of Q4 to Q8.

**Study:** `07` slides 5–16 and 19–23 · `Assignment 4` slides 17–30 · Practice Book B1.

---

# Part G. Renderer 2: rasterization (recap 47–57)

## G1. The rasterization pipeline

**The stages:** vertex attributes and uniforms → **vertex shader** → primitive assembly → **rasterization** → **fragment shader** → **blending** → RGBA image.

**Explanation.** The **vertex shader** runs once per vertex and decides *where* it lands on screen (applies the transforms). **Assembly** groups vertices into triangles. **Rasterization** finds which pixels each triangle covers (as *fragments*) and interpolates the vertex data. The **fragment shader** runs once per fragment and decides *what colour* it is. **Blending** combines fragments into the framebuffer, with the depth test. **Attributes** differ per vertex (position, normal, UV); **uniforms** are the same for the whole draw (matrices, light position).

**On the exam:** "describe the pipeline" in **Q7**.

**Study:** `11` slides 5–13 · Practice Book Q7.

## G2. The viewing transformation

**What it is.** The chain of matrices that takes a vertex from its model to the screen:

object space →(**model**)→ world space →(**camera**)→ camera space →(**projection**)→ canonical view volume →(**viewport**)→ screen space

In one line, with column vectors (read right to left): `p_screen = M_vp · M_proj · M_cam · M_model · p`.

**Explanation.** Model puts the object in the scene. Camera moves the world so the camera sits at the origin looking down `−z` (it's the **inverse** of the camera's frame `[u v w e]`). Projection squeezes the visible volume into the cube `[−1, 1]³`. Viewport stretches that cube to pixel coordinates. **Homogeneous coordinates** (a 4th coordinate: `w = 1` for points, `w = 0` for directions) let translation be a matrix too, so the whole chain is one product.

**On the exam:** the "describe the pipeline" part of predicted **Q6**.

**Study:** `09` slides 4 and 24–27 (then 16–19 orthographic, 21–23 viewport) · `06, 08 and 14` slides 12–13 (homogeneous coordinates) · Practice Book Q6.

## G3. Perspective projection

**What it is.** Making far things look smaller by **dividing by depth**.

**Key facts:**

- Similar triangles: `y_s = d · y / z`.
- Division isn't linear, but homogeneous coordinates encode it: put `z` into `w`, then divide by `w` at the end.
- The perspective matrix `P` has rows `(n,0,0,0)`, `(0,n,0,0)`, `(0,0,n+f,−fn)`, `(0,0,1,0)`. It maps the frustum to a box, and then the orthographic matrix finishes the job: **perspective = M_orth · P**, one extra matrix and one division.
- Depth after the divide is **not linear** in `z`: more precision near the camera, less far away.
- Field of view: `t = |n| tan(θ/2)`, `r = t · aspect`, `b = −t`, `l = −r`.

**Explanation.** "Until now" (recap 51), every transform kept straight lines and was linear in the coordinates. Perspective needs a division by `z`. The trick is to let the matrix copy `z` into the last coordinate, so dividing by `w` performs the division by depth. Orthographic projection never divides, so sizes don't change with distance.

**On the exam:** the derivation part of predicted **Q6** (for example derive the third row of `P`, or push a point through it).

**Study:** `12` slides 5, 11–16, 18 and 22–25 · Practice Book Q6.

## G4. Triangle rasterization

**Algorithm (recap 53):** for each pixel `(x, y)` (in practice, only inside the triangle's bounding box), compute `(α, β, γ)`; if all three are in `[0, 1]`, set the pixel. Then interpolate colour, depth, normals and UVs with the same weights.

**Explanation.** It's barycentric coordinates (D3) used as an inside test. The bounding box avoids testing the whole screen. Sharing the edge rule between neighbouring triangles avoids gaps or double-drawn pixels.

**On the exam:** "describe triangle rasterization" in predicted **Q4**.

**Study:** `10` slides 19–21 · Practice Book Q4.

## G5. The z-buffer and z-fighting

**What it is.** The standard way to decide which surface is visible at each pixel.

**Algorithm:** keep a depth buffer alongside the image. When a new fragment arrives, draw it **only if it is closer** than the depth already stored, then store its depth. It always works, it's cheap, and it's the default on all graphics hardware. **You still have to sort for transparency** (B3).

**z-fighting.** The depth buffer has limited bits (it is quantized). Two surfaces very close in depth can round to the same value, so pixels flicker between them. Fixes: push the near plane farther out (depth precision is concentrated near it), use more depth bits, or separate the surfaces.

**Why not just sort objects?** Sorting whole objects by depth (the painter's algorithm) fails when objects intersect or overlap cyclically. The z-buffer decides per pixel, so it handles both.

**On the exam:** **Q7** ("depth sorting vs z-buffer", "what is z-fighting").

**Study:** `10` slides 23–28 · Practice Book Q7.

## G6. 2D transformations (backup B3)

**What it is.** Scaling, rotation, shear and translation as matrices, combined into one.

**Key facts:**

- With column vectors, the **rightmost matrix acts first**: `T R S p` scales, then rotates, then translates.
- Rotate about a pivot `c`: `T(c) R T(−c)`.
- Normals transform with the **inverse transpose**: `n' = (M⁻¹)ᵀ n`, so they stay perpendicular under non-uniform scaling.

**Study:** `06, 08 and 14` slides 12–17 · Practice Book B3.

## G7. Point in polygon (backup B2, Assignment 1)

**What it is.** Is a 2D point inside a polygon? Cast a ray from the point (for example toward `+x`) and count edge crossings: **odd means inside, even means outside**. Handle a ray passing exactly through a vertex consistently.

**Study:** `02` slides 33–36 · Practice Book B2.

---

# Part H. The mock questions (recap 59–72)

The instructor showed three full questions. Expect the real final to look like these.

| Mock | Topic | This guide | Deck slides | Practice Book |
|---|---|---|---|---|
| **Q1. Ray–tube intersection** | Substitute the ray into `y² + z² = r²`, solve the quadratic, take the smallest `t > 0`, normal `(0, y, z)/r`. | D1, D4 | `05` 16–17 | Q1 |
| **Q2. Implicit vs explicit surfaces** | One example of each, two advantages of each, why implicit suits ray tracing but not rasterization. | D4, D5 | `06, 08 and 14` 6–7 | Q2 |
| **Q3. Orthographic vs perspective rays** | Pixel centre on the image plane, the ray for each projection, how the images differ. | C1–C3 | `05` 9–10 | Q3 |

**Why does the tube's normal have no x part?** The tube `y² + z² = r²` doesn't depend on `x`, so `∂f/∂x = 0`. The surface looks the same all along its axis.

---

# Last-day checklist

Can you do each of these from a blank page?

- [ ] Explain ray tracing vs rasterization with a table (A2).
- [ ] Composite one colour over another and say why order matters (B3).
- [ ] Build `u, v, w` from `e, g, t` (C1) and compute `h` from the field of view (C2).
- [ ] Write both the orthographic and the perspective ray for pixel `(i, j)` (C3).
- [ ] Intersect a ray with a sphere or tube, and give the normal (D4).
- [ ] Compute barycentric coordinates and decide inside or outside (D3).
- [ ] Give two pros of implicit and two of explicit surfaces, plus CSG with min and max (D5).
- [ ] Evaluate `L = k_a I_a + k_d I max(0, n·l) + k_s I max(0, n·h)^p` (F1).
- [ ] Explain shadow rays and the epsilon offset (F2), and reflect a direction (F3).
- [ ] Compute one Perlin sample and explain octaves (E3).
- [ ] Bump vs displacement, and nearest vs bilinear vs mipmap (E4, E5).
- [ ] Name the stages of the rasterization pipeline and of the viewing transformation (G1, G2).
- [ ] Explain the divide by `w` and why depth is not linear (G3).
- [ ] Explain the z-buffer, z-fighting and why transparency still needs sorting (G5).
- [ ] Explain what makes a good parametrization and how harmonic mapping works (E6, E7).
- [ ] Slab test, and why BVH traversal can't stop at the first box hit (F5).
