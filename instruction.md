Read the Apache-style access log at `/app/access.log` and write a traffic summary to `/app/report.json`. Do not modify `/app/access.log`.

Success criteria:
1. `/app/report.json` is valid JSON containing exactly the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is an integer equal to the number of non-empty log records.
3. `unique_ips` is an integer equal to the number of distinct client IP addresses in the first whitespace-delimited field of those records.
4. `top_path` is the request target from the quoted HTTP request line that appears most often. If multiple targets have the same highest count, use the lexicographically smallest target.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
