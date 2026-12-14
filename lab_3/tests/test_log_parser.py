from log_parser import parse_line

GOOD = (
    "2026-12-01T10:20:30Z INFO client=192.168.1.15 method=GET "
    "path=/items status=200 duration_ms=13 "
    "request_id=123e4567-e89b-12d3-a456-426614174000"
)


def test_parse_valid() -> None:
    record = parse_line(GOOD)
    assert record is not None
    assert record.status == 200 and record.duration_ms == 13


def test_reject_invalid_ip() -> None:
    assert parse_line(GOOD.replace("192.168.1.15", "999.1.1.1")) is None


def test_reject_invalid_path() -> None:
    assert parse_line(GOOD.replace("/items", "/items?bad=1")) is None


def test_reject_invalid_request_id() -> None:
    assert parse_line(GOOD.replace("123e4567", "notuuid!")) is None
