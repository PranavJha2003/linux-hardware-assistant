import json


def parse_cpu_output(raw_output: str) -> dict:
    """
    Converts lscpu JSON output into structured CPU information.
    """

    try:
        data = json.loads(raw_output)

        cpu_details = {}

        for item in data.get("lscpu", []):
            key = item.get("field", "").strip().rstrip(":")
            value = item.get("data", "")

            if key:
                cpu_details[key] = value

        # Extract CPU information
        logical_cpus = cpu_details.get("CPU(s)")
        cores_per_socket = cpu_details.get("Core(s) per socket")
        sockets = cpu_details.get("Socket(s)")
        threads_per_core = cpu_details.get("Thread(s) per core")

        physical_cores = None

        if cores_per_socket and sockets:
            physical_cores = (
                int(cores_per_socket) * int(sockets)
            )

        return {
            "model": cpu_details.get("Model name"),
            "architecture": cpu_details.get("Architecture"),
            "logical_cpus": int(logical_cpus) if logical_cpus else None,
            "physical_cores": physical_cores,
            "threads_per_core": (
                int(threads_per_core)
                if threads_per_core else None
            ),
            "max_frequency_mhz": (
                float(cpu_details["CPU max MHz"])
                if cpu_details.get("CPU max MHz")
                else None
            ),
            "virtualization": cpu_details.get("Virtualization"),
        }

    except (json.JSONDecodeError, ValueError, TypeError) as error:
        return {
            "error": f"Unable to parse CPU information: {error}"
        }