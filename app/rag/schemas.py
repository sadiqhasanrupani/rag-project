"""RAG-layer schemas — chunk metadata and search-result shapes."""

# TODO (Day 2): ChunkMeta TypedDict — doc_id, chunk_id, chunk_index,
#   source_path, file_name, file_type, page, section, content_type,
#   department, ingested_at, token_count.
# TODO (Day 2): SearchHit frozen dataclass — chunk, score (ALWAYS
#   higher-is-better, normalized to [0,1]), raw_score (backend-native, debug
#   only).
# TODO (Day 2): Filter AST as frozen dataclasses (Eq/Ne/In/Gte/Lte/And/Or/Not)
#   plus compile_filter() per adapter (D13).
