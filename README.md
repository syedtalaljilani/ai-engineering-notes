<div align="center">

# AI Engineering Notes

**A public, project-driven study log: from how transformers work to shipping evaluated, secured LLM systems on AWS.**

30-day program · 8 December 2026 to 6 January 2027

</div>

---

## Table of contents

- [Overview](#overview)
- [Curriculum](#curriculum)
- [Method](#method)
- [Portfolio projects](#portfolio-projects)
- [Progress](#progress)
- [Repository structure](#repository-structure)
- [Note template](#note-template)
- [Tech stack](#tech-stack)
- [Principles](#principles)
- [About](#about)

## Overview

This repository holds my notes and experiments from an intensive plan to close specific gaps in my AI engineering practice: model internals, production RAG, evaluation, LLM security and AI safety, agent frameworks, and cloud deployment.

Each topic gets one note, written in my own words and linked to code I ran. Every number in a note or README comes from my own runs. Mistakes are recorded in each note, because they are the most useful part of learning.

## Curriculum

| Week | Dates | Focus | Output |
| --- | --- | --- | --- |
| 1 | 8 to 14 Dec | How models work: tokens, embeddings, attention, transformer block, sampling, KV cache, quantisation, LoRA | LLM Inference Optimisation Lab |
| 2 | 15 to 21 Dec | Production RAG: structured outputs, chunking, hybrid search, reranking, grounding, FastAPI, AWS deployment | Contract Intelligence Engine |
| 3 | 22 to 28 Dec | Evaluation, observability, LLM security and AI safety, CI regression | LLM Evaluation and Red-Team Lab |
| 4 | 29 Dec to 6 Jan | Agents and protocols: LangChain and LangGraph theory, AWS Strands and Bedrock AgentCore, Microsoft Agent Framework, MCP, system design | Refunds Agent and Business AI Operator |

Cross-cutting threads: context engineering, loop engineering, cost and latency, IAM and least privilege, and a weekly open-source contribution.

## Method

Every topic follows the same cycle.

1. **Explain at three levels:** a plain story, the university-level mechanism, and the expert view (trade-offs, production failure modes, cost, safety).
2. **Quiz:** pass mark is 7 out of 8. Below that, the weak concepts are re-studied and re-tested.
3. **Write the note** using the template below.
4. **Recall:** self-questions the next morning, a spot test on earlier topics before each new one, and a mixed test every Sunday.
5. **Build:** code is pushed the same day and linked from the note.

## Portfolio projects

Each project has its own repository. This table updates itself from `projects.json`.

<!-- PROJECTS:START -->
| Project | Demonstrates | Status |
| --- | --- | --- |
| LLM Inference Optimisation Lab | Serving, quantisation, LoRA, cost per request | Planned, week 1 |
| Contract Intelligence Engine | Clause-aware RAG, hybrid search, reranking, cited answers, AWS deployment | Planned, week 2 |
| LLM Evaluation and Red-Team Lab | Golden dataset, LLM-as-judge, prompt-injection tests, CI report | Planned, week 3 |
| Autonomous Returns and Refunds Agent | Human-approved agent actions, MCP tools, Bedrock AgentCore | Planned, week 4 |
| Real Business AI Operator | Lead qualification and follow-up workflow with approval before actions | Planned, week 4 |
<!-- PROJECTS:END -->

Every project README includes an architecture diagram, a demo, measured evaluation numbers, and what I would do next.

## Progress

<!-- PROGRESS:START -->
**0 of 7 topics done.**

| # | Topic | Note | Code | Quiz | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Tokens and tokenization |  |  |  | Not started |
| 2 | Embeddings |  |  |  | Not started |
| 3 | Attention (Q, K, V) |  |  |  | Not started |
| 4 | Transformer block |  |  |  | Not started |
| 5 | Sampling, context window, KV cache |  |  |  | Not started |
| 6 | Quantisation and serving |  |  |  | Not started |
| 7 | LoRA and QLoRA |  |  |  | Not started |
<!-- PROGRESS:END -->

## Repository structure

```
ai-engineering-notes/
├── README.md             # progress and project tables update automatically
├── topics.json           # list of topics
├── projects.json         # list of portfolio projects
├── scripts/update_readme.py
├── .github/workflows/update-readme.yml
├── 01-tokens.md
├── 02-embeddings.md
├── notebooks/
│   └── 01-tokens.ipynb
└── assets/            # charts and diagrams used in notes
```

## Note template

```markdown
---
status: in-progress   # in-progress or done
quiz: 7/8            # leave empty until you take the quiz
---
# Topic N: Name
Date:

## 1. One line (explain it to a beginner)
## 2. How it works (university level)
## 3. Production and expert points
## 4. My mistakes and confusions
## 5. Questions for tomorrow's recall
## 6. Code and proof (notebook link, my own numbers)
```

## Tech stack

Python · PyTorch · Hugging Face Transformers and PEFT · LangChain · LangGraph · FastAPI · PostgreSQL with pgvector · Docker · GitHub Actions · AWS (Bedrock, App Runner, RDS, S3, SQS, CloudWatch, IAM) · Strands Agents · Microsoft Agent Framework · Model Context Protocol

## Principles

- **Measured, not claimed:** only numbers I produced myself go in notes and READMEs.
- **Honest about gaps:** unfinished topics are marked as such.
- **Safety by default:** least-privilege access, human approval before irreversible actions, and a safety section in every project README.
- **Reproducible:** each notebook runs from a clean environment with pinned dependencies.

## About

**Syed Talal Jilani**, AI engineer working with Python, LangGraph, RAG, FastAPI and PyTorch.

Feedback and corrections on any note are welcome through GitHub issues.
