# log-report

A small evaluation task where an agent has to parse an Apache style access log and
write out a JSON summary report.

## What the agent has to do

Given `/app/access.log`, produce `/app/report.json` with three fields:

- `total_requests`, the number of lines in the log
- `unique_ips`, the number of distinct client IPs
- `top_path`, the path that was requested the most

The full instructions the agent sees live in `instruction.md`.

## Layout

```
task.toml              task metadata, resource limits, artifact path
instruction.md          what the agent is told to do
environment/
  Dockerfile             image the agent runs in
  access.log             the input log file
solution/
  solve.py, solve.sh      reference solution (oracle)
tests/
  test_outputs.py         verifier, checks report.json against the real answer
  test.sh                  runs the verifier and writes reward.txt / ctrf.json
```

## Running it locally

You need Docker running. Then from the repo root:

```bash
docker build -t log-report-env -f environment/Dockerfile environment/

# run the oracle solution and verify it
docker run --rm -v "$(pwd)/solution:/solution" -v "$(pwd)/tests:/tests" log-report-env \
  bash -c "bash /solution/solve.sh && bash /tests/test.sh && cat /app/reward.txt"
```

A correct run writes `1` to `/app/reward.txt`. An agent that produces nothing,
or the wrong values, gets `0`.

## Status

The verifier used to just check that `report.json` existed, which meant an agent
could pass by writing an empty stub. It now recomputes the expected values from
the log itself and checks each field. The Dockerfile also no longer copies the
reference solution into the agent's image.
