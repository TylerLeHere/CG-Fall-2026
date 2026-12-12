# CSC 305 Final Exam Practice (built from the "15 - Final" recap)

This file follows the **Final recap** lecture (72 slides). Read the "What the recap tells us" section first, then work through Q1 to Q8.

**How to use it.** Each question has four parts:

1. **Concepts.** What you must know before you try it.
2. **The exam question.** Cover everything below it and answer on paper first.
3. **Worked solution.** Compare and mark what you missed.
4. **Extra practice + solutions.** Problems in the same style, with full solutions underneath. Cover the solutions while you work.

No code on the final (it is AI level A and asks for concepts, math and reasoning). Every question is worth [10].

---

## What the recap tells us

### The final range (slide 2)

| In range | Out of range (crossed out in red on the slide) |
|---|---|
| 01 Intro, 02 Linear Algebra, 03 C++, 04 Images | **05 Ray Tracing II** (path tracing) |
| 05 Ray Tracing, 06 Procedural Synthesis | **07 Meshes** |
| 07 Spatial Data Structures, 08 2D Transformations | **Extra: Image Generation** |
| 09 Viewing, 10 Rasterization Theory, 11 Rasterization Implementation | Any slide labelled "Extra" |
| 12 Perspective Projection, 13 Texture Mapping, 14 Parametrization | |
| **All assignments, including A1** (point in polygon, ray tracing, shadows, mesh + AABB tree) | |

So: half-edges and mesh data structures (07 Meshes) are out, but A4 (ray–triangle + AABB tree) is still in because assignments are in range. Ray Tracing II is only the path-tracing lecture: shadows and mirror reflection belong to 05 Ray Tracing and stay in range (shadow rays also appear in the recap through A3 Ex 2).

### The 8 questions

The recap slides show **three mock questions in full (Q1 to Q3)**. The final has 8 questions. **Q4 to Q8 below are predictions**, one per big block of the recap that the mock questions did not cover. The recap is organised around the "Rendering procedure" diagram (Input → Renderer → Output), and each block maps to one question:

| # | Topic | Source in recap | Status |
|---|---|---|---|
| Q1 | Ray–tube (quadric) intersection and normals | Ray, Implicit model, Sphere | Mock question given |
| Q2 | Implicit vs explicit surfaces | Triangle, Implicit model, pros/cons | Mock question given |
| Q3 | Orthographic vs perspective ray generation | Camera transformation, Ex 1 FOV, direction of projection | Mock question given |
| Q4 | Barycentric coordinates, ray–triangle, triangle rasterization | Barycentric slides (×4), Triangle rasterization | Predicted |
| Q5 | Blinn–Phong shading and shadow rays | Shading variables, Final shading equation (shown twice), Shadows, Ex 2 | Predicted |
| Q6 | Viewing pipeline, homogeneous coordinates, perspective projection | Viewing transformation, "Until now…", Perspective projection | Predicted |
| Q7 | Images and visibility: alpha compositing, RGB/CMYK, z-buffer, z-fighting, ray tracing vs rasterization | Images, Alpha, Two major approaches, Pipeline, z-buffer, z-fighting | Predicted |
| Q8 | Textures and procedural synthesis: Perlin noise, bump vs displacement, UV mapping, parametrization | Noise, Perlin, Bump, Displacement, "What do you need?", Good parametrization, Harmonic mapping | Predicted |
| Backup | BVH / slab test (A4), point in polygon (A1), 2D transforms | Multiple objects, Two main ideas | Possible |

The mock questions all use the same pattern: **(a) derive / compute, (b) explain a case or a condition, (c) explain a difference or give a normal**. Expect Q4 to Q8 in that shape too.

---

## Q1. Ray–Tube Intersection [10] (mock question from the recap)

### Concepts

- **Parametric ray.** `p(t) = e + t d`, with `t ≥ 0`. `e` is the origin, `d` the direction. Only `t ≥ 0` is in front of the ray (in practice `t ≥ ε`).
- **Implicit surface.** The set of points where `f(p) = 0`. Sign of `f` tells inside (`< 0`) or outside (`> 0`).
- **Recipe for ray vs implicit surface.** Substitute `p(t)` into `f(p) = 0`. You get an equation in `t` only. For a **quadric** (sphere, tube, ellipsoid, cone) it is a quadratic `A t² + B t + C = 0`.
- **Quadratic formula.** `t = (−B ± √(B² − 4AC)) / (2A)`. The discriminant `Δ = B² − 4AC` tells you: `Δ < 0` no hit, `Δ = 0` tangent (one hit), `Δ > 0` two hits. Take the **smallest `t ≥ 0`**.
- **Normal of an implicit surface = gradient.** `n = ∇f / ‖∇f‖`. For a sphere `x² + y² + z² − R²`, `∇f = 2p`, so `n = p / R`.
- **Why the tube normal has no x.** The tube `y² + z² = r²` does not depend on `x`, so `∂f/∂x = 0`. The surface does not change along its axis.

### The exam question

An infinite tube of radius `r` runs along the x-axis: `y² + z² = r²`.
(a) Derive the intersection between the tube and a ray with origin `e` and direction `d`.
(b) When does the ray miss the tube?
(c) Give the unit surface normal at an intersection point `p`.

### Worked solution

**(a)** The ray is `p(t) = e + t d`, `t ≥ 0`. Only the y and z components matter:

`(e_y + t d_y)² + (e_z + t d_z)² − r² = 0`

Expand: `(d_y² + d_z²) t² + 2(e_y d_y + e_z d_z) t + (e_y² + e_z² − r²) = 0`, so

- `A = d_y² + d_z²`
- `B = 2(e_y d_y + e_z d_z)`
- `C = e_y² + e_z² − r²`

`t = (−B ± √(B² − 4AC)) / (2A)`. Take the smallest root with `t ≥ 0` (or `t ≥ ε`) and the hit point is `p = e + t d`.

**(b)** The ray misses when:

- `B² − 4AC < 0`: no real root, the line never meets the tube.
- `A = 0`: `d_y = d_z = 0`, the ray is parallel to the axis. The equation reduces to `C = 0`: the ray either lies exactly on the surface (`C = 0`) or never touches it.
- **Both roots are negative**: the tube is behind the ray.

(Extra mark-worthy note: if `C < 0` the origin is inside the tube, so one root is negative and one is positive. The ray hits the tube from the inside.)

**(c)** `f(x, y, z) = y² + z² − r²`, so `∇f = (0, 2y, 2z)`. At the hit point `‖(0, 2p_y, 2p_z)‖ = 2r`, so

`n = (0, p_y, p_z) / r`

It has no x-component because the surface does not change along the axis.

### Extra practice

**P1.1 (sphere, numeric).** Sphere centre `c = (0, 0, 5)`, radius `R = 2`. Ray `e = (0, 0, 0)`, `d = (0, 0, 1)`. Find `t`, the hit point and the normal.

**P1.2 (offset tube).** A tube of radius 1 runs parallel to the z-axis through `(2, 0, z)`: `(x − 2)² + y² = 1`. Ray `e = (0, 0, 0)`, `d = (1, 0, 0)`. Find the hit and the normal.

**P1.3 (finite tube).** The tube `y² + z² = 1` is cut to `0 ≤ x ≤ 4` (open ends, no caps). For each ray, find the visible hit or say it misses.
(a) `e = (0, 0, −3)`, `d = (3, 0, 1)`
(b) `e = (−6, 0, −3)`, `d = (2, 0, 1)`

**P1.4 (ellipsoid normal).** `f(x, y, z) = x²/4 + y² + z² − 1`. Check that `p = (√2, √½, 0)` is on the surface, then give the unit normal. Is it the same as `p / ‖p‖`? Why?

**P1.5 (ray–plane).** Plane `y = −1`. Ray `e = (0, 1, 0)`, `d = (0, −1, 1)`. Derive the general formula and find the hit. When does a ray miss a plane?

**P1.6 (concept).** Does `d` need to be a unit vector for the quadratic to work? What changes if it is not?

### Solutions

**P1.1.** `A = d·d = 1`. `B = 2 d·(e − c) = 2(1)(−5) = −10`. `C = ‖e − c‖² − R² = 25 − 4 = 21`. `Δ = 100 − 84 = 16`. `t = (10 ± 4)/2 = 3 or 7`. Smallest positive is `t = 3`, so `p = (0, 0, 3)`. Normal `n = (p − c)/R = (0, 0, −2)/2 = (0, 0, −1)`, pointing back at the camera, as expected.

**P1.2.** Substitute `x = t, y = 0`: `(t − 2)² − 1 = 0` gives `t² − 4t + 3 = 0`, so `t = 1 or 3`. Hit at `t = 1`, `p = (1, 0, 0)`. `∇f = (2(x − 2), 2y, 0) = (−2, 0, 0)`, so `n = (−1, 0, 0)`. No z-component because this tube's axis is z.

**P1.3.** Both rays give `A = 1`, `B = 2(−3)(1) = −6`, `C = 9 − 1 = 8`, so `t = 2 or 4` for the infinite tube. Now check the x range.
(a) `t = 2`: `x = 0 + 3·2 = 6` (outside `[0, 4]`). `t = 4`: `x = 12` (outside). **Miss.**
(b) `t = 2`: `x = −6 + 4 = −2` (outside). `t = 4`: `x = −6 + 8 = 2` (inside). **Hit at `p = (2, 0, 1)`**, on the *inside* wall (the ray entered through the open end). Formula normal `(0, 0, 1)` points outward, away from the ray, so flip it to `(0, 0, −1)` for shading.
Lesson: for a clipped surface you must test **both** roots, not just the smaller one.

**P1.4.** `2/4 + ½ + 0 = 1`. On the surface. `∇f = (x/2, 2y, 2z) = (0.707, 1.414, 0)`, length `√2.5 = 1.581`, so `n ≈ (0.447, 0.894, 0)`. But `p/‖p‖ ≈ (0.894, 0.447, 0)`. Different: `p/‖p‖` is only the normal for a sphere centred at the origin. In general always use the gradient.

**P1.5.** A plane through point `a` with normal `n` is `n · (p − a) = 0`. Substitute the ray: `n · (e + t d − a) = 0`, so `t = n · (a − e) / (n · d)`. Here `n = (0, 1, 0)`, `a = (0, −1, 0)`: `n·d = −1`, `n·(a − e) = −2`, `t = 2`, `p = (0, −1, 2)`. Misses when `n · d = 0` (ray parallel to the plane) or `t < 0` (plane behind the ray).

**P1.6.** No. The equation is still a correct quadratic in `t`, and `A = d·d` absorbs the length (for a unit `d`, `A = 1` for the sphere). The `t` values are then measured in units of `‖d‖`, not distance, so compare `t` between objects only if all use the same `d`. Normals must still be normalised.

---

## Q2. Implicit vs Explicit Surfaces [10] (mock question from the recap)

### Concepts

- **Implicit surface.** `f: R³ → R`, the surface is `{p : f(p) = 0}`. Sign gives inside / outside / on. Closed and watertight by construction. Examples: sphere `‖p − c‖² − r² = 0`, tube, plane, signed distance functions (SDFs), metaballs.
- **Explicit (parametric) surface.** A map from parameters to points, `f(u, v) → R³`. Example: triangle `f(u, v) = a + u(b − a) + v(c − a)`, `u, v ≥ 0`, `u + v ≤ 1`. A triangle mesh is a set of these. Parametric sphere `(r sinθ cosφ, r sinθ sinφ, r cosθ)`.
- **CSG (constructive solid geometry)** with the convention `f < 0` inside:
  - union `A ∪ B`: `min(f_A, f_B)`
  - intersection `A ∩ B`: `max(f_A, f_B)`
  - difference `A − B`: `max(f_A, −f_B)`
- **Normals.** Implicit: `∇f`. Parametric: `∂f/∂u × ∂f/∂v`. For a triangle `(b − a) × (c − a)`.
- **Rendering.** Ray tracing solves `f(e + t d) = 0` for `t` (closed form for quadrics, ray marching / sphere tracing in general). Rasterization needs explicit triangles, so implicit surfaces are first converted (e.g. marching cubes, 06 Procedural Synthesis).
- **Ray marching.** Step along the ray and watch for a sign change of `f`. **Sphere tracing**: if `f` is a true signed distance, step by `f(p)` each time. That step can never overshoot the surface.

### The exam question

(a) Give one example of an implicit surface and an explicit (parametric) surface.
(b) Give two advantages of each representation.
(c) Why are implicit surfaces natural to render with ray tracing but difficult with rasterization?

### Worked solution

**(a)** Implicit: sphere `f(p) = ‖p − c‖² − r² = 0`. Explicit: triangle `f(u, v) = a + u(b − a) + v(c − a)`, `u, v ≥ 0`, `u + v ≤ 1`.

**(b)**
Implicit advantages:
- Inside/outside test is easy: evaluate the sign of `f`.
- Closed and watertight by construction.
- CSG is simple: union is `min`, intersection is `max`.
- Compact (a few numbers describe a sphere).

Explicit advantages:
- Points on the surface are easy to generate: plug in `(u, v)`.
- Texture mapping is natural, because the parameters serve as UV coordinates.
- Triangle meshes map directly to GPU hardware.

(Two per side is enough. Pick the ones you can explain in one sentence each.)

**(c)** Ray tracing asks *where does a ray meet the surface?* Substituting the ray `e + t d` into `f(p) = 0` gives an equation in `t` alone. For quadrics such as spheres and tubes it is a quadratic; for a general surface you march along the ray until the sign of `f` changes.
Rasterization projects primitives (triangles) onto the screen and fills the pixels they cover. That requires explicit points on the surface. An implicit function only **tests** points; it does not **list** them. So the surface must first be converted to a triangle mesh (e.g. marching cubes).

### Extra practice

**P2.1 (CSG by hand).** Sphere A: centre `(0, 0, 0)`, `r = 1`, `f_A = ‖p‖² − 1`. Sphere B: centre `(1, 0, 0)`, `r = 1`. For `p = (0.5, 0, 0)` and `q = (−0.5, 0, 0)`, say whether each point is inside `A ∪ B`, `A ∩ B` and `A − B`.

**P2.2 (normals both ways).** Triangle `a = (0, 0, 0)`, `b = (1, 0, 0)`, `c = (0, 1, 0)`. Give its normal. Then give the plane containing it as an implicit function and get the normal from the gradient. Do they agree?

**P2.3 (convert).** Write the sphere of radius 2 centred at the origin both as an implicit and as a parametric surface. Which one gives you a UV for texturing for free?

**P2.4 (sphere tracing).** Ray `e = (0, 0, 0)`, `d = (0, 0, 1)`, SDF of a sphere centred at `(0, 0, 10)` with radius 2: `f(p) = ‖p − c‖ − 2`. Do three steps of sphere tracing. Why is stepping by `f(p)` safe? Why would a fixed step be worse?

**P2.5 (difference).** Explain in two lines why "the surface is closed by construction" is true for implicit but not for a triangle mesh.

### Solutions

**P2.1.** `f_A(p) = 0.25 − 1 = −0.75`, `f_B(p) = 0.25 − 1 = −0.75`. Union `min = −0.75` (inside), intersection `max = −0.75` (inside), `A − B = max(−0.75, +0.75) = 0.75` (outside, because `p` is inside B, which is carved away).
`f_A(q) = −0.75`, `f_B(q) = 2.25 − 1 = 1.25`. Union `−0.75` (inside), intersection `1.25` (outside), `A − B = max(−0.75, −1.25) = −0.75` (inside).

**P2.2.** `(b − a) × (c − a) = (1, 0, 0) × (0, 1, 0) = (0, 0, 1)`. Implicit plane `f(p) = z = 0`, `∇f = (0, 0, 1)`. Same. Order matters for the cross product: `(c − a) × (b − a)` gives `(0, 0, −1)`, which is why vertex order (counter-clockwise) defines the front face.

**P2.3.** Implicit: `x² + y² + z² − 4 = 0`. Parametric: `(2 sinθ cosφ, 2 sinθ sinφ, 2 cosθ)`, `θ ∈ [0, π]`, `φ ∈ [0, 2π)`. The parametric one: `(u, v) = (φ/2π, θ/π)` is a UV map (with distortion at the poles and a seam at `φ = 0`).

**P2.4.** Step 1: `p = (0,0,0)`, `f = 10 − 2 = 8`, move 8 to `(0,0,8)`. Step 2: `f = 2 − 2 = 0`. Surface hit at `t = 8` (in two steps; numerically you stop when `f < ε`). Safe because `f(p)` is the distance to the **nearest** surface point, so a ball of radius `f(p)` around `p` contains no surface: you cannot jump past it. A fixed step is either slow (small step) or misses thin features (big step).

**P2.5.** Every point of space has a sign, so the boundary between `f < 0` and `f > 0` always encloses a region: no holes possible. A mesh is just a list of triangles; nothing stops a missing triangle or a crack, so being closed must be checked separately.

---

## Q3. Orthographic vs Perspective Ray Generation [10] (mock question from the recap)

### Concepts

- **Camera frame from eye `e`, gaze `g`, up `t`** (slide 14):
  - `w = −g / ‖g‖` (w points **backwards**, away from what you look at)
  - `u = (t × w) / ‖t × w‖` (right)
  - `v = w × u` (true up)
- **Image plane** at distance `f` along `−w`. With vertical field of view `θ`, half height `h = f tan(θ/2)` (right triangle: opposite `h`, adjacent `f`, angle `θ/2`). Half width `a = h · n_x / n_y` (aspect ratio). This is A2/A3 Ex 1.
- **Pixel centres** are at `+0.5` (slide "Pixel coordinates": the first pixel centre is `(0.5, 0.5)`). Pixel `i` runs `0 … n_x − 1` left to right, `j` runs `0 … n_y − 1` bottom to top.
- **Orthographic.** All rays parallel, along `−w`. Origins spread over the image plane.
- **Perspective.** All rays start at the eye and go through the pixel.

### The exam question

A camera has frame `(u, v, w)` at `e` and an image of `n_x × n_y` pixels. The image plane is at distance `f` in front of the camera, and the vertical field of view is `θ`.
(a) Give the position of the centre of pixel `(i, j)` on the image plane.
(b) Give the ray origin and direction for that pixel under orthographic projection and under perspective projection.
(c) How do the two images differ?

### Worked solution

**(a)** `h = f tan(θ/2)`, `a = h · n_x / n_y`.

`x_s = −a + 2a (i + 0.5) / n_x`, `y_s = −h + 2h (j + 0.5) / n_y`

The image plane spans `[−a, a] × [−h, h]`, split into `n_x` and `n_y` cells; `+0.5` picks the centre of the cell. In world space the centre is `s = e + x_s u + y_s v − f w`.

**(b)**
- Orthographic: origin `e + x_s u + y_s v`, direction `−w`. Ray: `(e + x_s u + y_s v) + t(−w)`.
- Perspective: origin `e`, direction `x_s u + y_s v − f w`. Ray: `e + t(x_s u + y_s v − f w)`.

**(c)** Orthographic rays are parallel, so an object's size on screen does not depend on its distance, and parallel lines stay parallel. Perspective rays meet at the eye, so distant objects look smaller (foreshortening) and parallel lines converge.

### Extra practice

**P3.1 (camera frame).** Eye `e = (3, 0, 0)` looking at the origin with up `t = (0, 1, 0)`. Build `u, v, w` and check they form a right-handed frame.

**P3.2 (ray numbers).** `e = (0, 0, 0)`, `u = (1,0,0)`, `v = (0,1,0)`, `w = (0,0,1)`, `f = 1`, `θ = 90°`, `n_x = 4`, `n_y = 2`. For pixel `(3, 1)` give `x_s, y_s`, the orthographic ray and the perspective ray (normalised direction too).

**P3.3 (FOV).** `n_x = 800`, `n_y = 600`, `θ = 60°`, `f = 1`. Compute `h`, `a` and the image-plane position of pixel `(0, 0)`.

**P3.4 (concept).** In the orthographic camera, does changing `f` change the image? In the perspective camera, does changing `f` while keeping `θ` fixed change the image? Explain.

**P3.5 (concept).** Image rows in many APIs go top to bottom (slide: "Y is flipped in some APIs"). Rewrite `y_s` if `j = 0` is the top row.

**P3.6 (concept).** Why must `t` not be parallel to `g`?

### Solutions

**P3.1.** `g = (0,0,0) − (3,0,0) = (−3, 0, 0)`, `w = (1, 0, 0)`. `t × w = (0,1,0) × (1,0,0) = (1·0 − 0·0, 0·1 − 0·0, 0·0 − 1·1) = (0, 0, −1)`, so `u = (0, 0, −1)`. `v = w × u = (1,0,0) × (0,0,−1) = (0·(−1) − 0·0, 0·0 − 1·(−1), 0) = (0, 1, 0)`. Check `u × v = (0,0,−1) × (0,1,0) = (1, 0, 0) = w`. Right-handed. (Sanity: standing on +x looking at the origin, your right hand points to −z.)

**P3.2.** `h = tan 45° = 1`, `a = 1 · 4/2 = 2`. `x_s = −2 + 4(3.5)/4 = 1.5`, `y_s = −1 + 2(1.5)/2 = 0.5`.
Orthographic: origin `(1.5, 0.5, 0)`, direction `(0, 0, −1)`.
Perspective: origin `(0, 0, 0)`, direction `(1.5, 0.5, −1)`, normalised `÷ √3.5 = (0.802, 0.267, −0.535)`.

**P3.3.** `h = tan 30° = 0.5774`, `a = 0.5774 · 800/600 = 0.7698`. `x_s = −0.7698 + 1.5396 · 0.5/800 = −0.7688`, `y_s = −0.5774 + 1.1547 · 0.5/600 = −0.5764`. Bottom-left corner, half a pixel in.

**P3.4.** Orthographic: no. Every ray has direction `−w`, so moving the plane along `w` moves origins along their own rays: the same lines. (The width of the view is set by `a, h` directly.) Perspective with fixed `θ`: no. `h = f tan(θ/2)` scales with `f`, so every direction `x_s u + y_s v − f w` is scaled by the same factor: same rays, same image. Only `θ` (zoom) matters.

**P3.5.** `y_s = h − 2h (j + 0.5) / n_y`.

**P3.6.** If `t ∥ g` then `t × w = 0` and `u` cannot be normalised: "up" gives no information about which way is right.

---

## Q4. Barycentric Coordinates and Triangle Rasterization [10] (predicted)

The recap spends five slides on the triangle and barycentrics, plus the rasterization loop. Barycentrics are the link between ray tracing (05), rasterization (10) and texture interpolation (13).

### Concepts

- **Definition.** `p = αa + βb + γc` with `α + β + γ = 1`. Unique if `a, b, c` are not collinear.
- **Linear system** (2D): `[a_x b_x c_x; a_y b_y c_y; 1 1 1] · (α, β, γ)ᵀ = (p_x, p_y, 1)ᵀ`.
- **Ratio of areas.** `α = area(p, b, c)/area(a, b, c)`, `β = area(p, c, a)/area(a, b, c)`, `γ = area(p, a, b)/area(a, b, c)`. Each weight is the area of the sub-triangle **opposite** its vertex. Use **signed** areas: in 2D `area(a, b, c) = ½ [(b − a) × (c − a)]` = `½[(b_x − a_x)(c_y − a_y) − (c_x − a_x)(b_y − a_y)]`.
- **Inside test.** Inside iff all three are in `[0, 1]` (equivalently all `≥ 0`). `α < 0` means `p` is on the far side of edge `bc` from `a`.
- **Linear functions.** `α(x, y)` is linear in `x, y`, so on a pixel grid you can update it incrementally (add a constant per step).
- **Relation to the parametric triangle.** `a + β(b − a) + γ(c − a)` with `α = 1 − β − γ`. The slide's `u, v` are `β, γ`.
- **Ray–triangle.** Solve `e + t d = a + β(b − a) + γ(c − a)`, a 3×3 linear system in `(β, γ, t)`. Hit iff `t > ε`, `β ≥ 0`, `γ ≥ 0`, `β + γ ≤ 1`.
- **Interpolation.** Any per-vertex value (colour, depth, normal, UV) at `p` is `α q_a + β q_b + γ q_c`.
- **Rasterization loop** (recap slide): for every pixel `(x, y)`, compute `(α, β, γ)` and set the pixel if all are in `[0, 1]`. Use the triangle's **bounding box** instead of the whole screen. Pixels exactly on a shared edge need a tie rule so they are drawn exactly once.

### Predicted exam question

Triangle `a = (0, 0)`, `b = (4, 0)`, `c = (0, 4)`.
(a) Compute the barycentric coordinates of `p = (1, 1)` using areas. Verify.
(b) Compute them for `q = (3, 3)`. Is `q` inside? Which edge is it beyond?
(c) Vertex colours are red at `a`, green at `b`, blue at `c`, and depths `z_a = 1`, `z_b = 5`, `z_c = 9`. Give the colour and depth at `p`.
(d) Describe how barycentric coordinates are used to rasterize the triangle.

### Worked solution

`area(a, b, c) = ½ (4·4 − 0·0) = 8`.

**(a)** `area(p, b, c)`: `b − p = (3, −1)`, `c − p = (−1, 3)`, cross `= 3·3 − (−1)(−1) = 8`, area 4, so `α = 4/8 = 0.5`.
`area(p, c, a)`: `c − p = (−1, 3)`, `a − p = (−1, −1)`, cross `= (−1)(−1) − 3(−1) = 4`, area 2, so `β = 0.25`.
`γ = 1 − α − β = 0.25`. Check: `0.5(0,0) + 0.25(4,0) + 0.25(0,4) = (1, 1)`. ✓

**(b)** `area(q, b, c)`: `b − q = (1, −3)`, `c − q = (−3, 1)`, cross `= 1 − 9 = −8`, so `α = −4/8 = −0.5`.
`area(q, c, a)`: `c − q = (−3, 1)`, `a − q = (−3, −3)`, cross `= 9 + 3 = 12`, so `β = 6/8 = 0.75`. `γ = 0.75`.
Check: `0.75(4,0) + 0.75(0,4) = (3, 3)`. ✓ **Outside**, because `α < 0`: `q` is beyond edge `bc` (the hypotenuse `x + y = 4`), on the side away from `a`.

**(c)** Colour `= 0.5(1,0,0) + 0.25(0,1,0) + 0.25(0,0,1) = (0.5, 0.25, 0.25)`. Depth `= 0.5·1 + 0.25·5 + 0.25·9 = 4`.

**(d)** Project the triangle to screen (three 2D points). For every pixel centre in the triangle's bounding box compute `(α, β, γ)` (incrementally, since they are linear). If all three are in `[0, 1]` the pixel is covered: interpolate depth for the z-buffer test and interpolate attributes (colour, normal, UV) with the same weights, then shade.

### Extra practice

**P4.1 (count pixels).** On a 4×4 grid with pixel centres at `(i + 0.5, j + 0.5)`, which pixels does the triangle `(0,0), (4,0), (0,4)` cover? Which ones are exactly on an edge, and why does that matter for two triangles sharing that edge?

**P4.2 (ray–triangle).** Triangle `a = (0,0,0)`, `b = (1,0,0)`, `c = (0,1,0)`. Ray `e = (0.2, 0.3, 1)`, `d = (0, 0, −1)`. Set up the linear system, solve it and say whether it hits.

**P4.3 (ray–triangle miss).** Same triangle, ray `e = (0.8, 0.8, 1)`, `d = (0, 0, −1)`. Hit or miss? Which condition fails?

**P4.4 (concept).** Why are barycentric coordinates "linear functions" and why does that make rasterization fast?

**P4.5 (concept).** Give three different places in the course where barycentric coordinates are used.

**P4.6 (derive).** Show that `α = area(p, b, c)/area(a, b, c)` gives `α = 1` at `a` and `0` along edge `bc`.

### Solutions

**P4.1.** Inside means `x ≥ 0, y ≥ 0, x + y ≤ 4`. The centre `(i + 0.5, j + 0.5)` gives `x + y = i + j + 1`, so covered iff `i + j ≤ 3`: 4 + 3 + 2 + 1 = **10 pixels**. The 4 with `i + j = 3` have `x + y = 4` exactly: they lie **on** edge `bc` (`α = 0`). If a neighbouring triangle shares that edge, both would claim those pixels (drawn twice, which breaks blending) or neither would (cracks). A consistent tie-break rule (e.g. "top-left" edges own their pixels) gives each pixel to exactly one triangle.

**P4.2.** `e + t d = a + β(b − a) + γ(c − a)` becomes `[b − a | c − a | −d] (β, γ, t)ᵀ = e − a`:
`β·(1,0,0) + γ·(0,1,0) + t·(0,0,1) = (0.2, 0.3, 1)`, so `β = 0.2`, `γ = 0.3`, `t = 1`, `α = 0.5`. All non-negative, `β + γ ≤ 1`, `t > 0`: **hit** at `(0.2, 0.3, 0)`.

**P4.3.** `β = 0.8`, `γ = 0.8`, `t = 1`, but `β + γ = 1.6 > 1` (`α = −0.6`): **miss**. The ray hits the plane beyond edge `bc`.

**P4.4.** `α(x, y) = (signed area of pbc)/const`, and the area is a cross product that is linear in `p`. So `α(x + 1, y) = α(x, y) + const`: moving one pixel right is one addition per coordinate, not a full recomputation.

**P4.5.** Ray–triangle intersection (05, A4); triangle rasterization inside test and depth interpolation (10); interpolating UVs / colours / normals across a triangle (11, 13); also smooth (Phong) normal interpolation in A4.

**P4.6.** At `p = a`, `area(a, b, c)/area(a, b, c) = 1`. For `p` on segment `bc`, the triangle `p, b, c` is degenerate (all on one line), area 0, so `α = 0`. Since `α` is linear, it ramps from 1 at `a` to 0 at the opposite edge.

---

## Q5. Blinn–Phong Shading and Shadow Rays [10] (predicted)

The "Final shading equation" slide appears **twice** in the recap, followed by Shadows and A3 Ex 2. Very likely a question.

### Concepts

- **Shading variables** (all unit vectors): `l` towards the light, `v` towards the camera, `n` the surface normal.
- **Blinn–Phong**:

  `L = k_a I_a + Σ_lights [ k_d I max(0, n·l) + k_s I max(0, n·h)^p ]`, with `h = (v + l)/‖v + l‖`.

  - **Ambient** `k_a I_a`: constant fake for indirect light. Added **once**, not per light.
  - **Diffuse** (Lambert): `∝ cos` of the angle between `n` and `l`. Independent of the viewer: a matte surface scatters equally in all directions.
  - **Specular**: depends on the viewer. Bright when `h` is close to `n`, i.e. when `v` is near the mirror direction of `l`. The exponent `p` (shininess) controls highlight size: larger `p` gives a smaller, sharper highlight.
  - `max(0, ·)` removes light coming from behind the surface.
  - Multiple lights: **sum** the diffuse + specular terms.
- **Phong vs Blinn–Phong.** Phong uses `(r·v)^p` with the reflected light `r = 2(n·l)n − l`; Blinn–Phong uses the half vector `(n·h)^p`. Cheaper and behaves better at grazing angles.
- **Diffuse vs glossy vs mirror** (slide): diffuse spreads everywhere, glossy is a blurred lobe, mirror reflects in one direction.
- **Shadow rays.** From the hit point `p` cast a ray towards each light. If it hits something **before** reaching the light, that light contributes nothing (ambient still does).
- **Shadow acne and ε.** The computed `p` is slightly below the surface because of rounding, so the shadow ray immediately hits its own surface at `s ≈ 0`. Fix: accept hits only for `s ≥ ε`, or start from `p + ε n`.
- **Only hits before the light count.** With direction `L_pos − p` (not normalised), the light is at `s = 1`: blocked iff some hit has `ε ≤ s < 1`.

### Predicted exam question

A point `p = (0, 0, 0)` with normal `n = (0, 1, 0)` is lit by a point light at `(0, 4, 3)` with intensity `I = 1`. The camera is at `(0, 3, −4)`. Material: `k_a = 0.1`, `I_a = 1`, `k_d = 0.6`, `k_s = 0.4`, `p = 10`.
(a) Compute `l`, `v`, `h` and the final shading `L`.
(b) A sphere of radius 0.5 centred at `(0, 2, 1.5)` is added. Use a shadow ray to decide whether `p` is in shadow, and give the new `L`.
(c) Explain why shadow rays start an ε away from the surface.
(d) Why is the ambient term added only once?

### Worked solution

**(a)** `l = (0, 4, 3)/5 = (0, 0.8, 0.6)`. `v = (0, 3, −4)/5 = (0, 0.6, −0.8)`.
`v + l = (0, 1.4, −0.2)`, length `√2 = 1.414`, `h = (0, 0.990, −0.141)`.
`n·l = 0.8`. `n·h = 0.990`, `0.990^10 = 0.904`.
`L = 0.1 + 0.6·0.8 + 0.4·0.904 = 0.1 + 0.48 + 0.362 = 0.942`.

**(b)** Shadow ray `p + s D`, `D = (0, 4, 3)` (light at `s = 1`). With `c = (0, 2, 1.5)`:
`A = D·D = 25`, `B = 2 D·(p − c) = 2(4·(−2) + 3·(−1.5)) = −25`, `C = ‖p − c‖² − 0.25 = 4 + 2.25 − 0.25 = 6`.
`Δ = 625 − 600 = 25`, `s = (25 ± 5)/50 = 0.4 or 0.6`. `0.4` is in `[ε, 1)`, so the light is **blocked**. Only ambient remains: `L = 0.1`.

**(c)** Because of floating-point rounding the computed hit point sits slightly below the surface. A shadow ray from there hits the same surface at `s ≈ 0` and the point wrongly shadows itself (speckled "shadow acne"). Requiring `s ≥ ε` (or offsetting the origin by `ε n`) skips that self-hit.

**(d)** Ambient approximates indirect light bouncing around the whole scene; it does not belong to any single light. Adding it per light would make the scene brighter just because you added lights, even ones in shadow.

### Extra practice

**P5.1 (light behind).** Same point and material, second light at `(0, −2, 0)`. What does it contribute?

**P5.2 (shininess).** For `n·h = 0.9`, compute `(n·h)^p` for `p = 1, 10, 100`. What does that say about highlight size?

**P5.3 (viewer dependence).** Move the camera in Q5 but keep the light fixed. Which terms change? Which stay?

**P5.4 (Phong vs Blinn–Phong).** For `n = (0, 1, 0)` and `l = (0, 0.8, 0.6)`, compute the mirror direction `r`. If `v = r`, what are `r·v` and `n·h`?

**P5.5 (two lights).** Light 1 gives diffuse 0.3 and specular 0.1. Light 2 gives diffuse 0.2 and specular 0. Ambient is 0.1. What is `L`? What if light 2 is shadowed?

**P5.6 (concept).** Why is the shadow test "hit with `s < 1`" and not "any hit with `s > ε`"?

### Solutions

**P5.1.** `l = (0, −1, 0)`, `n·l = −1`, `max(0, −1) = 0`: no diffuse. Specular is also dropped (a light behind the surface cannot reflect off it). Contribution 0.

**P5.2.** `0.9, 0.349, 0.0000266`. Higher `p` drops off much faster as `h` moves away from `n`: smaller, sharper, shinier highlight.

**P5.3.** Only the specular term changes (`v`, hence `h`). Ambient and diffuse do not depend on `v`.

**P5.4.** `r = 2(n·l)n − l = 2(0.8)(0, 1, 0) − (0, 0.8, 0.6) = (0, 0.8, −0.6)`. With `v = r`, `r·v = 1` and `h = (v + l)/‖v + l‖ = (0, 1.6, 0)/1.6 = n`, so `n·h = 1`. Both models peak exactly at the mirror direction.

**P5.5.** `0.1 + (0.3 + 0.1) + (0.2 + 0) = 0.7`. If light 2 is shadowed: `0.1 + 0.4 = 0.5`. Ambient stays.

**P5.6.** An object **behind** the light (`s > 1`) does not block it. Only objects between the point and the light cast a shadow. (With a normalised direction the bound is `s < ‖L_pos − p‖` instead.)

---

## Q6. Viewing Pipeline and Perspective Projection [10] (predicted)

Recap slides: "Viewing transformation" (object → world → camera → canonical → screen), "Until now…" (using the last row of a matrix), and "Perspective projection" with the similar-triangles matrix.

### Concepts

- **Homogeneous coordinates.** Point `(x, y, 1)`, vector `(x, y, 0)`. A 3×3 matrix in 2D (4×4 in 3D) can then do translation too. Vectors ignore translation, which is correct.
- **Affine 2D matrix** `[a₁ b₁ c₁; a₂ b₂ c₂; 0 0 1]`. The last row `(0, 0, 1)` keeps `w = 1`.
- **Projective trick ("Until now…").** Put `(e, f, g)` in the last row. Then `w = ex + fy + g` and you divide by it: `(x', y') = ((a₁x + b₁y + c₁)/w, (a₂x + b₂y + c₂)/w)`. Points equal up to scale are the same: `(x, y, w) ~ (x/w, y/w, 1)`.
- **Perspective by similar triangles.** Image plane at distance `d`: `y_s / d = y / z`, so `y_s = d y / z`.
  As a matrix: `(y_s, 1)ᵀ ~ [d 0 0; 0 1 0] (y, z, 1)ᵀ = (d y, z)`, then divide by `z`.
- **The pipeline.**
  1. **Model** (object → world): place the object (scale, rotate, translate).
  2. **Camera** (world → camera): `M_cam = [u v w e]⁻¹`, which in rows is `[uᵀ −u·e; vᵀ −v·e; wᵀ −w·e; 0 0 0 1]`. The camera sits at the origin looking down `−z`.
  3. **Projection** (camera → canonical view volume `[−1, 1]³`): orthographic `M_orth`, or perspective `M_orth · P`.
  4. **Viewport** (canonical → screen): `x_screen = n_x (x + 1)/2 − 0.5`, same for `y`.
- **3D perspective matrix** (Marschner, near `n`, far `f`, both negative since we look down `−z`):
  `P = [n 0 0 0; 0 n 0 0; 0 0 n+f −fn; 0 0 1 0]`.
  After dividing by `w = z`: `x' = n x / z`, `y' = n y / z`, `z' = n + f − fn/z`. It keeps `z = n` and `z = f` fixed and keeps depth **order**, but is **not linear** in `z`.
- **Orthographic matrix** maps the box `[l, r] × [b, t] × [f, n]` to `[−1, 1]³`: scale by `2/(r − l)` etc., translate the centre to 0.
- **Composition order.** Rightmost matrix applies first. Rotate about a pivot `c`: `T(c) R T(−c)`.
- **Normals** transform with `(M⁻¹)ᵀ`, not `M` (the inverse transpose keeps them perpendicular to tangents under non-uniform scale).

### Predicted exam question

(a) Name the four transformations of the viewing pipeline and the space each one maps from and to.
(b) Derive the 2D perspective projection `y_s = d y / z` and write it as a matrix in homogeneous coordinates.
(c) Why can't perspective projection be written with an affine matrix (last row `0 0 1`)?
(d) With `n = −1`, `f = −10`, apply `P` to the point `(2, 1, −4)` and give the result after the homogeneous divide.

### Worked solution

**(a)** Model: object space → world space. Camera: world space → camera space (eye at origin, looking down `−z`). Projection: camera space → canonical view volume `[−1, 1]³`. Viewport: canonical volume → screen (pixel) space.

**(b)** The eye is at the origin, the image plane at distance `d`. A point at height `y`, depth `z` projects along the line to the eye. The two right triangles (eye, plane, `y_s`) and (eye, point, `y`) are similar, so `y_s / d = y / z`, giving `y_s = d y / z`.
Matrix: `[d 0 0; 0 1 0] (y, z, 1)ᵀ = (d y, z)ᵀ ~ (d y / z, 1)ᵀ`. The division happens in the homogeneous divide.

**(c)** An affine matrix only produces linear combinations `a y + b z + c`. Perspective needs a **division by `z`**, which no linear map can do. Putting `z` into the last (`w`) row and dividing by `w` afterwards is exactly what homogeneous coordinates allow.

**(d)** `P (2, 1, −4, 1)ᵀ = (n x, n y, (n + f) z − f n, z) = (−2, −1, (−11)(−4) − 10, −4) = (−2, −1, 34, −4)`.
Divide by `w = −4`: `(0.5, 0.25, −8.5)`.
Check: `x' = n x / z = (−1)(2)/(−4) = 0.5`. ✓ The depth `−8.5` is between `n = −1` and `f = −10`, but a point at `z = −4` lands at `−8.5`: depth is squeezed towards the far plane. Precision is concentrated near the near plane (this is why z-fighting gets worse far away, see Q7).

### Extra practice

**P6.1 (similar triangles numeric).** `d = 2`, point `(y, z) = (3, 6)`. Compute `y_s` directly and through the matrix.

**P6.2 (pivot rotation).** Rotate the point `(2, 1)` by 90° counter-clockwise about `c = (1, 1)`. Write the matrix product in order and compute it.

**P6.3 (normals).** Under `S = diag(2, 1)`, a line has tangent `(1, −1)` and normal `(1, 1)`. Transform both with `S`. Is the result still a normal? Fix it with `(S⁻¹)ᵀ`.

**P6.4 (points vs vectors).** Apply translation by `(5, 0)` to the point `(1, 2)` and to the vector `(1, 2)` in homogeneous form.

**P6.5 (camera matrix).** For the camera in P3.1 (`e = (3,0,0)`, `u = (0,0,−1)`, `v = (0,1,0)`, `w = (1,0,0)`), where does the world origin go in camera space?

**P6.6 (difference).** Orthographic vs perspective in the rasterization pipeline: what is the one extra matrix and the one extra operation?

**P6.7 (viewport).** `n_x = 100`. Where does canonical `x = −1, 0, 1` land on screen?

### Solutions

**P6.1.** `y_s = 2·3/6 = 1`. Matrix: `[2 0 0; 0 1 0](3, 6, 1)ᵀ = (6, 6)`, divide: `1`. ✓

**P6.2.** `T(c) R(90°) T(−c)`. `T(−c)`: `(2,1) → (1, 0)`. `R`: `(x, y) → (−y, x)`, `(1, 0) → (0, 1)`. `T(c)`: `(1, 2)`. Answer `(1, 2)`. (Rightmost first.)

**P6.3.** `S t = (2, −1)`, `S n = (2, 1)`. Dot `= 4 − 1 = 3 ≠ 0`: **not** perpendicular. `(S⁻¹)ᵀ = diag(0.5, 1)`, `n' = (0.5, 1)`. Dot with `(2, −1)`: `1 − 1 = 0`. ✓ (Then renormalise.)

**P6.4.** `[1 0 5; 0 1 0; 0 0 1]`: point `(1, 2, 1) → (6, 2, 1)`. Vector `(1, 2, 0) → (1, 2, 0)`. Vectors (directions, normals) are unaffected by translation.

**P6.5.** `p − e = (−3, 0, 0)`. Coordinates `(u·(p−e), v·(p−e), w·(p−e)) = (0, 0, −3)`. The origin is 3 units straight ahead on `−z`. ✓

**P6.6.** Extra matrix `P` (before `M_orth`), and the extra operation is the **homogeneous divide** by `w`.

**P6.7.** `x_s = 100(x + 1)/2 − 0.5`: `−1 → −0.5`, `0 → 49.5`, `1 → 99.5`. The canonical range covers pixels 0 to 99 edge to edge (pixel centres at integers here).

---

## Q7. Images, Compositing and Visibility [10] (predicted)

Recap: "Two major approaches" (ray tracing vs rasterization), Images, Pixel coordinates, RGB vs CMYK, Alpha compositing ("Ordering matters"), Rasterization pipeline, z-buffering, z-fighting.

### Concepts

- **Ray tracing vs rasterization.**
  - Ray tracing (per pixel / image order): `for each pixel: for each object`. Easy to parallelise but hard to map to hardware, expensive, extends directly to physical effects (shadows, reflection, refraction). Used for high-quality images.
  - Rasterization (per object / object order): `for each triangle: for each pixel it covers`. Easy to map to hardware, cannot model complex effects directly but approximates them. Used in interactive applications.
- **Image.** A grid of pixel colours (the framebuffer). Pixel centres at `+0.5`. Y may be flipped depending on the API.
- **RGB is additive** (light: R + G + B = white, R + G = yellow). **CMYK is subtractive** (ink absorbs light: C + M + Y ≈ black; K adds true black). `C = 1 − R`, `M = 1 − G`, `Y = 1 − B`. Common CMYK conversion: `K = min(C, M, Y)`, `C' = (C − K)/(1 − K)` etc. Calibration matters because devices differ.
- **Alpha compositing ("over").** `c = α c_new + (1 − α) c_old`. `α = 1` opaque, `α = 0` invisible. **Order matters.**
- **Rasterization pipeline.** Vertex shader (transform vertices, programmable) → primitive assembly → rasterization (find covered pixels → fragments, fixed) → fragment shader (colour each fragment, programmable) → blending / depth test (fixed) → RGBA image.
- **z-buffer.** Keep a depth per pixel, initialised to "far". A new fragment is written only if it is closer, then the depth is updated. Order independent for opaque objects, cheap, in all hardware. Transparency still needs sorting.
- **z-fighting.** The depth is quantised (limited bits). Two nearly coplanar surfaces can round to the same or alternating depth values, so the visible one flickers or stripes. Worse far away (perspective depth is non-linear, Q6). Fixes: push the near plane out (reduce `f/n`), more depth bits, polygon offset, don't model coplanar faces.

### Predicted exam question

(a) Three opaque fragments arrive at the same pixel in the order red `z = 0.7`, green `z = 0.3`, blue `z = 0.5` (smaller is closer). Trace the z-buffer and the colour buffer.
(b) Background blue `(0, 0, 1)`. Composite red `(1, 0, 0)` with `α = 0.5`, then green `(0, 1, 0)` with `α = 0.25`. Then do the opposite order. What does this show?
(c) How should a scene with opaque and transparent objects be drawn with a z-buffer?
(d) What is z-fighting and how can you reduce it?

### Worked solution

**(a)** Init depth `= ∞` (or 1). Red `0.7 < ∞`: write red, depth 0.7. Green `0.3 < 0.7`: write green, depth 0.3. Blue `0.5 > 0.3`: rejected. Final: **green**, depth 0.3. The result does not depend on the arrival order.

**(b)** Red over blue: `0.5(1,0,0) + 0.5(0,0,1) = (0.5, 0, 0.5)`. Green over that: `0.25(0,1,0) + 0.75(0.5,0,0.5) = (0.375, 0.25, 0.375)`.
Opposite: green over blue: `(0, 0.25, 0.75)`. Red over that: `0.5(1,0,0) + 0.5(0, 0.25, 0.75) = (0.5, 0.125, 0.375)`.
Different results: compositing is **not commutative**, so transparent surfaces must be drawn in a defined (depth) order.

**(c)** Draw all opaque objects first with depth test and depth write on. Then sort transparent objects **back to front** and draw them with depth test on (so they hide behind opaque objects) and blending on (usually depth write off).

**(d)** The depth buffer has a limited number of bits, so depths are quantised. Two surfaces very close together can get the same or randomly alternating values per pixel, producing stripes or flicker. Reduce by moving the near plane further out / reducing the far/near ratio (perspective depth precision is concentrated near the near plane), using more depth bits, using a polygon offset, or avoiding coplanar geometry.

### Extra practice

**P7.1 (quantisation).** An 8-bit depth buffer stores `floor(z · 255)` for `z ∈ [0, 1]`. Two surfaces are at `z = 0.5000` and `z = 0.5010`. What values are stored? What happens on screen?

**P7.2 (RGB ↔ CMY).** Convert RGB `(1, 0.5, 0)` (orange) to CMY. Convert CMY `(0.2, 0.4, 0.6)` to CMYK.

**P7.3 (additive mixing).** What colour is RGB `(1, 1, 0)`? What do you get if you print cyan ink over yellow ink?

**P7.4 (difference).** Explain the difference between ray tracing and rasterization in terms of loop order, and give one advantage of each.

**P7.5 (pipeline).** Which stages of the pipeline are programmable? What does each programmable stage take in and output?

**P7.6 (concept).** Why does the z-buffer make the result independent of draw order for opaque objects, but not for transparent ones?

### Solutions

**P7.1.** `0.5 · 255 = 127.5 → 127`; `0.501 · 255 = 127.755 → 127`. Same value: the depth test cannot tell them apart, and with tiny numerical differences per pixel the winner alternates: z-fighting stripes. Step size is `1/255 ≈ 0.0039`, bigger than the 0.001 gap.

**P7.2.** CMY `= 1 − RGB = (0, 0.5, 1)`, `K = 0`, CMYK `(0, 0.5, 1, 0)`. For `(0.2, 0.4, 0.6)`: `K = 0.2`, `C = 0/0.8 = 0`, `M = 0.2/0.8 = 0.25`, `Y = 0.4/0.8 = 0.5`: CMYK `(0, 0.25, 0.5, 0.2)`.

**P7.3.** `(1, 1, 0)` = red + green light = **yellow**. Cyan absorbs red, yellow absorbs blue, so only green is reflected: **green**.

**P7.4.** Ray tracing: for each pixel, for each object (image order). Physically based effects (shadows, reflections) come naturally. Rasterization: for each object, for each pixel it covers (object order). Maps well to GPU hardware, so it is fast enough for interactive use.

**P7.5.** Vertex shader: in per-vertex attributes + uniforms, out transformed position (clip coordinates) + varyings. Fragment shader: in interpolated varyings for one fragment, out its colour (and optionally depth). Rasterization and blending are fixed-function.

**P7.6.** The z-test with `min` depth is order independent: the closest fragment always wins whatever order they come. Transparency **blends** with whatever is already in the buffer, and blending is order dependent (P7 b), and a transparent surface drawn first may also block later surfaces behind it.

---

## Q8. Textures and Procedural Synthesis [10] (predicted)

Recap: Noise requirements, Perlin noise, Bump mapping, Displacement mapping, "What do you need?" (UV interpolation), "What is a good parametrization?", Harmonic mapping. Lectures 06, 13, 14.

### Concepts

- **Noise requirements.** Controllable appearance, compact, continuous, non-periodic, fast. Applied to 3D objects either by mapping onto the surface or as a 3D function (solid texture).
- **Perlin noise (2D).** Regular lattice with a random unit gradient `v(c)` at every corner.
  1. Find the 4 lattice corners `c₁…c₄` of the cell containing `p`.
  2. For each corner compute `v(cᵢ) · (p − cᵢ)`.
  3. Return the (bi)linear interpolation of the four dot products at `p`.
  The value at a lattice corner is always 0. Perlin's version smooths the interpolation weight with a fade curve `s(t) = 6t⁵ − 15t⁴ + 10t³` so the result is smooth across cells (the recap slide says "bilinear interpolation", so plain lerp is the safe exam answer; mention the fade for extra).
  **Octaves (fractal / turbulence):** `Σ noise(2ᵏ p)/2ᵏ` adds detail at finer scales.
- **Bump mapping.** Encode **normals** (or a height whose derivatives perturb the normal) instead of colours. The geometry is unchanged: cheap, but the **silhouette stays smooth** and there is no self-shadowing.
- **Displacement mapping.** Encode a **displacement** `h(u, v)` and actually move points: `p' = p + h(u, v) n`. Changes the silhouette and casts real shadows, but needs dense geometry (expensive).
- **UV mapping.** Each vertex stores `(u, v)`. Inside a triangle the UV is interpolated with barycentrics, then used to look up the texture; the texture value is itself interpolated (filtering) before shading.
- **Texture filtering** (13). Nearest: take the closest texel (blocky). Bilinear: lerp the 4 nearest texels. Minification uses mipmaps (pre-filtered smaller images) to avoid aliasing.
- **Perspective-correct interpolation** (12/13): interpolate `u/w`, `v/w`, `1/w` linearly on screen, then divide. Plain screen-space interpolation makes textures swim.
- **Good parametrization** (14): low geometric distortion (angles and areas preserved), bijectivity (no flipped or overlapping triangles), few cuts and charts (fewer seams).
- **Harmonic mapping.** Pin the mesh boundary to a convex shape (e.g. a circle) in UV space and solve the Laplace equation for the interior vertices (each vertex = weighted average of its neighbours). With a convex boundary and positive weights the result is bijective (Tutte), but distortion can be large.

### Predicted exam question

(a) List the steps of 2D Perlin noise.
(b) Compute the noise at `p = (0.25, 0.5)` in the cell `[0, 1]²` with gradients `v(0,0) = (1, 0)`, `v(1,0) = (0, 1)`, `v(0,1) = (−1, 0)`, `v(1,1) = (0, −1)`.
(c) What is the difference between bump mapping and displacement mapping? Give one advantage of each.
(d) What makes a good parametrization for texture mapping?

### Worked solution

**(a)** Find the 4 lattice corners around `p`. At each corner take the dot product of its random gradient with `p − cᵢ`. Bilinearly interpolate the four values at `p` (Perlin smooths the weights with a fade curve).

**(b)** Dot products:
- `c = (0,0)`: `p − c = (0.25, 0.5)`, `(1,0)·(0.25,0.5) = 0.25`
- `c = (1,0)`: `p − c = (−0.75, 0.5)`, `(0,1)·(−0.75,0.5) = 0.5`
- `c = (0,1)`: `p − c = (0.25, −0.5)`, `(−1,0)·(0.25,−0.5) = −0.25`
- `c = (1,1)`: `p − c = (−0.75, −0.5)`, `(0,−1)·(−0.75,−0.5) = 0.5`

Interpolate in x with `s_x = 0.25`: bottom `0.25 + 0.25(0.5 − 0.25) = 0.3125`; top `−0.25 + 0.25(0.5 − (−0.25)) = −0.0625`.
Interpolate in y with `s_y = 0.5`: `0.3125 + 0.5(−0.0625 − 0.3125) = 0.125`.
(With the fade curve: `s(0.25) = 0.1035`, `s(0.5) = 0.5`, giving bottom `0.2759`, top `−0.1724`, result `0.0518`.)

**(c)** Bump mapping stores normals (or a height used only to perturb the normal); the surface stays where it is. Advantage: cheap, works on coarse geometry. Displacement mapping stores a displacement and moves the surface (`p + h n`). Advantage: correct silhouettes and self-shadowing. (Bump: silhouette stays smooth. Displacement: needs many small triangles.)

**(d)** Low distortion (angles and areas preserved, so the texture is not stretched), bijectivity (no two surface points map to the same UV, no flipped triangles), and few cuts / charts (fewer visible seams). It depends on the application: these goals conflict (more cuts allow less distortion).

### Extra practice

**P8.1 (Perlin property).** Show the Perlin value at any lattice corner is 0. Why is that a drawback, and how do octaves help?

**P8.2 (UV interpolation).** A triangle has UVs `(0, 0)`, `(1, 0)`, `(0, 1)` at `a, b, c`. A point has barycentrics `(0.5, 0.25, 0.25)`. Give its UV. On a 4×4 texture, which texel does nearest-neighbour pick (texel centres at `(i + 0.5)/4`)?

**P8.3 (bilinear filtering).** Four neighbouring texels: `T₀₀ = 10`, `T₁₀ = 20`, `T₀₁ = 30`, `T₁₁ = 40`. The sample point is at fraction `(0.25, 0.5)` between them. Compute the bilinear result.

**P8.4 (difference).** Procedural texture (Perlin) vs stored image texture: two advantages of each.

**P8.5 (mipmaps).** What problem do mipmaps solve? Is it magnification or minification?

**P8.6 (harmonic).** Describe harmonic mapping in three steps. What does it guarantee and what does it not?

**P8.7 (perspective-correct).** Why does linear interpolation of UV in screen space look wrong under perspective, and what is interpolated instead?

### Solutions

**P8.1.** At `p = cᵢ`, `p − cᵢ = 0` so that corner's dot product is 0, and the interpolation weights put all the weight on that corner: the value is 0. So the noise is 0 on a regular grid, a visible pattern at that scale. Summing octaves at different frequencies (`2ᵏ`) puts zeros at different places and hides the grid.

**P8.2.** `UV = 0.5(0,0) + 0.25(1,0) + 0.25(0,1) = (0.25, 0.25)`. In texels `0.25 · 4 = 1.0`, which sits on the boundary between texels 0 and 1 (centres at 0.5 and 1.5): equal distance, so nearest-neighbour picks by its rounding rule (usually texel `(1, 1)` with `floor(u · W)`). That boundary ambiguity is one reason to use bilinear filtering.

**P8.3.** x-lerp at `0.25`: bottom `10 + 0.25·10 = 12.5`, top `30 + 0.25·10 = 32.5`. y-lerp at `0.5`: `22.5`.

**P8.4.** Procedural: tiny storage, infinite resolution / no tiling or seams, works as a 3D solid texture. Stored: any artist-made content (photos, painted detail), cheap lookup with hardware filtering and mipmaps.

**P8.5.** Minification: many texels fall into one pixel, so point sampling aliases (shimmering, moiré). Mipmaps store pre-averaged half-size images; pick the level whose texel size matches the pixel footprint.

**P8.6.** 1) Cut the mesh to a disk and map its boundary to a convex polygon / circle. 2) For each interior vertex require it to be the (weighted) average of its neighbours (Laplace equation). 3) Solve the linear system for the interior UVs. Guarantees a bijective (fold-free) map for convex boundary + positive weights. Does not guarantee low distortion: areas near the boundary can be stretched a lot.

**P8.7.** Perspective divide makes screen position a non-linear function of depth, so equal steps in screen space are not equal steps on the surface. Interpolate `u/w, v/w` and `1/w` linearly in screen space (they are linear there), then divide per pixel: `u = (u/w)/(1/w)`.

---

## Backup topics (could replace one of Q4 to Q8)

### B1. Spatial data structures / BVH (07 Spatial, A4)

**Concepts.** Testing every object is `O(n)` per ray. Two ideas (recap): **index space** (grids, k-d trees, octrees, BSP) or **sort/group the primitives** (bounding volume hierarchy, which implicitly partitions space). A BVH node stores an AABB around its children; traverse a ray only into children whose box it hits; keep the closest `t`. **Slab test**: for each axis `t₁ = (min − e)/d`, `t₂ = (max − e)/d`, sort so `t₁ ≤ t₂`; `t_enter = max of the t₁`, `t_exit = min of the t₂`; hit iff `t_enter ≤ t_exit` and `t_exit ≥ 0`.

**Practice B1.1.** 2D box `[1, 3] × [1, 2]`, ray `e = (0, 0)`. (a) `d = (1, 1)`. (b) `d = (1, 0.2)`.
**Solution.** (a) x: `[1, 3]`, y: `[1, 2]`, enter `max(1,1) = 1`, exit `min(3,2) = 2`, `1 ≤ 2`: **hit**, entering at `t = 1`. (b) x: `[1, 3]`, y: `[1/0.2, 2/0.2] = [5, 10]`, enter 5 > exit 3: **miss**.

**Practice B1.2.** Spatial index vs BVH: one difference. **Solution.** A spatial index splits **space**, so an object can fall into several cells (stored more than once) but cells never overlap. A BVH splits the **objects**, so each object is stored once but boxes of sibling nodes can overlap and the ray may need to check both.

**Practice B1.3.** Why must a BVH traversal not stop at the first box hit? **Solution.** Boxes overlap and a box hit does not mean a primitive hit; a nearer primitive can live in another box. Keep the current closest `t` and skip boxes whose `t_enter` is already farther.

### B2. Point in polygon (A1)

**Concept.** Cast a ray from the point in any direction (e.g. `+x`) and count edge crossings: odd = inside, even = outside (Jordan curve theorem). Handle vertices on the ray consistently (e.g. count an edge only if one endpoint is strictly above and the other at-or-below).
**Practice.** Square `(0,0), (2,0), (2,2), (0,2)`. Points `(1, 1)` and `(3, 1)`.
**Solution.** `(1, 1)`, ray to `+x`: crosses the edge `x = 2` once, odd: **inside**. `(3, 1)`: no crossings: **outside**.

### B3. 2D transformations (08)

See P6.2 to P6.4. Also know: rotation `[cos −sin; sin cos]` (derive by rotating `(1, 0)` and `(0, 1)`: columns are the images of the basis vectors), uniform vs non-uniform scale, shear `[1 k; 0 1]`, rotation matrices are orthogonal (`Rᵀ = R⁻¹`, det 1).

---

## Last-day checklist (one line each, say it out loud)

- Ray `e + t d`, substitute into `f = 0`, quadratic, smallest `t ≥ ε`, normal = gradient.
- Implicit = test points, explicit = list points; CSG min / max / max(f_A, −f_B).
- `w = −g/‖g‖`, `u = t × w` normalised, `v = w × u`; `h = f tan(θ/2)`, `a = h n_x/n_y`, `+0.5` for pixel centres.
- Ortho: origin moves, direction `−w`. Perspective: origin `e`, direction `x_s u + y_s v − f w`.
- Barycentrics = area ratios, all in `[0, 1]` = inside, linear, interpolate anything.
- `L = k_a I_a + Σ k_d I max(0, n·l) + k_s I max(0, n·h)^p`, ambient once, `h = (v + l)/‖v + l‖`.
- Shadow ray from `p` towards the light, start at `ε`, blocked only if `s < 1`.
- Model → camera → projection → viewport. `y_s = d y / z`, divide by `w`, depth non-linear.
- z-buffer: keep the closest; z-fighting = quantised depth; transparency: opaque first, then back to front.
- `c = α c_new + (1 − α) c_old`, order matters. RGB additive, CMYK subtractive.
- Perlin: corner gradients, dot with `p − c`, bilinear (fade) interpolate. Bump = normals only, displacement = moves geometry.
- Good UV: low distortion, bijective, few cuts. Harmonic: boundary on circle, interior = average of neighbours.
