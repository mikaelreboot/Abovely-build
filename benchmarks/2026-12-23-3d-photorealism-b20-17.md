# Benchmark: Open-Source 3D Dollhouse & Interior Photorealism Pipelines (B20-17)

**Date:** 23 Dec 2026  
**Test subject:** Apartment B20-17 — Bnei Dan 20, Tel Aviv (Ecocity, 5 rooms, 6th floor, 203.8 m² + 73.4 m² terraces)  
**Inputs used:** Developer architectural floor plan PDF (Adobe Illustrator 27.0 vector export, Hebrew labels, metric dimensions), rasterised PNG floor plan, extracted 3D apartment volume (GLB), and clay perspective renders (living room & terrace).  
**Test environment:** 8 vCPU Linux container, 15 GiB RAM, no local NVIDIA GPU, no local Blender installation; Node 24, Bun 1.4, pnpm 11, Python 3.13, Poppler (`pdftocairo` / `pdftotext`), Google Chrome 157 (headless with SwiftShader WebGL).

---

## Executive Summary

Six open-source GitHub repositories were cloned anonymously and evaluated hands-on against B20-17 across two categories:

1. **Category A — 2D / PDF Floor Plan → Interactive 3D Dollhouse:** `pascalorg/editor`, `laanlabs/openPlan3D`, `23f2005639/planTo3D`.
2. **Category B — 3D Views / Renders → Photorealistic Interior Imagery & 360° Views:** `RodrigoSKohl/InteriorDesign-for-ComfyUI`, `paulh4x/AIxArchviz_SDXLxFLUX`, `dante01yoon/ComfySims`.

| # | Repository | Category | Stack & Key Dependencies | Runs Locally (CPU Box) | B20-17 Test Result | Exact Blockers | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [pascalorg/editor](https://github.com/pascalorg/editor) | A · 3D Dollhouse | Bun monorepo, Next.js 16, React 19, R3F, `@pascal-app/viewer`, `@pascal-app/ifc-converter` | **Yes** (after workspace build: 29 s, 0 console errors) | Editor + 3D canvas booted cleanly (`892×804` WebGL); native IFC/BIM converter package verified | Heavy R3F scene slow on CPU SwiftShader; **no automated PDF-to-3D parser** (manual drawing or IFC import) | **Strong candidate for BIM/IFC-to-viewer** when developers supply Revit/IFC models |
| 2 | [laanlabs/openPlan3D](https://github.com/laanlabs/openPlan3D) | A · 3D Dollhouse | SvelteKit, Three.js, `three-gpu-pathtracer`, `three-mesh-bvh` | **Yes** (7 s install, 3 s boot, 0 console errors) | Loaded B20-17 PNG cleanly as calibrated 2D background underlay; crisp 3D dollhouse (`1440×852` WebGL) + Blender export | **No automated PDF vectorisation** — walls/openings must be traced manually over the underlay (or imported via iOS RoomPlan LiDAR) | **Best lightweight web editor for manual tracing / quick dollhouse**, not automated at scale |
| 3 | [23f2005639/planTo3D](https://github.com/23f2005639/planTo3D) | A · PDF → 3D | Python 3, Poppler (`pdftocairo`, `pdftotext`), Blender 4.2+ Cycles, Three.js | **Partial** (PDF parser runs; 3D gen needs Blender 4.2+) | Baseline `sample_plan.pdf` parsed in **307 ms** (18 walls, 10 openings, 5 rooms). **Failed on B20-17 PDF in 1.34 s** (`PlanError`) | Illustrator marketing PDF has **35,496 vector segments + 1,135 curves + 48 fills** (vs 181 clean CAD strokes), **Hebrew room labels**, metric units (parser expects English + imperial feet), and requires Blender 4.2+ | **Not viable** on Israeli developer marketing PDFs without rewriting the parser |
| 4 | [RodrigoSKohl/InteriorDesign-for-ComfyUI](https://github.com/RodrigoSKohl/InteriorDesign-for-ComfyUI) | B · Photorealism | ComfyUI custom nodes (StableDesign pipeline: SD 1.5/SSD-1B, Depth Anything V2, UPerNet segmentation, IP-Adapter) | **No** (requires ComfyUI + CUDA GPU) | Workflow JSON audited (55 nodes, 8 checkpoints/ControlNets); **cannot execute on CPU-only box** | Needs local CUDA GPU (≥12 GB VRAM) or ComfyUI server; depends on unmaintained `ComfyUI_IPAdapter_plus`; single perspective only (no 360°) | **Skip** — older SD 1.5/SSD-1B stack, unmaintained dependency, no 360° support |
| 5 | [paulh4x/AIxArchviz_SDXLxFLUX](https://github.com/paulh4x/AIxArchviz_SDXLxFLUX) | B · Photorealism | ComfyUI mega-workflow (RealVisXL V4.0 + Flux.1-dev Q8_0 GGUF + Depth/Canny ControlNets + SAM 2.1 + UltimateSDUpscale) | **No** (requires ComfyUI + high-VRAM CUDA GPU) | Workflow JSON audited (252 nodes, 12 large models); designed for depth/canny/mask passes from 3D clay renders | Needs ≥16–24 GB VRAM CUDA GPU + complex 252-node custom node setup; outputs 2D stills (no native 360° equirectangular mode) | **Strong quality for hero 2D stills**, too heavy for rapid multi-unit 360° industrialisation |
| 6 | [dante01yoon/ComfySims](https://github.com/dante01yoon/ComfySims) | B · 3D + Photorealism + 360° | React 19, R3F, Three.js, Vite + ComfyUI API workflows (**Local & Comfy Cloud**) | **Web UI: Yes** (5 s install, 4.8 s boot); **Inference: via Comfy Cloud** | Loaded B20-17 PNG blueprint directly onto 3D floor (`1120×900` WebGL); audited all 6 ComfyUI API workflows including `pano360-from-depth` | Inference requires either local ComfyUI GPU or `COMFY_CLOUD_API_KEY` (`cloud.comfy.org`); local backend showed `Local · unreachable` as expected on CPU box | **Top recommendation for Phase 1 industrialisation** — native `pano360-from-depth` & `render-from-depth` over Comfy Cloud |

---

## Detailed Findings by Repository

### Category A — 2D / PDF Plan → 3D Dollhouse

#### 1. `pascalorg/editor`
- **Architecture:** Bun/Turborepo monorepo with `apps/editor` (Next.js 16 + Turbopack), `packages/viewer` (embeddable React Three Fiber viewer), `packages/core`, `packages/nodes`, and `packages/ifc-converter` (BIM/IFC-to-scene conversion with storey, wall-join, and door semantics).
- **Local execution:** `bun install` completed in **5 s** (866 packages). Building the 7 workspace packages via `turbo` took **29 s**. Starting `apps/editor` with `PASCAL_AUTH=loopback` served HTTP 200 in **2 s** with **0 runtime errors** and opened a full interactive project workspace (`3D | 2D | Split`, `Full height | Display | Walkthrough | Preview`, `892×804` WebGL canvas).
- **B20-17 assessment:** No PDF floor-plan auto-vectoriser exists. However, `@pascal-app/ifc-converter` and `@pascal-app/viewer` directly match Abovely's workflow whenever developers deliver Revit/IFC files (as Ecocity did for Bnei Dan 20-22).
- **Blockers:** Heavy R3F + post-processing scene loads slowly on CPU SwiftShader (runs smoothly on client GPUs); requires manual drawing if only a 2D PDF is available.

#### 2. `laanlabs/openPlan3D`
- **Architecture:** SvelteKit + Three.js + `three-gpu-pathtracer` + `three-mesh-bvh`, with built-in 2D drafting, real-time 3D dollhouse, walkthrough mode, Blender scene export, and iOS RoomPlan LiDAR import.
- **Local execution:** `npm install` took **7 s** (246 packages); Vite dev server booted in **3 s** with **0 console errors**. Both the 2D editor and the 3D dollhouse (`1440×852` WebGL canvas) rendered cleanly even under headless SwiftShader.
- **B20-17 assessment:** B20-17's rasterised Hebrew floor plan (`plan-b20-17.png`) imported cleanly via **Import Image** as a calibrated background underlay (opacity, scale, rotation, X/Y rulers, lock). Wall and room generation is manual tracing, not automatic PDF extraction.
- **Blockers:** Manual wall tracing does not scale automatically to dozens of apartments per building; best suited as an internal cleanup/staging editor or for buildings without BIM/GLB files.

#### 3. `23f2005639/planTo3D`
- **Architecture:** Deterministic, non-AI pipeline: `vector.py` extracts vector geometry via `pdftocairo -svg` and text via `pdftotext -bbox`; `detect.py` finds parallel double-line walls, doors, windows, and rooms; `furnish.py` applies rule-based furnishing; `blender/gen.py` and `blender/bake.py` generate geometry and bake Cycles lightmaps into a Three.js walkthrough.
- **Local execution:** Tested directly on both the bundled `examples/sample_plan.pdf` and the real Ecocity B20-17 PDF:
  - **Baseline (`sample_plan.pdf`):** 181 segments, 5 curves, 0 fills, 18 English words (`BEDROOM`, `11'x12'`) → parsed in **307 ms** into 1 floor, 18 walls, 10 openings, 5 rooms.
  - **Real B20-17 PDF:** 35,496 segments, 1,135 curves, 48 colour fills, 57 visual-order Hebrew tokens (`חבטמ`, `רדח`, `תספרמ`, `203.8`) → **failed in 1,344 ms** with `PlanError: No floor plan was found in this PDF. The drawing needs double-line walls and room names.`
- **Blockers:** (1) Hardcoded for clean CAD double-line strokes, English room labels, and imperial feet; fails on real Israeli Illustrator marketing PDFs. (2) Full 3D generation and lightmap baking require **Blender 4.2+** and ~150 MB of Poly Haven assets.

---

### Category B — 3D Views / Renders → Photorealism

#### 4. `RodrigoSKohl/InteriorDesign-for-ComfyUI`
- **Architecture:** ComfyUI adaptation of the StableDesign (2024 competition 2nd place) pipeline with 3 custom nodes (`Interior Design Segmentator` using `openmmlab/upernet-convnext-small`, `Image Normalize`, `Control Items`).
- **Workflow audit (`stable-desing-for-comfyui.json`):** 55 nodes, 33 unique types, 8 model files (`Realistic_Vision_V5.1-inpainting`, `SSD-1B`, `DepthAnything V2 ViT-L`, custom `controlnet_depth` and `own_controlnet` segmentation, `ip-adapter_sd15`, `4x-UltraSharp`).
- **Blockers:** Requires ComfyUI with a CUDA GPU (≥12 GB VRAM); relies on `ComfyUI_IPAdapter_plus` (marked unmaintained by the repo author); produces single perspective images rather than equirectangular 360° panoramas.

#### 5. `paulh4x/AIxArchviz_SDXLxFLUX`
- **Architecture:** Two-stage architectural visualisation ComfyUI workflow taking clay/depth/canny/mask passes from a 3D model, running SDXL (`RealVisXL_V4.0`) with Depth + Canny ControlNets and IP-Adapter Plus, then refining through **Flux.1-dev Q8_0 GGUF** + `SAM 2.1` + `UltimateSDUpscale`.
- **Workflow audit (`archviz_ph_sdxlflux_v043.json`):** 252 nodes, 87 unique types, 12 large model checkpoints/encoders (including `t5-v1_1-xxl-encoder-Q8_0.gguf`, `flux1-dev-Q8_0.gguf`, `RealVisXL_V4.0.safetensors`).
- **Blockers:** Requires a high-VRAM CUDA GPU (≥16–24 GB VRAM) and a large set of third-party ComfyUI custom nodes; built for high-resolution 2D hero stills, not seamless 360° equirectangular panoramas.

#### 6. `dante01yoon/ComfySims`
- **Architecture:** Spec-first React 19 + R3F + Three.js interactive room editor coupled with clean API-format ComfyUI workflows that switch seamlessly between **Local ComfyUI** and **Comfy Cloud (`https://cloud.comfy.org`)**.
- **Local execution:** `pnpm install` completed in **5 s**; `pnpm web:dev` booted on port 5179 in **4.8 s** with an interactive `1120×900` WebGL canvas. B20-17's floor plan (`plan-b20-17.png`) uploaded directly onto the 3D floor via **Upload blueprint** (with cm/px scale, origin offset, and opacity controls). As expected on a CPU box without ComfyUI, the backend chip displayed `Local · unreachable`.
- **Workflow audit (`workflows/sets.json`):**
  - `render-from-depth.json` (13 nodes): 3D depth map → `Z-Image-Turbo` + `ControlNet-Union` → photorealistic room still.
  - `cloud/pano360-from-depth.json` (15 nodes): **360° depth map → `Qwen-Image-2512` + `qwen-360-diffusion-2512` LoRA + `ControlNet-Union` → true equirectangular 360° panorama** (solves the "rounded / curved wall" distortion seen when generating flat panoramas).
  - `walkthrough-ltx23-ic-lora.json` (40 nodes): 3D camera path → LTX-2.3 22B video walkthrough.
  - `photo-to-3d-moge.json` (6 nodes): single photo → MoGe-2 3D mesh.
- **Blockers:** Live inference requires configuring `COMFY_CLOUD_API_KEY` (for serverless Comfy Cloud execution) or a dedicated GPU host running ComfyUI.

---

## Verdict & Recommended Pipeline for Abovely

1. **Geometry & Dollhouse (when BIM/Revit/GLB is available, as on Bnei Dan 20-22):**
   - Do **not** try to re-parse Israeli developer marketing PDFs with rule-based parsers (`planTo3D` fails on Illustrator exports and Hebrew labels).
   - Keep the real developer 3D geometry (GLB / IFC via `@pascal-app/ifc-converter` or direct extraction) inside our inline Three.js viewer so clicking an apartment zooms straight into the unit with zero pop-ups.
   - Use `laanlabs/openPlan3D` only as an optional manual-tracing fallback when a project has no 3D file at all.
2. **Photorealistic 360° Interiors (eliminating the curved-wall artefact):**
   - Adopt **`ComfySims`'s `pano360-from-depth`** pattern (exporting a true 360° equirectangular depth map from the exact B20-17 GLB camera position, then running `Qwen-Image-2512` + `qwen-360-diffusion-2512` via **Comfy Cloud**), or cubemap 6-face depth-guided rendering.
   - For ultra-high-resolution hero stills (listing covers), `AIxArchviz_SDXLxFLUX`'s Depth+Canny+Mask → Flux pipeline is the strongest reference when run on a cloud GPU / Comfy Cloud.
3. **Phase 2 (Reserved for later evaluation):**
   - **Astra on GPT** is explicitly kept aside as a Phase 2 benchmark candidate and was not executed in this round.
