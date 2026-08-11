"""Chat-layer schemas."""

# TODO (Day 2): ChatRequest — NO role/department/filter field; model_config =
#   ConfigDict(extra="forbid") so a client-supplied role is a 422, not a
#   silent RBAC bypass (classic total-bypass shape: POST /chat {"role": "c_level", ...}).
# TODO (Day 3): streaming response parts matching the AI SDK UI Message Stream
#   protocol (start/text-start/text-delta/text-end/finish/error/data-sources
#   for citations).
