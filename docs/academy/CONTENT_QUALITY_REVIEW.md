# AI Academy content quality review

**Date:** 2026-12-19  
**Scope:** 44 bilingual lessons in all five Academy courses.  
**Review dimensions:** factual accuracy, conceptual completeness, depth appropriate to course level, examples and practice, assessment quality, English/Russian parity, and currency of product claims.

## Overall result

The core conceptual explanations were found broadly sound. The main weaknesses were uneven depth in the nine original starter lessons, residual A2 track labels and an outdated localized course description, insufficiently explicit security boundaries around prompt injection/RAG, and time-sensitive product examples that needed stronger qualification.

### Changes made in this review

- Expanded the English source content of all nine original starter lessons to bring them closer to the depth of their Russian counterparts and the later lessons.
- Removed the retired “Track A — Practical” label from all ten A2 lessons in both languages.
- Rewrote the Russian A2 course description to describe the single integrated curriculum, not A/B tracks.
- Clarified that RTCCF is a practical course mnemonic, not a universal industry standard.
- Clarified that treating retrieved text as untrusted is a design principle, not a security boundary by itself. Authorization, tool restrictions, output validation, and approval gates must be enforced by the application.
- Clarified that RAG normally provides external context at inference time rather than updating model parameters, and that retrieval can miss or return stale material.
- Added authoritative references for prompt injection, RAG security, AI risk management, ML foundations, and the Transformer architecture.
- Added a warning that named product examples are not a live ranking and that features, access, prices, and terms vary by date, region, and account.
- Clarified that the A2 capstone score threshold is a course-specific assessment rule, not an industry benchmark.

## Lesson-by-lesson register

### AI Foundations — 9 lessons

1. **What is artificial intelligence?** — Reviewed; expanded English source lesson with AI taxonomy, system layers, non-AI alternatives, and task selection.
2. **How large language models work** — Reviewed; expanded English source lesson with tokenization, attention, training/inference, autoregressive decoding, and limitations.
3. **Capabilities and limitations of AI** — Reviewed; expanded English source lesson with risk, reversibility, and oversight levels.
4. **Tokens, context windows, and conversation state** — Reviewed; distinguishes tokens, request context, and durable project memory.
5. **How AI generates answers and why it can be wrong** — Reviewed; separates generated output from retrieved evidence and executed tool actions.
6. **Responsible AI use: privacy, security, and human oversight** — Reviewed and strengthened with OWASP prompt-injection guidance and application-level controls.
7. **Machine learning, deep learning, and generative AI** — Reviewed; taxonomy and examples are consistent.
8. **Training, inference, and model adaptation** — Reviewed and strengthened with the RAG/parameter-update distinction and retrieval caveats.
9. **How to evaluate an AI system** — Reviewed and strengthened with NIST AI RMF context and limits.

### Modern AI Tools and Models — 11 lessons

1. **The landscape of modern AI tools** — Reviewed; distinguishes models, products, interfaces, and workflows.
2. **Choosing the right model for a task** — Reviewed; uses task-specific evaluation and explicit trade-offs.
3. **Working with AI tools: interfaces, files, search, and integrations** — Reviewed; covers permissions, evidence, and action verification.
4. **AI tool categories and the product ecosystem** — Reviewed and strengthened with currency caveats for named products.
5. **Comparing general-purpose AI assistants** — Reviewed; comparison protocol avoids treating benchmark rank as task fit.
6. **AI search, research, and source-grounded knowledge tools** — Reviewed and strengthened with retrieval coverage, provenance, and RAG security.
7. **AI coding products and development environments** — Reviewed; distinguishes completion, IDE assistance, agents, and execution environments.
8. **Image, video, audio, and multimodal AI products** — Reviewed; covers modality-specific quality, rights, and consent.
9. **AI automation platforms, agents, and integrations** — Reviewed; distinguishes deterministic automation from agent autonomy.
10. **A practical model evaluation and selection framework** — Reviewed; includes workflow-level cost and reproducibility.
11. **Choosing tools for real-world scenarios: capstone** — Reviewed; integrates tool selection, risk, fallback, and acceptance evidence.

### Working Effectively with AI — 11 lessons

1. **Anatomy of a good prompt** — Reviewed; expanded English source lesson with task contracts and missing-input behavior.
2. **Context and examples** — Reviewed; expanded English source lesson with source hierarchy, trust boundaries, and example generalization.
3. **Reviewing AI output** — Reviewed; expanded English source lesson with evidence trails and “not verifiable” status.
4. **Turn vague requests into clear task specifications** — Reviewed; observable deliverables and acceptance criteria.
5. **Prompt patterns for common professional tasks** — Reviewed; patterns are matched to task mechanics and evaluation.
6. **Manage context, sources, and long-running conversations** — Reviewed; source precedence and context handoff.
7. **Iterative prompting: collaborate through controlled refinement** — Reviewed; diagnostic feedback and controlled changes.
8. **Request structured outputs and make them verifiable** — Reviewed; separates syntactic and semantic validation.
9. **Collaborate with AI on complex problems without surrendering judgment** — Reviewed; preserves human accountability and counterarguments.
10. **Create reusable interaction workflows and personal prompt assets** — Reviewed; documentation, versioning, testing, and retirement.
11. **Use examples, counterexamples, and reference outputs** — Reviewed; representativeness and generalization.

### Building Your Personal AI Workflow — 3 lessons

1. **From one-off chats to workflows** — Reviewed; expanded English source lesson with deterministic controls, approval, retries, and recovery.
2. **Reusable prompts and knowledge** — Reviewed; expanded English source lesson with lifecycle metadata, test sets, and source governance.
3. **Measure and improve** — Reviewed; expanded English source lesson with baselines, controlled comparisons, total workflow cost, and drift.

### A2 — Prompt Engineering — 10 lessons

1. **A2.1 — Prompt Engineering Foundations** — Reviewed; task-contract and probabilistic-interface concepts.
2. **A2.2 — Anatomy of a Professional Prompt: RTCCF** — Reviewed; RTCCF is explicitly identified as a course mnemonic, not a universal standard.
3. **A2.3 — Roles, Audience, and Context** — Reviewed; role prompting is not presented as real expertise; context engineering is covered.
4. **A2.4 — Constraints, Scope, and Acceptance Criteria** — Reviewed and strengthened with application-level security enforcement and OWASP guidance.
5. **A2.5 — Prompt Patterns for Professional Tasks** — Reviewed; task taxonomy is linked to output contracts and evaluation.
6. **A2.6 — Multi-Step Prompting and Complex Tasks** — Reviewed; covers decomposition, state transitions, retry limits, and approval.
7. **A2.7 — Working with Documents and Data** — Reviewed and strengthened with prompt-injection and RAG security caveats.
8. **A2.8 — Prompt Engineering for AI-Assisted Development** — Reviewed; separates generated code, executed changes, and verified software.
9. **A2.9 — Advanced Prompting Techniques** — Reviewed; few-shot, counterexamples, robustness, and independent validation are appropriately qualified.
10. **A2.10 — Prompt Library and Capstone Workflow** — Reviewed; assessment threshold identified as course-specific and requiring calibration.

## Primary references

- [OWASP GenAI — LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/)
- [OWASP — LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- [OWASP — RAG Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
- [Vaswani et al. — Attention Is All You Need](https://arxiv.org/abs/1706.03762)

## Ongoing maintenance

Named products, model access, capabilities, pricing, and service terms are time-sensitive. Recheck official provider documentation before making concrete product recommendations or republishing a product comparison. Revisit conceptual material when standards, architectures, or security guidance materially change.
