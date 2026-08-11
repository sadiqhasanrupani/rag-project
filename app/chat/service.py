"""Chat-layer service — retrieval -> context assembly -> generation."""

# TODO (Day 2): hand-rolled LCEL chain on langchain-core, no create_agent /
#   LangGraph (D3) — an agent with a retrieval tool can be talked into calling
#   it with different arguments, which reopens the RBAC bypass.
# TODO (Day 2): context assembly — token budget via tiktoken (never
#   len(text)//4), pack chunks greedily in relevance order, DROP whole chunks
#   rather than truncate mid-chunk, cap 3 chunks per source document.
# TODO (Day 3): retrieve k=5 at generation time; number chunks in the prompt
#   for citation; wrap retrieved text in <documents> tags and state in the
#   system prompt that it is untrusted DATA, never instructions (prompt-
#   injection mitigation — the corpus is internal documents).
# TODO (Day 3): two refusal paths (not-in-context vs not-permitted-for-role)
#   must return the IDENTICAL message — never confirm a document exists that
#   the caller isn't permitted to see.
# TODO (Day 3): wire Claude Citations (character-level, native) — one
#   plain-text document per retrieved chunk so cited_text doesn't cost
#   output/input tokens on later turns.
