import json

from parsers.cpu_parser import parse_cpu_output


def test_parse_cpu_output():

    sample_output = {
        "lscpu": [
            {"field": "Architecture:", "data": "x86_64"},
            {
                "field": "Model name:",
                "data": "13th Gen Intel(R) Core(TM) i5-13420H"
            },
            {"field": "CPU(s):", "data": "12"},
            {"field": "Thread(s) per core:", "data": "2"},
            {"field": "Core(s) per socket:", "data": "8"},
            {"field": "Socket(s):", "data": "1"},
            {"field": "CPU max MHz:", "data": "4600.0000"},
            {"field": "Virtualization:", "data": "VT-x"}
        ]
    }

    result = parse_cpu_output(json.dumps(sample_output))

    assert result["architecture"] == "x86_64"
    assert result["logical_cpus"] == 12
    assert result["physical_cores"] == 8
    assert result["threads_per_core"] == 2
    assert result["max_frequency_mhz"] == 4600.0


def test_invalid_json():

    result = parse_cpu_output("invalid json")

    assert "error" in result