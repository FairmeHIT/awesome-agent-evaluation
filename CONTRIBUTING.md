# Contributing

Thanks for helping build this list. This repository is a **curated index of public resources for evaluating AI agents**.

## Scope

**In scope** — anything publicly reachable that helps evaluate agents:

- papers, preprints, technical reports
- benchmarks and task suites
- evaluation frameworks, harnesses and tools
- engineering articles, postmortems, methodology write-ups
- datasets and public reports

**Out of scope — hard rules**

1. **Public reachability.** Every entry must be reachable from a public URL. No localhost, intranet, `file://`, or links behind an account you cannot share.
2. **No private or unpublished material.** Internal platforms, unpublished manuscripts, private evaluation schemes and internal reports are never listed — not even as "coming soon".
3. **Agent evaluation relevance.** The resource must bear on how agents are measured, graded, compared, or improved through measurement. Pure model-training or pure application resources are out of scope.

## Entry format

Add one entry to `data/entries.yaml` (the single source of truth — README and category pages are generated):

```yaml
- id: short-kebab-id-2026          # unique
  name: "Short name"                # display name
  title: "Full title (optional)"    # full paper/resource title when different from name
  type: paper                       # paper | benchmark | framework | tool | repo | article | report | dataset
  stage: metrics-comparability      # see data/taxonomy.yaml
  url: https://arxiv.org/abs/0000.00000
  access: open                      # open | paywalled
  year: 2026                        # optional
  venue: "ICLR 2026"                # optional
  featured: false                   # optional, used for the "Start here" section
  summary:
    en: "One or two sentences in English."
    zh: "一两句中文摘要。"
  tags: [harness-effect, comparability]
  added: 2026-12-10
  verified: 2026-12-10              # date you last confirmed the link resolves
  status: active                    # active | archived | deprecated
```

### Summary rules

- One or two sentences. State what the resource *does* or *shows*, not how impressive it is.
- Numbers and claims must come from the linked source. Do not extrapolate.
- No marketing language. If the source is a vendor page, say so.
- Both `en` and `zh` are expected; if you can only write one, the other may stay empty and will be flagged as pending.

## How to submit

1. Edit `data/entries.yaml` (one entry per PR is easiest to review).
2. Run the checks locally:
   ```bash
   pip install pyyaml
   python scripts/validate.py     # field, duplicate, taxonomy and redline checks
   python scripts/build.py        # regenerate README.md, README.zh-CN.md, docs/**
   ```
3. Open a PR. CI re-runs `validate.py` and `build.py --check`.

Do not edit `README.md`, `README.zh-CN.md` or `docs/**` by hand — they are generated.

## Choosing a stage

Stages follow the evaluation pipeline in `data/taxonomy.yaml`. Pick the stage whose question the resource answers best:

`foundations` → `task-benchmark` → `execution-isolation` → `observation-evidence` → `verification-grading` → `metrics-comparability` → `efficiency-cost` → `improvement-loop` → `safety-governance` → `platform-production`

If a resource spans several stages, pick the one it primarily advances and add tags for the rest.

## Reporting problems

Open an issue if a link is dead, a summary misrepresents the source, or an entry should be archived or removed.
