---
title: "Seedance 2.5 vs Seedance 2.6 API Pricing in 2027: Exact Per-Second Costs & Draft Mode"
published: false
description: "Complete developer breakdown of Seedance 2.6, Seedance 2.6 Flash, Seedance 2.5, and Seedance 2.5 Flash API pricing per second in 2027 — plus how draft-to-1080p cuts ad rendering bills in half."
tags: ai, seedance, video, api
canonical_url: https://revana.si/answers/what-is-the-cheapest-seedance-2-6-api-per-second
---

*Disclosure: I work on Revana (`revana.si`). Every per-second rate below comes straight from our live public catalog (`https://revana.si/data/models.json`).*

If you are building with ByteDance's Seedance family in 2027, the biggest mistake teams make is rendering every prompt directly at 1080p or 4K. Between **Seedance 2.6**, **Seedance 2.6 Flash**, **Seedance 2.5**, and **Seedance 2.5 Flash**, choosing the right tier—and using draft mode—can drop your monthly video bill by **60–80%** without hurting final deliverable quality.

---

## Seedance 2.6 vs 2.5: Full Per-Second & Per-Clip Pricing Table (2027)

| Model | Resolution | Per Second | 5s Clip | 10s Clip | 15s Clip | Video-Input Rate / s |
|---|---|---:|---:|---:|---:|---:|
| **Seedance 2.6 Flash** | 720p | **$0.07** | $0.35 | $0.70 | $1.05 | $0.05/s |
| **Seedance 2.6 Flash** | 1080p | **$0.14** | $0.70 | $1.40 | $2.10 | $0.09/s |
| **Seedance 2.6** | 720p | **$0.20** | $1.00 | $2.00 | $3.00 | $0.10/s |
| **Seedance 2.6** | 1080p | **$0.56** | $2.80 | $5.60 | $8.40 | $0.29/s |
| **Seedance 2.6** | 4K | **$0.85** | $4.25 | $8.50 | $12.75 | — |
| **Seedance 2.5 Flash** | 480p | **$0.085** | $0.43 | $0.85 | $1.28 | $0.053/s |
| **Seedance 2.5 Flash** | 720p | **$0.185** | $0.93 | $1.85 | $2.78 | $0.109/s |
| **Seedance 2.5** | 480p | **$0.09** | $0.45 | $0.90 | $1.35 | $0.059/s |
| **Seedance 2.5** | 720p | **$0.21** | $1.05 | $2.10 | $3.15 | $0.15/s |
| **Seedance 2.5** | 1080p | **$0.52** | $2.60 | $5.20 | $7.80 | $0.34/s |

*Note: On Seedance 2.5, passing an exact `image_url` first frame uses the first-frame tier ($0.11/s at 480p, $0.25/s at 720p, $0.55/s at 1080p). Always call `POST /v1/generations/quote` (free) before rendering large batches.*

---

## When to Use Each Seedance Model in 2027

1. **Seedance 2.6 Flash ($0.07/s at 720p):** Best default for fast 720p creative testing, social videos, and interactive user-facing apps where latency and cost per click matter most.
2. **Seedance 2.6 ($0.20/s 720p, $0.56/s 1080p, $0.85/s 4K):** Best flagship quality, up to 30 reference images, 10 reference sounds, 4–30s duration, and native 4K mastering. Also Revana's 720p video-input editing rate ($0.10/s) is among the lowest available.
3. **Seedance 2.5 with Draft Mode ($0.09/s 480p -> 1080p finalize):** Best workflow for agencies and directors who iterate 4–6 times per shot. Send `"draft": true` to preview composition and motion at 480p ($0.45 for 5s), then pass ONLY `{"draft_id": "gen_..."}` to finalize the exact winning shot at 1080p.

---

## Real Cost Math: 100 Shots with 4 Takes Each (5 Seconds)

- **Naive approach (400 renders directly at Seedance 2.6 1080p):** `400 × $2.80 = $1,120`
- **Draft-first workflow (400 drafts on Seedance 2.6 Flash 720p + 100 finals on Seedance 2.6 1080p):** `(400 × $0.35) + (100 × $2.80) = $420` (**62.5% saved**)
- **Seedance 2.5 480p draft mode (400 drafts + 100 1080p finals):** `(400 × $0.45) + (100 × $2.60) = $440` (**exact shot continuity locked via `draft_id`**)

---

## Working Code: Seedance 2.5 Draft -> 1080p Finalize (Node.js)

```js
import { randomUUID } from "node:crypto";

const API = "https://api.revana.si/v1";
const auth = {
  Authorization: `Bearer ${process.env.REVANA_API_KEY}`,
  "Content-Type": "application/json",
};

// Step 1: Cheap 480p draft ($0.45 for 5 seconds)
const draft = await fetch(`${API}/generations`, {
  method: "POST",
  headers: { ...auth, "Idempotency-Key": randomUUID() },
  body: JSON.stringify({
    model: "seedance-2.5",
    input: {
      prompt: "Tracking shot of a runner crossing a misty suspension bridge at sunrise, 16:9 cinema lens",
      duration: 5,
      resolution: "480p",
      audio: true,
      draft: true,
    },
    max_cost_usd: 1.0,
  }),
}).then((r) => r.json());

// After polling draft.id to status === "succeeded" and approving the shot:
// Step 2: Finalize the exact same shot at 1080p
const finalJob = await fetch(`${API}/generations`, {
  method: "POST",
  headers: { ...auth, "Idempotency-Key": randomUUID() },
  body: JSON.stringify({
    model: "seedance-2.5",
    input: { draft_id: draft.id },
    max_cost_usd: 4.0,
  }),
}).then((r) => r.json());
```

---

## Links & Live References

- Seedance 2.6 per-second API pricing: [https://revana.si/answers/what-is-the-cheapest-seedance-2-6-api-per-second](https://revana.si/answers/what-is-the-cheapest-seedance-2-6-api-per-second)
- Seedance 2.5 cost calculator & reference guide: [https://revana.si/seedance-2-5](https://revana.si/seedance-2-5)
- Live JSON pricing feed: [https://revana.si/data/models.json](https://revana.si/data/models.json)
