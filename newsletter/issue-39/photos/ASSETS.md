# Photos — The Weekly AI Signal #39 (2026-11-17)

Every image in this issue comes from the source's own website. None were designed by us.
They replace the 8 branded cards in `../images/`, which are retired and no longer used. `make_images.py` is kept only as a record.

**How they were fetched:**
- Captured 2026-11-17 by the Asset Fetcher (agents/asset-fetcher-agent.md §1, §4, §6, §7).
- Pages were opened logged out, in headless Chromium, with the time zone set to UTC.
- Screenshots were taken at 2×. Cookie banners and sticky navigation were removed before capture.
- I opened and checked every file by eye.
- Raster files are normalised to 1600 px wide or less.
- `../photos_png/` holds a PNG copy of every file under the same base name, for the paste page's Copy image button.

**Rules for every row:**
- Print the attribution line under the image as its caption. It's already in the drafts.
- Don't recolour, crop people out of, or write text over these images.
- Use is editorial: news commentary with credit.

## Official images (the organisation's own share or launch image)

| File | Section | What it is | Source | Attribution line | Status |
|---|---|---|---|---|---|
| `p00-hf-decision-models-card.png` (1280×640) | Article cover + top of issue | "Decision Models in Hugging Face" share card: a red cross and a green tick on either side of the Hugging Face emoji | https://huggingface.co/blog/decision (og:image `blog/assets/decision/thumbnail.png`) | "Image: Hugging Face, "Decision Models in Hugging Face", Nov 10, 2026." | ✅ LinkedIn's recommended cover is 1920×1080 (16:9). This image is 2:1, so LinkedIn may trim a little off the sides |
| `p04-gemini-4-hydrogen-key-art.jpg` (1300×731) | Gemini 4 Hydrogen | Google's launch key art: the Gemini spark + "Gemini 4 Hydrogen" next to a glassy render | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/ (og:image) | "Image: Google (blog.google), Nov 12, 2026." | ✅ the render is brand art, not a product screenshot |

## Figures published on the source page (original files, not screenshots)

| File | Section | What it is | Source | Attribution line | Status |
|---|---|---|---|---|---|
| `p01-google-decisions-api-diagram.png` (1600×697) | Big Story | Google's "Gemini Decisions API" diagram: multimodal input + noul/choice/score questions → Gemini Decision 1 → "calibrated answers" with confidences (0.95 / 0.98 / 0.77) | https://aistudio.google.com/docs/decisions-api ("How it works") | "Image: Google, Decisions API docs (aistudio.google.com), as of Nov 17, 2026…" | ✅ The original has a transparent background. It's placed on white with a 60 px margin, as on the docs page. The diagram says "calibrated", which is Google's word, and the Big Story already says so |
| `p02-aa-decision-index-cost.png` (1200×962) | Big Story: "What independent testing says" | Artificial Analysis charts: "Decision Index: Cost per 1M Tasks" ($14 Celeris-1.1 Decision → $859 Clef) and "Decision Index vs. Cost per 1M Tasks" (Drex Max v1.1 ≈ 73 at $102) | https://artificialanalysis.ai/articles/decision-index-v2 | "Chart: Artificial Analysis, Decision Index v2, Nov 8, 2026. Decision models only: Claude Haiku 5.5's $6,240 is in the article's text, not on this chart." | ⚠️ The chart shows **decision models only**. Haiku 5.5 (Max) $6,240 and GPT-6 Luna (Max) $1,530 are in the article text ("$6,240) extending it at higher scores"), so the caption says so. "GPT-6 Luna (Decisions)" at $337 on the chart is a different setting from the $1,530 "Max" one |
| `p06b-scriptshield-refusal-chart.png` (1600×864) | Pakistan: ScriptShield | "The same 36 harmful requests, written four ways": Urdu script 36/36, Roman Urdu 17/36 (13/36 after reading the responses), code-mixed 35/36, English 36/36 | https://huggingface.co/datasets/ahmadrrrtx/scriptshield-urdu-roman | "Chart: Muhammad Ahmad's ScriptShield dataset card (huggingface.co), CC BY-NC 4.0, as of Nov 17, 2026…" | ⚠️ The card is **CC BY-NC 4.0**. That's fine in the free newsletter with credit, but **don't reuse it in a paid product, an ad or a sponsored post**. 17/36 = 47.2% matches the text |
| `p08-hf-decision-diagram.png` (982×542) | Try This Week (LinkedIn only) | HF diagram: STATE "I was charged twice…" + QUESTION "Which team should handle this?" → DECISION MODELS → Payments and Refunds 80% / Bugs and Tech Issues 15% / Pricing and Subscription 5% | https://huggingface.co/blog/decision ("What are decision models?") | "Image: Hugging Face, "Decision Models in Hugging Face", Nov 10, 2026…" | ✅ The percentages are HF's illustration, not our run. The caption doesn't present them as ours |

## Supplied by Gul

| File | Section | What it is | Source | Attribution line | Status |
|---|---|---|---|---|---|
| `p06c-riphah-ai-ready-workplaces-poster.jpg` (1024×1242) | AI in Pakistan: the Riphah panel | The organisers' poster for Session-03 "Inclusive, AI Ready Workplaces", 12 Nov 2026: keynote, four panelists including Gul, moderator, special appearance, partner logos | Sent by Gul on 2026-11-17 (identical to `out/talks/2026-11-11-002131-riphah-ai-ready-workplaces/session-poster.png`) | "Poster: The Managers Club, Faculty of Management Sciences, Riphah International University." | ✅ I **cropped off the black contact strip** at the bottom (y 1242–1280) because it carried an organiser's personal email address. Nothing else was changed. The poster spells the venue "Al-Meezan" and the prep pack spells it "Al-Mizan", so the item doesn't name the campus |

## Screenshots of primary-source pages (captured 2026-11-17, UTC)

| File | Section | What it shows | Source | Attribution line | Status |
|---|---|---|---|---|---|
| `p03-aa-endpoint-results-table.png` (1600×614) | Endpoint Accuracy story | "Results across six models" table: 103 endpoints, 79 in line, 24 below; GLM-5.3 range 67.2 to 99.3 | https://artificialanalysis.ai/articles/endpoint-accuracy-index-v1-1 | "Screenshot: Artificial Analysis, Endpoint Accuracy Index v1.1 (artificialanalysis.ai), Nov 17, 2026." | ✅ matches the text (24 of 103, 67.2%, 22/22 DeepSeek) |
| `p05-nvidia-ceo-transition-release.png` (1600×1122) | Nvidia story | NVIDIA Newsroom release "NVIDIA Announces CEO Transition", Nov 12 2026: the three bullets and the first four paragraphs (Huang resigns; Kress interim CEO and stays CFO; board search; Harvey C. Jones first-ever chair) | https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition | "Screenshot: NVIDIA Newsroom (nvidianews.nvidia.com), Nov 17, 2026." | ✅ The OneTrust cookie banner and the sticky nav were removed before capture. Cropped above the board chair's quote |
| `p06-urdu-286m-training-recipe.png` (1292×616) | Pakistan: urdu-286m | Model card "Training recipe": one L40S on Modal, bf16 · 4,200 steps · 524,288-token batch · wall clock 5.8 h · compute cost $11.38 | https://huggingface.co/awahab111/urdu-286m | "Screenshot: Abdul Wahab's urdu-286m model card (huggingface.co), CC BY-NC 4.0, Nov 17, 2026." | ⚠️ The card is **CC BY-NC 4.0**, the same as ScriptShield: free newsletter only. Cropped after the "Compute cost" row |
| `p07-llamacpp-supported-models.png` (1504×880) | Full Build (Beehiiv only) | "Supported models" table: Julia-1 144M, Laya 421M (ModernBERT-large, English, Apache 2.0, 5 ms), Kev-4B, a 4B model, OpenJev 27B (CC BY-NC 4.0), Clef 27B | https://huggingface.co/blog/ggml-org/decision-models-in-llamacpp | "Screenshot: "New in llama.cpp: Decision Models" (huggingface.co), Nov 17, 2026…" | ✅ Laya's size and licence match the build text. Speed is the team's figure "on one NVIDIA RTX PRO 6000", not ours |
| `p09-google-decisions-vs-structured-output.png` (1422×1318) | Prompt of the Week (LinkedIn only) | Google docs section "Decisions API or structured output": the bullets and the two-column table (Decisions API vs Interactions API) | https://aistudio.google.com/docs/decisions-api | "Screenshot: Google's Decisions API docs (aistudio.google.com), Nov 17, 2026…" | ✅ |

## Not used
- **Google's og:image** for the Decisions API docs 404s (`share-ais-513315318.png`).
- **The Hugging Face auto-thumbnails** for urdu-286m, ScriptShield and Laya are generic gradient cards that show only the repo name.
- **The Nvidia og:image** is only the NVIDIA logo, so the release screenshot is used instead.
- **VentureBeat's lead images** are labelled "VentureBeat made with AI" (illustrations, not real images), so the VB survey story has no image.
- **The Perplexity Decider og:image** is an abstract line drawing with no model name. The Perplexity line is one sentence in the Big Story.
