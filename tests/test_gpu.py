from parsers.gpu_parser import parse_gpu_output


def test_parse_intel_gpu():

    sample_output = """
Slot: 0000:00:02.0
Class: VGA compatible controller
Vendor: Intel Corporation
Device: Device a7a8
SVendor: Example Manufacturer
SDevice: Example Device
Rev: 04

Slot: 0000:00:14.0
Class: USB controller
Vendor: Intel Corporation
Device: USB Controller
Rev: 01
"""

    result = parse_gpu_output(sample_output)

    assert result["gpu_count"] == 1

    gpu = result["devices"][0]

    assert gpu["vendor"] == "Intel Corporation"
    assert gpu["model"] == "Device a7a8"
    assert gpu["class"] == "VGA compatible controller"


def test_parse_nvidia_gpu():

    sample_output = """
Slot: 0000:01:00.0
Class: 3D controller
Vendor: NVIDIA Corporation
Device: GeForce RTX Example
Rev: a1
"""

    result = parse_gpu_output(sample_output)

    assert result["gpu_count"] == 1

    assert result["devices"][0]["vendor"] == "NVIDIA Corporation"


def test_ignore_non_gpu_devices():

    sample_output = """
Slot: 0000:00:14.0
Class: USB controller
Vendor: Intel Corporation
Device: USB Controller
"""

    result = parse_gpu_output(sample_output)

    assert result["gpu_count"] == 0


def test_empty_gpu_output():

    result = parse_gpu_output("")

    assert result["gpu_count"] == 0