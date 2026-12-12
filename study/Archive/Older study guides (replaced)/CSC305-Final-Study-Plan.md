# CSC 305 final study plan

## Start here

1. Open [02 - Basic Linear Algebra Study Guide.pptx](<02 - Basic Linear Algebra Study Guide.pptx>), **slides 5–14**. Learn what a vector is, how a dot product measures alignment, and how a cross product gives you a vector perpendicular to a surface.
2. Do **Drill 1** in [Final Practice](CSC305-Final-Practice.md) with the answer covered. Draw the triangle and its normal. Explain what happens when you swap two vertices.

## Study in this order

Use the [combined PowerPoint](CSC305-Final-Study-Guide.pptx) and [Final Practice](CSC305-Final-Practice.md) for all six blocks. The slide numbers below are for the combined PowerPoint.

| Order | Study | Do on paper |
| --- | --- | --- |
| **1. Foundations and images** | **8–15.** Vectors, normals, pixels, RGB and alpha. After the warm-up, start the images section at slide 13. | **Drills 1–2.** Find a normal and blend red over blue. For extra geometry, use [A1](../Assignment_1/README.md) to review the even–odd crossing rule. |
| **2. Ray tracing** | **16–33.** Camera rays, nearest hits, shading, field of view, shadows, reflections and path tracing. | **Drills 3–4.** Trace one [A2](../Assignment_2/README.md) or [A3](../Assignment_3/README.md) pixel from the eye to a hit and its shaded colour. Use the focused deck for the sphere, shading and recursion. |
| **3. Procedural geometry and meshes** | **34–49.** Perlin noise, implicit surfaces, meshes and bounding volume hierarchies (BVHs). | **Drills 5–6.** Work a noise blend and trace an [A4](../Assignment_4/README.md) closest-hit search. Use the focused deck for the AABB tree. |
| **4. Transforms and rasterization** | **50–69.** Coordinate spaces, projection, triangle coverage, interpolation, depth and shading. | **Drills 7–9.** Follow one [A5](../Assignment_5/README.md) triangle to the screen and decide which fragment wins the depth test. |
| **5. Textures and UVs** | **70–84.** Texture filtering, mipmaps, seams and mesh parametrization. | **Drills 10–12.** Explain how a mesh gets UVs and how the renderer uses them to sample a texture. |
| **6. Mixed mock** | Do the **six-question mock** in Final Practice. For extra questions, use slides **85–92**. | Keep the supplied equations visible and cover the answers. Mark the first step you missed and redo it. |

**How to practise for this exam.** Write short answers. Explain an algorithm in order, compare two techniques on the same criterion, or apply a supplied equation and explain the result. Use a labelled sketch when it helps. The instructor will supply any nontrivial equations needed. See the [exam format note](<Final exam format.md>).

## November 26 walkthrough priorities

Use the [focused ray-tracing PowerPoint](CSC305-L05-L07-Ray-Tracing-Review.pptx) for these four topics. The [worked notes](CSC305-Ray-Tracing-Study-Notes.md) show the calculations. Try one question from each topic before the November 30 review, if time allows.

| Topic | Focused slides | What to practise |
| --- | --- | --- |
| Ray–sphere intersection (A2/A3) | **3–14** | Choose the closest allowed root and find the normal. Worked A, question **1**. |
| AABB tree (A4) | **15–25** | Use a box test to decide which branches to search for the closest triangle. Worked D–F, question **3**. |
| Shading and shadows (A2/A3) | **26–35** | Explain the lighting terms and check whether a blocker is between the surface and the light. Worked G, question **7**. |
| `shoot_ray()` recursion (A3) | **36–48** | Trace when the bounces stop and how reflected colour returns to the first hit. Worked H–J, question **9**. |

## Which decks to skip on the first pass

- [03 - C++ Study Guide.pptx](<03 - C++ Study Guide.pptx>) is assignment background. Open it if C++ or mesh data structures are getting in the way of understanding an exercise.
- [computer-graphics-final-exam-study.pptx](computer-graphics-final-exam-study.pptx) is the older, mostly ray-tracing deck. The combined and focused decks cover the same core topics.
- Open the remaining individual lecture decks when you need more practice on a specific topic.

| If you get stuck on… | Open this individual PowerPoint |
| --- | --- |
| Vectors or pixels | [02 Linear Algebra](<02 - Basic Linear Algebra Study Guide.pptx>) or [01 and 04 Introduction and Images](<01 and 04 - Introduction and Images Study Guide.pptx>). |
| Rays, noise or trees | [05 Ray Tracing](<05 - Ray Tracing Study Guide.pptx>), [06 Procedural Synthesis](<06 - Procedural Synthesis Study Guide.pptx>) or [07 Spatial Data Structures](<07 - Spatial Data Structures Study Guide.pptx>). |
| Matrices, cameras or triangles | [08 2D Transformations](<08 - 2D Transformations Study Guide.pptx>), [09 Viewing Transformations](<09 - Viewing Transformations Study Guide.pptx>), [10 Rasterization Theory](<10 - Rasterization Theory Study Guide.pptx>), [11 Rasterization Implementation](<11 - Rasterization Implementation Study Guide.pptx>) or [12 Perspective Projection](<12 - Perspective Projection Study Guide.pptx>). |
| Textures or UVs | [13 Texture Mapping](<13 - Texture Mapping Study Guide.pptx>) or [14 Parametrization](<14 - Parametrization Study Guide.pptx>). |

For more practice, use the study sets for [12 Perspective Projection](<12 - Perspective Projection Study Set.md>), [13 Texture Mapping](<13 - Texture Mapping Study Set.md>) and [14 Parametrization](<14 - Parametrization Study Set.md>). For a lecture explanation, use the course slides or the recordings under **Brightspace → Content**.
