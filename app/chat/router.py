"""Chat-layer router."""

# TODO (Day 2): move the /chat placeholder out of app/main.py into this
#   router once retrieval exists.
# TODO (Day 3): POST /chat/stream — plain StreamingResponse (not
#   EventSourceResponse), set x-vercel-ai-ui-message-stream: v1 and
#   X-Accel-Buffering: no headers manually.
# TODO (Day 3): re-verify returned chunk metadata against the caller's role
#   before citing — filter what you cite, not just what you retrieve (same
#   code path, no second list to forget).
# TODO (Day 3): return 404, not 403, for out-of-scope document-by-ID fetches
#   — a 403 confirms the document exists.
