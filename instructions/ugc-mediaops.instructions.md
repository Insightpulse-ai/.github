---
applyTo: "ugc-mediaops-kit/**,programs/google-startups/w9studio/**,web/apps/w9studio-landing/**"
---

# UGC MediaOps Instructions

## Product Boundary

`ugc-mediaops-kit` is a public OSS adjunct for generative media finishing workflows.

Canonical repo:

`https://github.com/Insightpulseai/ugc-mediaops-kit`

It may inform:

- W9 Studio AI production assistant
- Google Cloud AI startup positioning
- ISV Springboard readiness
- Gemini / Imagen / Veo / Vertex AI demo planning

It does not own:

- ERP workflows
- Production source-of-record writes
- Azure production deployment
- Billing or startup-credit evidence

## Provider Doctrine

- Use OpenAI primarily for understanding, evaluation, extraction, and review.
- Use Gemini / Imagen / fal / Sora / Veo-style providers for generation depending on modality, quality tier, governance, and runtime boundary.
- Provider routing must be policy-driven, not user-selected ad hoc.
- Do not call generation providers directly from production W9 landing routes without an approved provider abstraction.
