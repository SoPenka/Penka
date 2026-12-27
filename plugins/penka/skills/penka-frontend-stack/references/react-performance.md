# React performance checks
- Map fetch dependencies; schedule independent reads concurrently only if load limits and required error semantics permit. Preserve ordered mutations and authorization checks.
- Measure bundle and route timings before/after; split expensive features behind interaction or route boundaries only if it improves the measured target.
- Profile re-render causes before adding memoization; avoid unstable values in effect dependencies and cancel stale requests.
- Verify server/client boundaries and cache keys include tenant/user when data is private. Do not cache permissions globally.
- Run the existing React build and regression suite and test loading, error and empty states on both mobile and desktop.
Source consulted: Vercel Engineering public React best-practices index and async-parallel rule, https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/rules/async-parallel.md (blob 64133f6c31fec81eaaabd712586337d20122e09f). Original checklist; no upstream file imported, since separate license file could not be retrieved.
