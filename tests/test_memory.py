from parsers.memory_parser import parse_memory_output


def test_parse_memory_output():

    sample_output = """
MemTotal:       16384000 kB
MemFree:         2400000 kB
MemAvailable:    6700000 kB
Buffers:          300000 kB
Cached:          3200000 kB
SwapTotal:       2097152 kB
SwapFree:         800000 kB
"""

    result = parse_memory_output(sample_output)

    assert result["total_bytes"] == 16384000 * 1024

    assert result["free_bytes"] == 2400000 * 1024

    assert result["available_bytes"] == 6700000 * 1024

    assert result["used_bytes"] == (16384000 - 6700000) * 1024

    assert result["swap_used_bytes"] == (2097152 - 800000) * 1024


def test_missing_memory_field():

    sample_output = """
MemTotal:       16384000 kB
MemFree:         2400000 kB
"""

    result = parse_memory_output(sample_output)

    assert "error" in result


def test_invalid_memory_data():

    sample_output = """
MemTotal: invalid kB
MemFree: 2400000 kB
MemAvailable: 6700000 kB
SwapTotal: 2097152 kB
SwapFree: 800000 kB
"""

    result = parse_memory_output(sample_output)

    assert "error" in result