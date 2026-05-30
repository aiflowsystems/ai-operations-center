# AI Operations Center

An AI-powered operations center that combines configuration management, log monitoring, support ticket analysis, and centralized reporting into one workflow.

## Features

- Read runtime settings from a JSON configuration file
- Analyze system logs
- Count errors, warnings, and info events
- Analyze support tickets using OpenAI
- Classify operational issues
- Recommend support actions
- Generate centralized operations reports
- Use configurable report folders and filenames
- Include report generation timestamps
- Handle ticket processing errors gracefully

## Technologies Used

- Python
- OpenAI API
- JSON Configuration
- CSV Processing
- File Handling
- Pathlib
- Error Handling
- Log Monitoring
- Support Ticket Analysis
- Operations Reporting

## Workflow

1. Read configuration from `config.json`
2. Create the configured report folder
3. Read and analyze `system.log`
4. Count errors, warnings, and info messages
5. Read support tickets from `tickets.csv`
6. Analyze each ticket using OpenAI
7. Generate a centralized operations report
8. Save the report inside the configured report folder

## Example Configuration

```json
{
    "model": "gpt-4.1-mini",
    "report_folder": "reports",
    "operations_report": "operations_report.txt"
}
```

## Example Log Input

```text
INFO User logged in
ERROR Database connection failed
WARNING API response slow
INFO Payment completed
ERROR Invalid API key
INFO User logged out
```

## Example Ticket Input

```csv
ticket_id,message
1,The website is loading very slowly.
2,I cannot log into my account.
3,Payment failed during checkout.
```

## Example Output

```text
AI Operations Center Report

Generated At: 2026-05-30 20:15:33

================================

Log Monitoring Summary

Total Events: 6
Errors: 2
Warnings: 1
Info Messages: 3

================================

Support Ticket Analysis

Ticket 1
Category: Bug
Priority: Medium
Recommended Action: Investigate website performance and server response times.
```

## Project Structure

```text
ai-operations-center/
│
├── main.py
├── config.json
├── system.log
├── tickets.csv
├── README.md
├── .gitignore
│
└── reports/
    └── operations_report.txt
```

## Future Improvements

- Dashboard interface
- Multi-log file support
- Real-time monitoring
- Alert notifications
- Ticket routing
- SLA analysis
- Severity scoring
- Scheduled execution
- Email report delivery

## Author

Built by aiflowsystems