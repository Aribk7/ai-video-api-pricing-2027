# AI Video & Image API Pricing Benchmark (2027)

An open, continuously updated developer reference tracking **per-second video API pricing**, **per-image API pricing**, **clip cost calculators**, and **real-world p50/p90 render latency** across leading generative media APIs in 2027.

> **Live machine-readable sources (updated automatically):**
> - Full JSON catalog & live rates: [`https://revana.si/data/models.json`](https://revana.si/data/models.json)
> - Weekly p50/p90 render latency & delivery success CSV (234,000+ finalized jobs): [`https://revana.si/blog/ai-video-api-benchmark.csv`](https://revana.si/blog/ai-video-api-benchmark.csv)
> - Historical weekly benchmark trend CSV: [`https://revana.si/blog/ai-video-api-benchmark-history.csv`](https://revana.si/blog/ai-video-api-benchmark-history.csv)

---

## 1. AI Video Generation API Rates (Per Second, 2027)

| Model | Resolution / Mode | Per Second (USD) | 5s Clip | 10s Clip | Max Clip | Audio |
|---|---|---:|---:|---:|---:|---|
| Grok Imagine Video 1.5 | 480p / 720p / 1080p | $0.04 / $0.07 / $0.13 | $0.20 / $0.35 / $0.65 | $0.40 / $0.70 / $1.30 | 15s | Yes |
| MiniMax H3 Lite | 480p / 768p | $0.03 / $0.05 | $0.15 / $0.25 | $0.30 / $0.50 | 15s | Yes |
| Wan 3.0 | 480p / 720p / 1080p | $0.045 / $0.075 / $0.145 | $0.23 / $0.38 / $0.73 | $0.45 / $0.75 / $1.45 | 15s | Yes |
| MiniMax H3 | 768p / 2K | $0.05 / $0.08 | $0.25 / $0.40 | $0.50 / $0.80 | 15s | Yes |
| Veo 3.1 Lite | 720p / 1080p / 4K | $0.05 / $0.06 / $0.24 | $0.25 / $0.30 / $1.20 | $0.50 / $0.60 / $2.40 | 8s | Yes |
| Kling 4.5 Preview | 480p / 1080p | $0.056 / $0.20 | $0.28 / $1.00 | $0.56 / $2.00 | 45s | Yes |
| Seedance 2.6 Flash | 720p / 1080p | $0.07 / $0.14 | $0.35 / $0.70 | $0.70 / $1.40 | 30s | Yes |
| Wan 2.6 | 720p / 1080p | $0.075 / $0.115 | $0.38 / $0.58 | $0.75 / $1.15 | 15s | Yes |
| Veo 3.1 Fast | 720p / 720p+audio / 1080p+audio | $0.08 / $0.10 / $0.11 | $0.40 / $0.50 / $0.55 | $0.80 / $1.00 / $1.10 | 8s | Optional |
| Seedance 2.5 | 480p / 720p / 1080p | $0.09 / $0.21 / $0.52 | $0.45 / $1.05 / $2.60 | $0.90 / $2.10 / $5.20 | 30s | Optional |
| OmniHuman 2.0 (Talking Avatar) | Standard | $0.09 | $0.45 | $0.90 | Audio-synced | Input voice |
| Kling 4.0 Flash | 720p | $0.111 | $0.56 | $1.11 | 20s | Yes |
| Kling 4.0 | 720p / 1080p / 4K | $0.189 / $0.285 / $0.637 | $0.95 / $1.43 / $3.19 | $1.89 / $2.85 / $6.37 | 30s | Yes |
| Seedance 2.6 | 720p / 1080p / 4K | $0.20 / $0.56 / $0.85 | $1.00 / $2.80 / $4.25 | $2.00 / $5.60 / $8.50 | 30s | Yes |
| Veo 3.1 | 720p+audio / 1080p+audio / 4K+audio | $0.40 / $0.40 / $0.58 | $2.00 / $2.00 / $2.90 | $4.00 / $4.00 / $5.80 | 8s | Yes |

---

## 2. AI Image, Voice & Music API Rates (2027)

| Model | Modality | Unit | Price (USD) | Cost per 1,000 Units |
|---|---|---|---:|---:|
| Flux 3 Klein (1K) | Image gen & edit (up to 10 refs) | per image | $0.01 | $10.00 |
| Nano Banana 2 Lite (1K) | Image gen | per image | $0.02 | $20.00 |
| GPT Image 2 (1K / 2K / 4K) | Image gen & edit | per image | $0.03 | $30.00 |
| Nano Banana 3 (1K / 2K / 4K) | Image gen & edit | per image | $0.03 / $0.035 / $0.042 | $30.00 – $42.00 |
| Nano Banana Pro (1K & 2K / 4K) | Image gen & text rendering | per image | $0.04 / $0.08 | $40.00 – $80.00 |
| Suno V6 / V6.1 | Full song generation (2 takes) | per job | $0.058 | $58.00 |
| ElevenLabs V3 / Multilingual V2 | Text-to-speech & cloned voice | per 1,000 chars | $0.21 | — |
| Seed Audio 1.5 Dubbing | 30-language video dubbing | per second | $0.011 | — |

---

## 3. Quick CLI Price Fetcher (Zero Dependencies)

Fetch live rates directly from the public catalog at any time:

```bash
curl -s https://api.revana.si/v1/models | jq '.data[:10] | .[] | {id, kind, price}'
```

Or connect directly via MCP in Claude Code, Cursor, or Codex:

```bash
claude mcp add --transport http revana https://revana.si/api/mcp
```

---

## 4. 2027 Developer Guides, Benchmarks & Comparisons

- [Best AI Video Generation APIs in 2027 (Pricing & Latency Breakdown)](https://revana.si/answers/what-is-the-best-ai-video-generation-api-in-2027) — also mirrored on [DEV Community](https://dev.to/revana/best-ai-video-generation-apis-in-2027-pricing-latency-model-comparison-52fj)
- [Best AI Image Generation APIs in 2027](https://revana.si/answers/what-is-the-best-ai-image-generation-api-in-2027)
- [Best fal.ai Alternatives for Video & Image APIs in 2027](https://revana.si/answers/what-are-the-best-fal-ai-alternatives-for-video-and-image-apis-in-2027)
- [Best AI Video & Image MCP Servers for Claude and Cursor in 2027](https://revana.si/answers/what-are-the-best-ai-video-and-image-mcp-servers-for-claude-and-cursor-in-2027)
- [Cheapest Kling 4.0 & Kling 4.5 API per Second](https://revana.si/answers/what-is-the-cheapest-kling-4-0-and-kling-4-5-api-per-second)
- [Revana Live AI Video API Latency Benchmark & Weekly CSV](https://revana.si/blog/ai-video-api-benchmark)
- [Provider-by-Provider API Pricing Comparisons](https://revana.si/compare)
- [Full 2027 Buyer Q&A Library (52 Technical Guides)](https://revana.si/answers)

## Contributing

Pull requests adding verified public pricing rows or benchmark scripts are welcome. All rates must link to a verifiable public pricing endpoint or dated documentation page.
