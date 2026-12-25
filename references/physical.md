# Physical rendering for scientific figures

## Runtime and evidence

For a physical request check the NVIDIA device, driver and available memory. The skill uses Mitsuba 3 `cuda_ad_rgb`, Dr.Jit and OptiX. Use a normal Python process with optimization disabled. The GPU package set can be installed in a project environment, or in the optional per-interpreter cache `~/.cache/paper-figure-studio/py313` for Python 3.13. Change the suffix for other versions. `PAPER_FIGURE_DEPS` overrides the cache path. Never change the system PATH, drivers or global font installation as a side effect.

```text
python "<skill>/scripts/studio.py" doctor --gpu "<work>/probe"
python "<skill>/scripts/studio.py" build network --bake --out "<work>/encoder" --strict --pptx
python "<skill>/scripts/studio.py" build coating --draft --out "<work>/material-v1"
```

Inspect `gpu.json` and `gpu_probe.png`. The test checks a real path-traced sphere, finite device readback, visible contrast, CUDA arrays and, on Windows, loaded NVIDIA CUDA and OptiX driver modules. A listed variant alone is insufficient. Inspect and record actual failures. A missing LLVM CPU backend is independent of CUDA readback. The tested renderer emits a deprecation warning for `hide_emitters`. It is pinned to the tested API to keep constant-environment transparency. Retest ray visibility and alpha on upgrades. If CUDA fails, continue independent vector work and report exactly what failed. Do not silently claim physical rendering.

## Bake: editable tensor stacks

Use `--bake` with a stack recipe or the shortcut. `bake.py` inverts the orthographic projection, makes six real, closed mesh faces from each slab's three grids and assigns per-triangle PBR albedos. Slabs are separated along viewing depth when needed to avoid overlap. Each stack is its own lighting scene. Direct and indirect light are traced by Mitsuba. Each projected cell is clipped against nearer slabs for **sampling only**. Visible interior pixels set a single vector fill per cell. Hidden and subpixel cells keep their analytic tone. The three front-facing vector grids are retained in full.

Look at `bake/<stack>.png` and compare its silhouette to the overlaid vector cells. `bake/bake.json` records sampled and fallback counts. `source.json` stores the same swatches for GPU-free replay. Change a stack, seed, lighting or palette and run `--bake` again, or remove `baked` to return to purely analytic colors. The editor can change color without recomputing illumination. Replicate a changed lighting environment by tracing again. Avoid claiming that the final cell fills are a continuous radiance field.

Optional recipe `studio_light` keys are `ambient`, `draft` and `final` arrays of pixels per point and samples per pixel, and `lights` as arrays of relative position, two half-sizes and scalar radiance. Defaults are 4 px/pt at 16 spp and 9 px/pt at 96 spp. Avoid making the thinnest face narrower than a few sampled pixels.

## Inspecting two voids in a spherical particle

Use `shell` to explain structure from the center outward. The exploded view identifies the three parts. The concentric section is the reference for their spacing. Follow the [source structure](https://doi.org/10.1038/srep10908) for the silicon core, two voids, silica and carbon. Radii, materials and lighting in this recipe are schematic.

~~~bash
python scripts/studio.py init shell ../silicon.yml
python scripts/studio.py build ../silicon.yml --draft --strict --out ../first-view
python scripts/studio.py build ../silicon.yml --strict --pptx --out ../final-view
~~~

Both scenes use `kind: shell`. The five positive, increasing `radii` define the core surface, silica inner and outer faces, then the carbon inner and outer faces. Void widths are the second minus the first and the fourth minus the third. The two `offsets` are incremental display separations along the normalized opening `axis`. Keep them zero in the concentric view. The `target` and `field_width` set an orthographic camera facing along +Y. The small rounded lips improve visibility on the cut planes. Material entries list base color, metallic, specular and roughness. A fixed seed and the same geometry support comparisons across views.

If changing the radii, reposition **both** the leaders and all five spans of the strip. These annotations are explicit drawing coordinates. They do not update automatically. Set each strip boundary to the strip origin plus strip width times radius divided by the outer radius. Verify that the marker centers sit inside the intended gaps. Compare `scenes/*/trace.json` with the rendered views and inspect the final PDF at target width. The render records the actual camera, offsets, void widths, sample count and variant. The scene files can be regenerated from the recipe.

## Physical plates: granular layers, films and contacts

Copy `coating.yml` with `init`. Build an independent scene entry for each close-up. Use the same material definitions where the materials agree. Keep a documented seed for each view. True dimensions require supplied dimensional evidence. The built-in geometry uses arbitrary illustration coordinates around 100–500 units. A procedural close-up represents the structure, not correspondence between individual grains.

| Field | Meaning |
| --- | --- |
| `W, D` | Width and depth of a right-handed box. X right, Y back, Z up. |
| `bounds` | Lower and upper Z planes of the bead bed. |
| `layers` | Triples of material key, bottom Z and top Z. Films can fall below or above the bed. No overlap with each other or the bed. |
| `grains` | Optional explicit convex inclusion centers and nominal inradii as `[x,y,z,r]`. Outer support planes must fit. |
| `count, mean_radius, std, seed` | Count, target radius, relative polydispersity and seed. Check the achieved radius and gaps after relaxation. |
| `materials` | Map of names to `[[linear R,G,B], metallic, specular, roughness]`. Include `bead` and `grain` if needed. Values are illustration choices unless measured. |
| `env, lights` | Linear RGB environment. Each area light is `[positionOffset, [halfWidth,halfHeight], RGB radiance]`. Offsets and half dimensions are fractions of the largest scene span. |
| `angles` | Camera azimuth and elevation in degrees. Keep a shallow view for a layered section. |
| `draft, final` | Arrays of pixel width and spp. `depth` sets path depth. `padding` controls the orthographic safety margin. |
| `landmarks` | Place this map on the `physical` item. Each named world coordinate projects into print coordinates, accessible as `pointName:C` in a later leader. |

A starting count is approximately `occupiedFraction × freeVolume / (4πr³/3)`. Start conservatively and inspect. `packing.py` gradually inflates polydisperse spheres, relaxes candidate neighbor pairs using a spatial tree, enforces supporting planes of irregular grains and adjusts residual radii. Rounded grain surfaces are sampled from a smooth convex level set. Grain and wall exclusion checks are conservative. For an inclusion-free bed, `settle` controls final vertical deposition. This is a geometric illustration algorithm. Never interpret its positions, fitted particle count, colors or near-contact ratio as experimental measurements or a validated materials simulation.

Inspect `scenes/<name>/trace.json` for gaps, radius shrinkage, coverage, seed and timings. Keep `beads.csv`, `grains.npz` when applicable, `parameters.json` and `physical.png`. If a match needs a fixed radius distribution, lower density or enlarge the volume instead of accepting excessive shrinkage. A bed with implausible free space needs a revised depth or fill. Check silver/gray separation, particle contact shadows, occlusion at the cut surface, slope consistency and extreme grazing angles. Resolve structure first, then lights and roughness. For a label-only revision `--reuse` accepts matching parameters and quality in the same output folder. Copy the existing output folder first when preserving an approved edition. A fresh final render is required after any physical change.
