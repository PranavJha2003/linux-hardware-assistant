import json

from parsers.storage_parser import parse_storage_output


def test_parse_nvme_storage():

    sample_output = {
        "blockdevices": [
            {
                "name": "nvme0n1",
                "size": 512110190592,
                "type": "disk",
                "model": "Samsung SSD",
                "rota": False,
                "tran": "nvme",
                "fstype": None,
                "mountpoints": [None],
                "rm": False,
                "ro": False,
                "children": [
                    {
                        "name": "nvme0n1p1",
                        "size": 260000000,
                        "type": "part",
                        "model": None,
                        "rota": False,
                        "tran": None,
                        "fstype": "vfat",
                        "mountpoints": ["/boot/efi"],
                        "rm": False,
                        "ro": False
                    }
                ]
            }
        ]
    }

    result = parse_storage_output(json.dumps(sample_output))

    assert result["device_count"] == 1

    device = result["devices"][0]

    assert device["name"] == "nvme0n1"
    assert device["type"] == "NVMe SSD"
    assert device["transport"] == "nvme"
    assert device["size_bytes"] == 512110190592


def test_parse_hdd_storage():

    sample_output = {
        "blockdevices": [
            {
                "name": "sda",
                "size": 1000000000000,
                "type": "disk",
                "model": "Test HDD",
                "rota": True,
                "tran": "sata",
                "ro": False,
                "rm": False,
                "children": []
            }
        ]
    }

    result = parse_storage_output(json.dumps(sample_output))

    assert result["devices"][0]["type"] == "HDD"


def test_exclude_loop_devices():

    sample_output = {
        "blockdevices": [
            {
                "name": "loop0",
                "size": 100000,
                "type": "loop",
                "rota": False,
                "children": []
            }
        ]
    }

    result = parse_storage_output(json.dumps(sample_output))

    assert result["device_count"] == 0


def test_invalid_storage_json():

    result = parse_storage_output("invalid json")

    assert "error" in result