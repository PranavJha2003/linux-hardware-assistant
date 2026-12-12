from parsers.memory_parser import parse_memory_output


def get_memory_info():
    """
    Reads Linux memory statistics from /proc/meminfo.
    """

    try:

        with open("/proc/meminfo", "r") as file:
            raw_output = file.read()

        return parse_memory_output(raw_output)

    except FileNotFoundError:

        return {
            "error": "/proc/meminfo is not available."
        }

    except PermissionError:

        return {
            "error": "Permission denied while reading memory information."
        }

    except OSError:

        return {
            "error": "Unable to read system memory information."
        }


if __name__ == "__main__":

    import json

    information = get_memory_info()

    print(json.dumps(information, indent=4))