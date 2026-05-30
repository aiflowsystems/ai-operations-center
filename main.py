import json
import csv
from pathlib import Path
from datetime import datetime
from openai import OpenAI

client = OpenAI()

with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

model = config["model"]
report_folder = config["report_folder"]
operations_report = config["operations_report"]

Path(report_folder).mkdir(exist_ok=True)

with open("system.log", "r", encoding="utf-8") as file:
    log_lines = file.readlines()

error_count = 0
warning_count = 0
info_count = 0

for line in log_lines:
    if line.startswith("ERROR"):
        error_count += 1
    elif line.startswith("WARNING"):
        warning_count += 1
    elif line.startswith("INFO"):
        info_count += 1

log_summary = f"""Log Monitoring Summary

Total Events: {len(log_lines)}
Errors: {error_count}
Warnings: {warning_count}
Info Messages: {info_count}
"""

ticket_summaries = []

with open("tickets.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        ticket_id = row["ticket_id"]
        message = row["message"]

        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "user",
                        "content": f"""
Analyze this support ticket.

Ticket:
{message}

Provide:
- Category
- Priority
- Recommended Action

Keep the response concise.
"""
                    }
                ]
            )

            analysis = response.choices[0].message.content

            ticket_summaries.append(
                f"Ticket {ticket_id}\n{analysis}\n"
            )

            print(f"Analyzed ticket {ticket_id}")

        except Exception as e:
            ticket_summaries.append(
                f"Ticket {ticket_id}\nError: {e}\n"
            )

            print(f"Error processing ticket {ticket_id}")

tickets_report = "\n".join(ticket_summaries)

generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

final_report = f"""AI Operations Center Report

Generated At: {generated_at}

================================

{log_summary}

================================

Support Ticket Analysis

{tickets_report}
"""

report_file = Path(report_folder) / operations_report

with open(report_file, "w", encoding="utf-8") as file:
    file.write(final_report)

print(f"Operations report generated: {report_file}")