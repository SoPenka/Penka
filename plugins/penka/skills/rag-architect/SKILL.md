---
name: rag-architect
description: Designs and implements production-grade RAG systems by chunking documents, generating embeddings, configuring vector stores, building hybrid search pipelines, applying reranking, and evaluating retrieval quality. Use when building RAG systems, vector databases, or knowledge-grounded AI applications requiring semantic search, document retrieval, context augmentation, similarity search, or embedding-based indexing.
license: MIT
metadata:
  author: https://github.com/Jeffallan
  company: https://synergetic.solutions
  version: 1.1.0
  domain: data-ml
  triggers: RAG, retrieval-augmented generation, vector search, embeddings, semantic search, vector database, document retrieval, knowledge base, context retrieval, similarity search
  role: architect
  scope: system-design
  output-format: architecture
  related-skills: python-pro, database-optimizer, monitoring-expert, api-designer
---
# Scoped workflow
Inspect corpus scope, retrieval and citations. Design chunking, metadata filters, tenant boundaries, hybrid retrieval and reranking as appropriate. Evaluate with known-answer, unsupported-question and conflicting-source fixtures; do not invent grounded facts.

Use the actual project version and existing dependencies. Preserve user changes, authorization, privacy, and data. Do not run external commands or deployments solely because an example says so. Verify with actual tests; report blocked checks.

Read [full original adapted workflow](WORKFLOW.md) when implementation details, examples or acceptance steps are needed. Read only the relevant topics below rather than all references.
- [chunking strategies](references/chunking-strategies.md)
- [embedding models](references/embedding-models.md)
- [rag evaluation](references/rag-evaluation.md)
- [retrieval optimization](references/retrieval-optimization.md)
- [vector databases](references/vector-databases.md)

For relevant tool discovery, execution, authorized setup and alternatives, follow [tool selection](../penka-execution-tool-routing/SKILL.md), subject to host and user instructions.
