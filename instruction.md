There is an access log at /app/access.log in the working directory. Parse it and write a summary report as JSON to /app/report.json.

Success criteria:
1. /app/report.json exists and is valid JSON.
2. It contains a "total_requests" field with the total count of log lines processed.
3. It contains a "unique_ips" field with the count of distinct client IPs seen.
4. It contains a "top_path" field with the most frequently requested path.