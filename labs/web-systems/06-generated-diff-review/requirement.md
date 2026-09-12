# Synthetic generated patch requirement

Add a small task update path for a synthetic local task board.

- `PATCH /tasks/:id` accepts only `title` and `done` and returns `200` with
  `{id,title,done}`.
- The server derives identity and checks ownership before changing a task.
- Operator-shaped fields and unknown fields are rejected before a write.
- A rejected asynchronous dependency is returned as a safe `500` without a
  stack, provider metadata or input echo.
- The client must keep a stable task ID, show a bounded saving/error state and
  stop or ignore stale work when the task changes.
- Tests must cover success, invalid input, wrong owner, rejected Promise and
  stale/late work before acceptance.

This requirement is synthetic and contains no learner data, secret, provider
prompt or production endpoint.
