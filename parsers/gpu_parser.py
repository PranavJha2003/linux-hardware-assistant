def parse_gpu_output(raw_output: str) -> dict:
    """
    Parses lspci machine-readable output and extracts GPU devices.
    """

    try:
        devices = []

        blocks = raw_output.strip().split("\n\n")

        for block in blocks:

            device_info = {}

            for line in block.splitlines():

                if ":" not in line:
                    continue

                key, value = line.split(":", 1)

                device_info[key.strip()] = value.strip()

            device_class = device_info.get("Class", "")

            if device_class in [
                "VGA compatible controller",
                "3D controller",
                "Display controller"
            ]:

                devices.append({
                    "pci_address": device_info.get("Slot"),
                    "class": device_class,
                    "vendor": device_info.get("Vendor"),
                    "model": device_info.get("Device"),
                    "subsystem_vendor": device_info.get("SVendor"),
                    "subsystem_device": device_info.get("SDevice"),
                    "revision": device_info.get("Rev")
                })

        return {
            "gpu_count": len(devices),
            "devices": devices
        }

    except (ValueError, TypeError) as error:

        return {
            "error": f"Unable to parse GPU information: {error}"
        }