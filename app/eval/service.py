"""Eval-layer service — retrieval/generation quality, latency, RBAC leak tests."""

# TODO (Day 6): 50-question golden set at app/eval/golden.jsonl —
#   LLM-drafted, hand-verified, ~10 per department plus ~10 adversarial
#   (cross-department probes + out-of-corpus questions).
# TODO (Day 6): deterministic retrieval metrics first — Hit-rate@k,
#   Recall@k, MRR, NDCG@k, Precision@k — zero LLM calls, zero variance.
# TODO (Day 6): ragas==0.3.9 pinned (0.4 is a breaking rewrite) + deepeval as
#   the pytest harness + rapidfuzz for the non-LLM context-precision metrics (D5).
# TODO (Day 6): THE RBAC LEAK-TEST SUITE — 6 roles x 4 cross-department
#   probes = 24 pytest-parametrized tests asserting every returned citation's
#   department is in ROLE_SCOPES[role]; plus test_client_supplied_role_is_ignored
#   (expects 422) and test_unauthenticated_is_rejected (expects 401). This is
#   the project's single strongest resume line — protect the time for it.
# TODO (Day 6): bench_latency.py — separate embed_ms/search_ms from LLM
#   generation time, report p50/p95 (p99 if n>=500), n>=250 samples, cold vs
#   warm split.
# TODO (Day 7): Wilson confidence interval on every pass-rate claim — never
#   report a bare percentage (n=50 at 47/50 is [83.8%, 97.9%], not "94%").
# TODO (Day 7): EVAL.md generator — commit eval/results/*.json with
#   timestamp, git SHA, and hardware string so "is this real?" has a URL answer.
