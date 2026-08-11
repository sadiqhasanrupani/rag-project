"""RAG-layer service — ingestion, chunking, embedding, and per-department retrieval."""

# TODO (Day 2): ingestion pipeline — pdfplumber + pypdf (PDF), markitdown
#   (Office), pandas + openpyxl (CSV/XLSX). Skip unstructured entirely (D10).
# TODO (Day 2): two-stage chunker — MarkdownHeaderTextSplitter ->
#   RecursiveCharacterTextSplitter.from_tiktoken_encoder, 700/100 tokens for
#   prose, ~1200/0 with repeated header rows for tables (D11).
# TODO (Day 2): one FAISS IndexFlatL2 per department (engineering, finance,
#   general, hr, marketing) — RBAC enforced by INDEX SELECTION, not metadata
#   post-filter (D1). Embeddings: BAAI/bge-small-en-v1.5,
#   normalize_embeddings=True (D9).
# TODO (Day 2): SecureRetriever — constructor REQUIRES a role, fail closed on
#   an unknown role, no Optional[filter] escape hatch.
# TODO (Day 2): own a narrow VectorStore Protocol; FAISS/Qdrant adapters
#   delegate to langchain-* internally — do NOT subclass
#   langchain_core.vectorstores.VectorStore (D13).
# TODO (Day 5): Qdrant adapter — native pre-filter via
#   models.Filter(must=[FieldCondition(...)]) for the deployed path (D2).
# TODO (Day 6): FlashRank reranking behind a config flag, not
#   bge-reranker-v2-m3 — retrieve k=20, rerank, keep top 5 (D17).
# TODO (optional, Day 8+): swap sentence-transformers for fastembed as a
#   MEASURED image-size/cold-start optimization (D8).
