There is an Apache-style access log at `/app/access.log`. Parse it and write a
JSON summary report to `/app/report.json` with exactly these fields:

- `total_requests`: total number of log lines (requests) in the file.
- `unique_ips`: number of distinct client IP addresses.
- `top_path`: the request path (e.g. `/index.html`) that appears most often.

Example output:

```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
```
