# CSC 305 · Ray tracing assignment review

A camera ray asks **what is the first surface I hit, and what colour comes back from it?** Ray–sphere intersection finds a candidate surface. An AABB tree makes the search for a mesh hit faster. Shading computes the light at the selected point. A reflected ray asks the same question again from that point, with one fewer bounce available.

This is a companion to [CSC305-L05-L07-Ray-Tracing-Review.pptx](CSC305-L05-L07-Ray-Tracing-Review.pptx) and the [final study plan](CSC305-Final-Study-Plan.md). It is based on the instructor’s review announcement, earlier lecture slides and Assignments 2–4. The planned walkthrough slides were unavailable, so these are independent teaching examples. The course’s stated format is short explanation and reasoning, with needed nontrivial equations supplied. Keep the equation visible and practise explaining what every decision means. [Final exam format](<Final exam format.md>)

## 1 · Before the sphere, understand the ray

A **point** is a location. A **vector** is a displacement. To get the arrow from point A to point B, subtract `B − A`. A **normal** is an arrow perpendicular to a surface. Lighting usually uses unit normals, whose length is 1.

| Symbol | Meaning | What to draw |
| --- | --- | --- |
| $O$ | Ray origin, the starting point | A labelled dot at the camera or surface |
| $D$ | Ray direction, a nonzero vector | An arrow extending away from the origin |
| $t$ | Scalar parameter that controls progress along the ray | Marks along the arrow, increasing as you go forward |
| $P(t)=O+tD$ | A point on the ray | Put $P(0)$ at $O$, then mark $P(1)$ and $P(2)$ |
| $C,r$ | Sphere centre and positive radius | A dot and a radius from it to the surface |
| $N$ | Outward unit normal at a hit $P$ | An arrow from the centre through $P$, based at $P$ |

Take $O=(0,0,0)$ and $D=(0,0,-2)$. Then $P(1)=(0,0,-2)$ and $P(2)=(0,0,-4)$. If $t=2$, the point is **4 world units** away because $\lVert D\rVert=2$. In general, a forward ray has distance $t\lVert D\rVert$. The parameter itself equals distance when $D$ is unit length. You can compare hit parameters along the **same ray** even when its direction is not unit length.

The dot product multiplies matching coordinates and adds them. For a dot product of two unit vectors, $a\cdot b=\cos\theta$. It is positive for an acute angle, zero at $90^\circ$, and negative for an obtuse angle. For any vector $v$, $v\cdot v=\lVert v\rVert^2$. These two uses of the dot product help with both intersection and shading. [Lecture 02, pp. 6–13](<../slides/02 - Basic Linear Algebra.pdf>) · [Lecture 05, pp. 9–23](<../slides/05 - Ray Tracing.pdf>)

## 2 · Ray–sphere intersection from first principles

### Why a quadratic appears

A point is **on the sphere** when its distance from $C$ is $r$. Square both sides and substitute the ray point. Let $m=O-C$, the vector **from the centre to the origin**.

$$
\lVert P-C\rVert^2 = r^2
\quad\Longrightarrow\quad
(m+tD)\cdot(m+tD)=r^2
$$

Distribute the dot product. The two mixed terms are equal because $D\cdot m=m\cdot D$.

$$
(D\cdot D)t^2 + 2(D\cdot m)t +(m\cdot m-r^2)=0
$$

With $a=D\cdot D$, $b=2D\cdot m$, and $c=m\cdot m-r^2$, use $\Delta=b^2-4ac$ and $t=(-b\pm\sqrt{\Delta})/(2a)$. Here lowercase $c$ is a scalar coefficient and uppercase $C$ is the centre.

| What you find | Geometric meaning | What the ray test does |
| --- | --- | --- |
| $\Delta<0$ | The supporting line misses the sphere | Return a miss |
| $\Delta=0$ | The line just touches the sphere | Accept the repeated root if it is in the ray interval |
| $\Delta>0$ | The line crosses the sphere twice | Keep the smallest root in the ray interval |
| Both roots are behind the origin | The line crosses, but the forward ray does not | Return a miss |
| One negative root and one positive root | Origin is inside the sphere | Keep the positive exit root |
| $t=0$ | Origin lies on the surface | A3 accepts $t\ge0$ in its primitive test. A secondary ray uses an origin offset or a positive minimum to avoid reporting the same surface immediately. |

### Worked A · The non-unit ray

Let $O=(0,0,0)$, $D=(0,0,-2)$, $C=(0,0,-5)$, and $r=1$.

1. $m=O-C=(0,0,5)$.
2. $a=4$, $b=2(-2)(5)=-20$, and $c=25-1=24$.
3. $\Delta=400-4(4)(24)=16$.
4. $t_1=(20-4)/8=2$ and $t_2=(20+4)/8=3$. Both are forward. Choose $t=2$.
5. $P=O+2D=(0,0,-4)$. Then $N=(P-C)/r=(0,0,1)$.
6. Check that $P$ is 1 unit from the centre and 4 units from the origin. The second root gives $(0,0,-6)$, the far side.

If you change only the direction to $D=(0,0,-1)$, the roots become 4 and 6. The hit points and outward normals stay the same. Changing the scale of a direction changes the units along the ray.

### Worked B · Inside, tangent, miss, and behind

Use the sphere centred at $(0,0,-5)$ with radius 1.

| Case | Origin and direction | Reasoning |
| --- | --- | --- |
| Start inside | $O=C$, $D=(2,0,0)$ | $a=4,b=0,c=-1$. $4t^2-1=0$ gives $t=\pm0.5$. The ray exits at $(1,0,-5)$ with $N=(1,0,0)$. |
| Tangent | $O=(1,0,0)$, $D=(0,0,-1)$ | $a=1,b=-10,c=25$. $\Delta=0$ and $t=5$. At $(1,0,-5)$ the radius is perpendicular to the ray. |
| Miss | $O=(2,0,0)$, $D=(0,0,-1)$ | $a=1,b=-10,c=28$. $\Delta=-12$ means no real root. |
| Sphere behind | $O=(0,0,0)$, $D=(0,0,1)$ | $a=1,b=10,c=24$. Roots are $-6$ and $-4$. Both are outside the forward interval. |

### Worked C · An off-axis sphere and its normal

Let $O=(0,0,0)$, $D=(0,0,-1)$, $C=(1,0,-5)$, and $r=\sqrt{2}$. Then $m=(-1,0,5)$, $a=1$, $b=-10$, $c=1+25-2=24$, and $\Delta=4$. The near root is 4. At $P=(0,0,-4)$, the centre-to-hit vector is $(-1,0,1)$, so $N=(-1,0,1)/\sqrt2$. The direction $\operatorname{normalize}(P)$ would be $(0,0,-1)$, which would give the wrong lighting. The radius always begins at the **sphere centre**.

**Exam-length answer.** Substitute the ray into the sphere equation and solve the resulting quadratic. Reject roots outside the allowed interval. Use the smallest remaining parameter to obtain the hit point, and normalize the centre-to-hit vector to obtain the outward normal. If no valid root remains, return a miss.

In A2 this replaces the simple starter intersection. In A3, `ray_sphere_intersection` returns a parameter or a miss sentinel and writes $P$ and $N$ for a valid hit. `find_nearest_object` then compares hits across the scene. [Lecture 05, pp. 16–36, 47–48](<../slides/05 - Ray Tracing.pdf>) · [Assignment 2, Ex. 1](../Assignment_2/README.md) · [Assignment 3, Ex. 0](../Assignment_3/README.md)

## 3 · AABB trees in Assignment 4

### A box is a cheap promise about its contents

An **axis-aligned bounding box** is described by a minimum and maximum on each coordinate axis. For a triangle, take these extrema across its three vertices. A **BVH** is a tree that organizes groups of primitives by bounding volumes. A4 uses AABBs throughout. Each leaf represents one triangle. Each internal box encloses both child boxes. Child boxes can overlap because the tree groups triangles, even if their bounds extend across the split.

A box **miss** rules out the entire subtree. A box **hit** only says that an actual triangle hit is possible. At a leaf, run the real triangle test. The nearest answer is the smallest valid triangle parameter. A4’s `find_nearest_object` returns a boolean and fills the closest point and normal, while A3’s version returns an object index or a miss sentinel.

### Worked D · Build a tree from four triangles

Let $T(x,y)$ have vertices $(x,y,0)$, $(x+2,y,0)$ and $(x,y+2,0)$. Its centroid is the average of its vertices, $(x+2/3,y+2/3,0)$.

| Triangle | Base $(x,y)$ | Centroid $(x,y)$ | Leaf box in the $xy$ plane |
| --- | --- | --- | --- |
| A | $(0,0)$ | $(2/3,2/3)$ | $[0,2]\times[0,2]$ |
| B | $(3,1)$ | $(11/3,5/3)$ | $[3,5]\times[1,3]$ |
| C | $(7,0)$ | $(23/3,2/3)$ | $[7,9]\times[0,2]$ |
| D | $(10,1)$ | $(32/3,5/3)$ | $[10,12]\times[1,3]$ |

1. The centroid spread is 10 along $x$, 1 along $y$, and 0 along $z$. Sort on $x$ and split into $(A,B)$ and $(C,D)$.
2. Recurse on each group until there is one triangle at each leaf.
3. Merge A and B to get $[0,5]\times[0,3]$, and C and D to get $[7,12]\times[0,3]$. The root is $[0,12]\times[0,3]$. Every box has $z$ bounds $[0,0]$.
4. Send the ray from $(0.5,0.5,3)$ in direction $(0,0,-1)$. It reaches the root, the left box and leaf A. The other boxes fail the constant-$x$ check. At $t=3$, the hit is $(0.5,0.5,0)$, inside A since the edge fractions are $0.25,0.25$ and sum to at most 1.
5. Change the origin to $(1.75,1.75,3)$. The ray still reaches leaf A’s box, but the fractions are $0.875,0.875$. Their sum exceeds 1, so the actual triangle misses.

The **centroid box** helps choose the split axis. The **geometry box** stores full triangle bounds and lets you safely reject rays. A4 splits a sorted group of odd size with one more item on the left. Equal centroid coordinates can affect which valid grouping is chosen without changing the containment requirement.

### The slab test asks when all coordinates are in range

A slab is the region between two parallel planes, such as $x_{\min}\le x\le x_{\max}$. For each nonzero direction component, solve the two boundary times on that axis and sort them:

$$
t_0=\frac{\mathrm{min}-O_i}{D_i},\qquad
t_1=\frac{\mathrm{max}-O_i}{D_i}.
$$

The ray must be inside **every** slab at the same time. Start with the forward interval $[0,\infty)$. Intersect it with the axis intervals by keeping the largest entry and smallest exit. If entry exceeds exit, there is no overlap. If $D_i=0$, that coordinate stays at $O_i$. A parallel axis outside the slab immediately rejects the ray. One inside imposes no time restriction. Entry equal to exit counts as contact in A4.

### Worked E · Negative directions, parallel axes, and disjoint intervals

Take the box $[1,4]\times[1,3]\times[-1,1]$. Shoot from $O=(5,0,0)$ in direction $D=(-2,1,0)$.

- **x-axis:** times are $(1-5)/(-2)=2$ and $(4-5)/(-2)=0.5$. Sort to get $[0.5,2]$.
- **y-axis:** times are 1 and 3, giving $[1,3]$.
- **z-axis:** $D_z=0$ and $O_z=0\in[-1,1]$, so this axis adds no restriction.
- **Combined:** $[0,\infty)\cap[0.5,2]\cap[1,3]=[1,2]$. The ray enters at $(3,1,0)$ and exits at $(1,2,0)$.
- Move the origin to $(5,0,2)$ and keep its direction. It now stays at $z=2$ and always misses.
- Keep the original ray but move the y slab to $[3,4]$. The x and y intervals are individually nonempty and disjoint, so the ray misses the box.

### Worked F · Why the first box hit can lose

A ray enters box A at $t=1$ and box B at $t=3$. The first triangle tested lies in A and hits at $t=6$. B remains viable because it starts at 3, before the best known hit at 6. If a triangle in B hits at $t=4$, it wins. A separate box entering at $t=7$ cannot beat the known hit at 4. That last comparison is an optional pruning improvement when traversal knows the entry time. A4’s checked stack implementation uses a boolean box test and checks all surviving branches, updating the best triangle hit. It does not require visiting the nearest box first. The tree can make the search much cheaper, but highly overlapping boxes can still leave many triangles to test.

**Exam-length answer.** Build leaves from actual triangle bounds, split triangle groups by the longest centroid axis, and merge child boxes at internal nodes. During traversal, a ray missing a node’s box misses every triangle below it. If the box hits, search its children or test its leaf triangle. Maintain the best valid triangle hit. [Lecture 07, pp. 102–112, 128–137](<../slides/07 - Spatial Data Structures.pdf>) · [Assignment 4, Ex. 1–2](../Assignment_4/README.md)

## 4 · Shading in Assignments 2 and 3

### Four arrows at the hit point

| Symbol | Direction |
| --- | --- |
| $N$ | Surface normal pointing outward |
| $L$ | From the hit point toward the light |
| $V$ | From the hit point back toward the current ray’s origin. For a unit ray, $V=-D$. |
| $H$ | The normalized sum $\operatorname{normalize}(L+V)$, halfway between unit $L$ and $V$ when their sum is nonzero |

Draw all the arrows from the same point. The ray arrow as it arrives is $D$, so the viewing direction for **that call** points the other way. A reflected call has a new ray, so its viewer direction is relative to that ray as well.

| Term | What it means | Depends on |
| --- | --- | --- |
| Ambient | An approximate baseline representing unmodelled lighting | Ambient illumination and material coefficient |
| Diffuse | Matte light is stronger when the light faces the surface | $\max(0,N\cdot L)$, independent of where the viewer is |
| Blinn–Phong specular | A highlight from a light source when the normal lines up with the halfway direction | $[\max(0,N\cdot H)]^s$, with exponent $s$ controlling width |
| Recursive mirror | Colour carried back from visible scene geometry along a reflection ray | The scene along the reflected ray, the material reflection weight and the bounce budget |

A3’s direct lighting combines diffuse and specular per light, multiplies each RGB channel with its corresponding light channel, and divides by squared distance. The unit vector $L$ gives the angle. The **unnormalized** light offset gives the actual distance. Add ambient once. A blocked point light gives no diffuse or specular contribution from that light. For a physically sensible one-sided example, a back-facing light contributes no direct light. The A3 code as supplied in this workspace clamps the diffuse and Blinn–Phong terms separately. On an exam, apply the visibility and back-face rules given in the prompt. If $L+V=0$, the halfway vector is undefined, so do not normalize zero.

### Worked G · Full lighting at one visible point

Work in one colour channel. Let $N=(0,0,1)$, $L=(0.6,0,0.8)$, $V=(-0.6,0,0.8)$, $k_a=0.2$, $I_a=0.1$, $k_d=0.6$, $k_s=0.3$, and $s=8$. Let the visible point light have intensity 4 and distance 2. Use

$$
I_{\mathrm{out}}=k_a I_a + \frac{I_{\mathrm{light}}}{d^2}
\left(k_d\max(0,N\cdot L)+k_s[\max(0,N\cdot H)]^s\right).
$$

1. $H=\operatorname{normalize}(0,0,1.6)=(0,0,1)$.
2. Ambient is $0.2\times0.1=0.02$. Diffuse is $0.6\times0.8=0.48$.
3. Specular is $0.3\times1^8=0.30$.
4. The light factor is $4/2^2=1$, so the total is **0.80**.
5. Move only the camera so $V=L$. Now $H=L$. Diffuse stays 0.48. Specular becomes $0.3(0.8^8)=0.050331648$. The total is approximately **0.55033**.
6. If a blocker lies between the surface and this only point light, the direct terms are skipped. With no mirror term, ambient **0.02** remains.

**RGB check.** For a diffuse-only light, let the material be $(0.8,0.2,0.1)$, light colour $(4,2,1)$, distance 2, and $N\cdot L=0.5$. First multiply the material by 0.5. Then multiply channel by channel with the light colour and divide by 4. The result is **$(0.4,0.05,0.0125)$**. Doubling the light distance with the direction fixed quarters all three channels of this direct term.

**Shadow interval check.** A shadow ray runs from the surface toward the light. A hit 2 units away blocks a light 5 units away. A hit 7 units away is beyond it. If you use the unit direction, compare $t$ with distance to the light. If you use the full light offset as the direction, the light lies at $t=1$. Stay in one parameterization. Offset the origin slightly or use a positive lower bound to avoid re-hitting the originating surface. [Lecture 05, pp. 49–68](<../slides/05 - Ray Tracing.pdf>) · [Lecture 07, pp. 11–12](<../slides/07 - Spatial Data Structures.pdf>) · [A2 shading](../Assignment_2/README.md) · [A3 shadow rays](../Assignment_3/README.md)

## 5 · What `shoot_ray()` recursion does

Think of `shoot_ray(O,D,b)` as a function that answers **“Along this ray, what colour is visible?”** Here $b$ is the number of further mirror bounces allowed. The input is a ray and the budget. The code calls the nearest-hit routine, then returns a colour. Shadow rays answer a visibility question and never recursively shade a blocker.

| Order | Decision |
| --- | --- |
| 1 | Find the nearest valid scene hit. On a miss, return the background. A3’s implementation returns transparent black. |
| 2 | At a hit, compute ambient and direct light. Check each point light with a shadow ray, then add its diffuse and specular terms if visible. |
| 3 | If $b>0$ and the mirror term is being traced, form the reflected direction, offset the start from $P$, and call `shoot_ray` with $b-1$. |
| 4 | When the child returns, multiply its RGB by the surface’s reflection weight, add it to the local colour, and return to the caller. |
| 5 | At $b=0$, a hit still receives local shading. It cannot launch another reflection. Optional A3 refraction also uses the decreasing bounce budget. |

### Worked H · Reflection reverses the normal component

Use the normal $N=(0,1)$ and incoming unit direction $D=(0.6,-0.8)$ over a horizontal floor. The projection of $D$ onto $N$ is $(D\cdot N)N=(0,-0.8)$. Subtracting twice that component gives $R=D-2(D\cdot N)N=(0.6,0.8)$. The tangential component remains $0.6$. The normal component flips from $-0.8$ to $0.8$, so the angles to the normal line have the same magnitude. The handout’s version $R=2N(N\cdot V)-V$ gives the same result after you use $V=-D$.

### Worked I · Trace the calls down, then the colours back up

Use a single channel and assume each ray hits the next named surface. The root starts with two further bounces.

| Call | Budget | Local colour | Reflection weight | Returned colour |
| --- | --- | --- | --- | --- |
| A | 2 | 0.10 | 0.50 | $0.10+0.50(0.30)=0.25$ |
| B | 1 | 0.20 | 0.25 | $0.20+0.25(0.40)=0.30$ |
| C | 0 | 0.40 | Unused | $0.40$ |

During descent, call A finds A and asks B for its colour. B asks C. During return, C gives its local 0.40 to B, then B gives 0.30 to A. The result for the original ray is 0.25. Equivalently it is $0.10 + 0.50(0.20)+0.50(0.25)(0.40)$. The deepest contribution passes through two material weights. If the ray from B misses and background is black, B returns 0.20 and A returns 0.20. If the first call begins with zero budget, it returns 0.10 after local shading.

### Worked J · One complete pixel

One primary ray has $O=(0,0,0)$ and $D=(0,0,-1)$. Its nearest object is the sphere with $C=(0,0,-5)$ and $r=1$. Another reflector test target is behind the camera on positive $z$, so it cannot be the primary hit.

1. The sphere roots are 4 and 6. At the near root, $P=(0,0,-4)$ and $N=(0,0,1)$.
2. A light at $(0,0,-2)$ is 2 units away, in direction $L=(0,0,1)$. The shadow ray finds no blocker before the light. $V=(0,0,1)$ and $H=N$.
3. In one channel use ambient 0.05, diffuse coefficient 0.40, specular coefficient 0.10, light intensity 2, and exponent 8. Both angular factors are 1. Local colour is $0.05+(0.40+0.10)(2/4)=0.30$.
4. Reflect $D$ around $N$ to get $R=(0,0,1)$. Start the reflected ray just outside the sphere. With one bounce available, the next call receives budget zero. Suppose its hit has local colour 0.60, and the primary surface’s reflection weight is 0.50.
5. The original ray returns **$0.30+0.50(0.60)=0.60$**. If the light is blocked while the reflected return remains 0.60, the original ray returns **0.35**. If the reflection misses and background is black, the reflection term vanishes.

If a scene includes meshes, its nearest-hit query can use the AABB tree for mesh candidates and still compare sphere hits when spheres are separate primitives. The tree changes the search work while the underlying geometry and shading rules stay the same. [Lecture 05, pp. 68–72](<../slides/05 - Ray Tracing.pdf>) · [Lecture 07, pp. 11–15](<../slides/07 - Spatial Data Structures.pdf>) · [Ray Tracing II, pp. 43–47](<../slides/05 - Ray Tracing II.pdf>) · [A3 reflection exercise](../Assignment_3/README.md)

## Practice before you check the answers

Give a few sentences or numbered steps. For calculation questions, show the setup and one geometric check.

1. **Derive and reason.** Let $O=(0,0,0)$, $D=(0,0,-2)$, $C=(0,0,-8)$, and $r=2$. Use $m=O-C$, $a=D\cdot D$, $b=2D\cdot m$, $c=m\cdot m-r^2$, $\Delta=b^2-4ac$, and $t=(-b\pm\sqrt\Delta)/(2a)$. Use $P=O+tD$, $N=(P-C)/r$, and distance $t\lVert D\rVert$. Find both roots, the first hit, its normal, and its distance.
2. **Compare.** A sphere test gives real roots $-3$ and $2$ for one ray, and $-3$ and $-2$ for another. What does the line hit? What does each forward ray hit? Sketch the two cases.
3. **Derive and reason.** Use $O=(5,0,2)$, $D=(-1,1,0)$, and box $[1,4]\times[2,5]\times[1,3]$. With $t=(\mathrm{plane}-O_i)/D_i$ on each nonparallel axis, sort the candidate intervals and compute their intersection with $[0,\infty)$. Then change only the origin’s z coordinate to 4.
4. **Describe an algorithm.** You have 5 triangles with centroids sorted along the longest centroid axis. Explain how A4 makes two children, what goes in a leaf, what goes in an internal box, and why a missed box allows pruning.
5. **Explain differences.** In a BVH search, the first visited leaf box is hit but its triangle is outside the ray’s path. Another leaf contains a triangle hit at 4. A third box’s entry parameter is 5. Explain the difference between the three decisions. Assume entry distance is available for optional pruning.
6. **Predict a change.** Move only the camera while geometry and light stay fixed. Which of ambient, diffuse, and Blinn–Phong specular can change at the same surface point? Explain using $N$, $L$, $V$, and $H=\operatorname{normalize}(L+V)$.
7. **Calculate direct light.** A visible point light has intensity 9 at distance 3. In one channel let ambient be 0.05, $k_d=0.4$, $k_s=0.2$, $N\cdot L=0.5$, $N\cdot H=0.5$, and $s=2$. Use $I=I_a+(I_{\mathrm{light}}/d^2)[k_d\max(0,N\cdot L)+k_s\max(0,N\cdot H)^s]$. Find the total and explain what remains if a blocker is twice as far from the surface as the light.
8. **Geometric reasoning.** Use $D=(1,0,-1)/\sqrt2$, $N=(0,0,1)$ and $R=D-2(D\cdot N)N$. Draw the incoming and outgoing arrows. Which component reverses? Check the length of $R$.
9. **Trace recursion.** Local colours are A $=0.2$, B $=0.4$, and C $=0.8$. The first ray begins with budget 2. A’s weight is 0.5, B’s is 0.25, and the ray hits A, B, then C. Use $\mathrm{returned}=\mathrm{local}+k_r\times\mathrm{child}$ when a child is allowed. Give the three returned values. What if the initial budget is 1?
10. **Connect the pipeline.** In four steps, explain how to get from a camera ray aimed at a scene with spheres and an accelerated triangle mesh to the final pixel colour. Mention when you use a sphere root, a box test, a shadow ray and a reflected ray.

## Worked practice key

1. $m=(0,0,8)$, $a=4$, $b=-32$, $c=60$, $\Delta=1024-960=64$. Roots are $(32-8)/8=3$ and $(32+8)/8=5$. Choose 3. $P=(0,0,-6)$, $N=(0,0,1)$, and distance is 6. The point is two units from the centre.
2. Both supporting lines intersect the sphere twice. $(-3,2)$ leaves the exit at 2 on the forward ray and places the origin inside. $(-3,-2)$ puts both crossings behind the origin. The second forward ray misses.
3. x gives $[1,4]$ after sorting. y gives $[2,5]$. The constant z coordinate 2 is inside. The final interval is $[2,4]$, with points $(3,2,2)$ and $(1,4,2)$. A constant z of 4 is outside and immediately rejects the ray.
4. Put the first 3 in one child and remaining 2 in the other. Recurse until each leaf has one triangle and its actual vertex bounds. An internal node encloses both child boxes by taking the minimum and maximum per axis. A ray outside the parent box cannot hit its contained geometry.
5. The first leaf is a candidate only and its exact triangle test rejects it. Keep searching and record the valid triangle hit at 4. An earliest entry of 5 is already later than the best valid hit, so that branch cannot win. A boolean-only box traversal can visit it and compare any triangle results instead.
6. Ambient and diffuse stay the same at that point. $N$ and $L$ are unchanged. Specular can change because $V$ changes, which changes $H$ and therefore $N\cdot H$.
7. The attenuation factor including intensity is $9/3^2=1$. Diffuse is $0.4(0.5)=0.20$, specular is $0.2(0.5^2)=0.05$, and total is $0.05+0.20+0.05=0.30$. The hit behind the light does not block it, so 0.30 remains.
8. $D\cdot N=-1/\sqrt2$. $R=(1,0,1)/\sqrt2$. The normal component along z reverses and the tangential x component stays fixed. Its length is 1.
9. C returns 0.80. B returns $0.40+0.25(0.80)=0.60$. A returns $0.20+0.50(0.60)=0.50$. With initial budget 1, B sees budget zero and returns its local 0.40. A returns 0.40.
10. Generate the forward camera ray. Find valid candidates via sphere roots and mesh bounds, then use exact triangle tests in surviving leaves and keep the nearest valid hit across all primitives. At the hit, use shadow rays to gate each light’s diffuse and specular terms and add ambient once. Trace a reflected ray if budget allows and add the returned, material-weighted colour.

## Review in four passes

1. **Sphere, 25 minutes.** Derive the coefficients once. Do practice 1 and 2 with the equations visible. Redraw the inside and behind cases.
2. **AABB tree, 30 minutes.** Draw the four-leaf tree, solve the slab example, then answer practice 3–5. In each answer say whether the decision is about a box or a triangle.
3. **Shading and recursion, 30 minutes.** Draw $N,L,V,H$ and the reflected ray. Trace the local term and both return steps. Try practice 6–9.
4. **One pixel, 10 minutes.** Answer practice 10 from a blank page. Use the original lecture slides or your walkthrough notes to correct any step you cannot explain.

If you took notes on the Nov 26 walkthrough, compare your answer with how the instructor separated **what the algorithm computes**, **why it works**, and **which edge cases matter**. Use that wording when you try again.
