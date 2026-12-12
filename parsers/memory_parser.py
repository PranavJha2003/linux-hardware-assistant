def parse_memory_output(raw_output: str) -> dict:
    """
    Parses /proc/meminfo and returns structured memory information.
    All memory values are converted from kB to bytes.
    """

    try:
        memory_data = {}

        for line in raw_output.splitlines():

            if ":" not in line:
                continue

            key, value = line.split(":", 1)

            parts = value.strip().split()

            if not parts:
                continue

            memory_data[key] = int(parts[0]) * 1024

        required_fields = [
            "MemTotal",
            "MemFree",
            "MemAvailable",
            "SwapTotal",
            "SwapFree"
        ]

        for field in required_fields:
            if field not in memory_data:
                return {
                    "error": f"Missing memory field: {field}"
                }

        total = memory_data["MemTotal"]
        free = memory_data["MemFree"]
        available = memory_data["MemAvailable"]

        swap_total = memory_data["SwapTotal"]
        swap_free = memory_data["SwapFree"]

        if total <= 0 or available > total or free > total:
            return {
                "error": "Invalid memory statistics."
            }

        used = total - available
        swap_used = swap_total - swap_free

        def to_gib(value):
            return round(value / (1024 ** 3), 2)

        return {
            "total_bytes": total,
            "used_bytes": used,
            "free_bytes": free,
            "available_bytes": available,
            "swap_total_bytes": swap_total,
            "swap_used_bytes": swap_used,

            "total_gib": to_gib(total),
            "used_gib": to_gib(used),
            "free_gib": to_gib(free),
            "available_gib": to_gib(available),
            "swap_total_gib": to_gib(swap_total),
            "swap_used_gib": to_gib(swap_used)
        }

    except (ValueError, TypeError) as error:

        return {
            "error": f"Unable to parse memory information: {error}"
        }