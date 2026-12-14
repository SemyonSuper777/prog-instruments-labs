"""Parse application access log entries with several regular expressions."""

import csv
import re
from dataclasses import dataclass
from pathlib import Path

LINE = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2})T(?P<time>\d{2}:\d{2}:\d{2})Z "
    r"(?P<level>INFO|WARN|ERROR) "
    r"client=(?P<client>[^ ]+) "
    r"method=(?P<method>GET|POST|PUT|DELETE) "
    r"path=(?P<path>[^ ]+) "
    r"status=(?P<status>\d{3}) "
    r"duration_ms=(?P<duration>\d+) "
    r"request_id=(?P<request_id>[^ ]+)$"
)
CLIENT = re.compile(r"^(?:\d{1,3}\.){3}\d{1,3}$")
PATH = re.compile(r"^/(?:[A-Za-z0-9._~-]+/?)*$")
REQUEST_ID = re.compile(r"^[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$")


@dataclass(frozen=True)
class LogRecord:
    timestamp: str
    level: str
    client: str
    method: str
    path: str
    status: int
    duration_ms: int
    request_id: str


def parse_line(line: str) -> LogRecord | None:
    match = LINE.fullmatch(line.strip())
    if not match:
        return None
    data = match.groupdict()
    parts = [int(value) for value in data["client"].split(".")]
    if not CLIENT.fullmatch(data["client"]) or any(part > 255 for part in parts):
        return None
    if not PATH.fullmatch(data["path"]) or not REQUEST_ID.fullmatch(data["request_id"]):
        return None
    status = int(data["status"])
    if not 100 <= status <= 599:
        return None
    return LogRecord(
        timestamp=data["date"] + "T" + data["time"] + "Z",
        level=data["level"],
        client=data["client"],
        method=data["method"],
        path=data["path"],
        status=status,
        duration_ms=int(data["duration"]),
        request_id=data["request_id"],
    )


def parse_file(source: Path, destination: Path) -> tuple[int, int]:
    valid = invalid = 0
    with source.open(encoding="utf-8") as incoming, destination.open(
        "w", encoding="utf-8", newline=""
    ) as outgoing:
        writer = csv.writer(outgoing)
        writer.writerow(LogRecord.__dataclass_fields__)
        for line in incoming:
            record = parse_line(line)
            if record is None:
                invalid += 1
                continue
            writer.writerow(
                (record.timestamp, record.level, record.client, record.method,
                 record.path, record.status, record.duration_ms, record.request_id)
            )
            valid += 1
    return valid, invalid


if __name__ == "__main__":
    root = Path(__file__).parent
    print(parse_file(root / "sample.log", root / "parsed.csv"))
