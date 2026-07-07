import json
import re
from collections import Counter

paths = Counter()
ips = set()
total = 0

request_re = re.compile(r'"[A-Z]+\s+(\S+)\s+HTTP/[^"]+"')

with open("/app/access.log", encoding="utf-8") as source:
    for raw_line in source:
        line = raw_line.strip()

        if not line:
            continue

        total += 1
        ips.add(line.split()[0])

        match = request_re.search(line)

        if match:
            paths[match.group(1)] += 1

max_count = max(paths.values())

top_path = min(
    path
    for path, count in paths.items()
    if count == max_count
)

with open("/app/report.json", "w", encoding="utf-8") as output:
    json.dump(
        {
            "total_requests": total,
            "unique_ips": len(ips),
            "top_path": top_path,
        },
        output,
    )
