# LogPulse

### Log Analysis and Incident Correlation Engine

LogPulse is a Python-based log analysis tool that parses application logs, identifies related events, groups them into incidents, and prioritizes incidents based on severity.

The project uses data structures and keyword-based correlation to help identify recurring application issues within a configurable time window.

## Features

- Log Parsing: Converts raw log entries into structured events.
- Incident Correlation: Groups events based on shared keywords, matching services, and timestamps.
- Configurable Time Windows: Allows users to control the time range used for event correlation.
- Incident Indexing: Uses a custom hash map with separate chaining for incident storage and retrieval.
- Keyword Search: Uses an inverted index to identify potential relationships between log events.
- Priority Management: Uses a custom binary max-heap to prioritize incidents by severity.
- Rolling Event Window: Uses a deque to maintain events within the configured time range.
- Parsing Diagnostics: Tracks successfully parsed entries, skipped lines, and invalid line numbers.
- Automated Testing: Includes tests for data structures, parsing, correlation logic, and CLI validation.

## Technology Stack

- Python 3.12
- pytest
- Git and GitHub

## Architecture

LogPulse processes log files through the following pipeline:

```mermaid
flowchart TD
    A["Application Log File"] --> B["Log Parser"]
    B --> C["Structured Log Events"]
    C --> D["Correlation Engine"]

    D --> E["Rolling Window - Deque"]
    D --> F["Inverted Index"]
    D --> G["Incident Index - Custom Hash Map"]

    F --> D
    G --> D

    D --> H["Incident Management"]
    H --> I["Priority Manager - Binary Max Heap"]
    H --> J["Incident Report"]

    I --> J
```

## Data Structures

| Data Structure | Implementation | Purpose |
|---|---|---|
| Hash Map | Custom implementation with separate chaining | Stores and retrieves incidents by ID |
| Inverted Index | Python dictionary and sets | Maps keywords to associated incident IDs |
| Binary Max-Heap | Custom implementation | Prioritizes incidents by severity score |
| Deque | Python collections.deque | Maintains the rolling event window |

## Severity Table

| Severity | Score |
|---|---:|
| CRITICAL | 10 |
| ERROR | 7 |
| WARNING | 4 |
| INFO | 1 |
| DEBUG | 0 |

An incident retains the highest severity score among its associated events.

## Correlation Logic

Incoming events are evaluated using:

- Keyword overlap between event messages.
- Matching application services.
- A configurable time window.
- Recent event context to avoid matching against stale keywords.

Events that satisfy the correlation conditions are associated with an existing incident. Otherwise, a new incident is created.

## Project Structure
## Project Structure

```text
LogPulse/
|-- src/
|   |-- core/
|   |   |-- incident_index.py
|   |   |-- inverted_index.py
|   |   |-- correlation_engine.py
|   |   |-- priority_manager.py
|   |   `-- rolling_window.py
|   |-- models/
|   |   |-- log_event.py
|   |   `-- incident.py
|   |-- utils/
|   |   `-- log_parser.py
|   `-- main.py
|-- tests/
|-- data/
|   `-- sample_logs/
|-- docs/
|-- requirements.txt
`-- README.md

## Installation

Clone the repository:
```bash
git clone https://github.com/Chaitanya6123/LogPulse.git
cd LogPulse
```
Create a virtual environment:
```bash
python -m venv .venv
```

Activate it on Windows PowerShell:
```bash
.venv\Scripts\Activate.ps1
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run LogPulse against a sample log file:
```bash
python -m src.main data/sample_logs/application.log
```
Set a custom correlation window:
```bash
python -m src.main data/sample_logs/application.log --window-minutes 10
```
Display available command-line options:
```bash
python -m src.main --help
```

## Supported Log Format

LogPulse currently expects log entries in this format:
```text
YYYY-MM-DD HH:MM:SS | SEVERITY | SERVICE | MESSAGE
```
Example:
```text
2026-12-14 10:30:00 | ERROR | database | Connection timeout
2026-12-14 10:31:00 | WARNING | api | High response latency
2026-12-14 10:32:00 | CRITICAL | authentication | Login service unavailable
2026-12-14 10:33:00 | ERROR | database | Connection failed
```
Malformed entries are skipped and reported in the final analysis.

## Testing

Run the automated test suite:
```bash
pytest -v
```
The project currently includes 28 automated tests covering:

- Incident indexing and retrieval.
- Keyword indexing and searching.
- Priority queue ordering and updates.
- Rolling window behavior.
- Log parsing and invalid entries.
- Incident correlation and time-window boundaries.
- Command-line argument validation.

## Current Limitations

- LogPulse currently processes log files rather than continuously streaming live logs.
- Correlation relies on keyword overlap and service matching rather than semantic analysis.
- The parser supports a defined timestamp and log-entry format.
- The inverted index uses Python's built-in dictionary and set implementations.

## Future Improvements

- Support additional log formats.
- Add continuous log monitoring.
- Improve correlation using more advanced matching techniques.
- Introduce incident lifecycle management.
- Add a graphical dashboard for incident monitoring.
- Support exporting incident reports.

## License

This project is licensed under the MIT License.