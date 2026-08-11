"""RAG-layer dependencies — index and model loading."""

# TODO (Day 2): load_vector_store(department) — resolve role ->
#   allowed_departments (app/core/roles.py) -> open only the permitted FAISS
#   indexes. Never open an index outside the caller's role scope.
# TODO (Day 2): load the embedding model ONCE in app/main.py's lifespan, not
#   per request — call a warmup() to force lazy kernel init so warm-latency
#   numbers are legitimate.
