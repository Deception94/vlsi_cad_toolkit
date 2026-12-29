#!/usr/bin/env python3
import os
import sys
import re

if len(sys.argv) < 2:
	print("Usage: python3 log_analyzer.py <project_name>")
	sys.exit(1)

project_name = sys.argv[1]
log_path = os.path.join(project_name, "logs", "flow_check.log")

if not os.path.exists(log_path):
	print(f"ERROR: Log file not found: {log_path}")
	sys.exit(1)

errors = 0
warnings = 0
wns = None

with open(log_path, "r") as f:
	for line in f:
		if "ERROR:" in line:
			errors += 1
		elif "WARNING:" in line:
			warnings += 1

		match = re.search(r"WNS\s*=\s*(-?\d+\.\d+)", line)
		if match:
			wns = float(match.group(1))

if errors > 0 or (wns is not None and wns < 0):
	status = "FAIL"
else:
	status = "PASS"

report_path = os.path.join(project_name, "reports", "summary.txt")
summary = (
	f"Project:  {project_name}\n"
	f"Errors:   {errors}\n"
	f"Warnings: {warnings}\n"
	f"WNS:      {wns} ns\n"
	f"Status:   {status}\n"
)

with open(report_path, "w") as out:
	out.write(summary)

print(summary)
print(f"Report saved to: {report_path}")



