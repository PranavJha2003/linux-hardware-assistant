import json


def parse_storage_output(raw_output: str) -> dict:
    """
    Parses lsblk JSON output into structured storage information.
    """

    try:
        data = json.loads(raw_output)

        devices = data.get("blockdevices", [])

        storage_devices = []

        def parse_device(device):

            device_type = device.get("type")

            # Exclude loop devices and other non-disk devices.
            if device_type == "disk":

                rotational = device.get("rota")
                transport = device.get("tran")
                name = device.get("name")

                if transport == "nvme" or (
                    name and name.startswith("nvme")
                ):
                    storage_type = "NVMe SSD"

                elif rotational == 0:
                    storage_type = "SSD"

                elif rotational == 1:
                    storage_type = "HDD"

                else:
                    storage_type = "Unknown"

                size_bytes = device.get("size")

                storage_devices.append({
                    "name": name,
                    "model": device.get("model"),
                    "size_bytes": size_bytes,
                    "size_gib": (
                        round(size_bytes / (1024 ** 3), 2)
                        if size_bytes is not None else None
                    ),
                    "type": storage_type,
                    "transport": transport,
                    "read_only": device.get("ro"),
                    "removable": device.get("rm")
                })

            # Recursively process partitions and child devices.
            for child in device.get("children") or []:
                parse_device(child)

        for device in devices:
            parse_device(device)

        return {
            "device_count": len(storage_devices),
            "devices": storage_devices
        }

    except (json.JSONDecodeError, TypeError, ValueError) as error:

        return {
            "error": f"Unable to parse storage information: {error}"
        }