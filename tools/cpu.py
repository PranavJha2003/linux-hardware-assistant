import subprocess
import shutil

from parsers.cpu_parser import parse_cpu_output


def get_cpu_info():
    """
    Collects CPU information using the predefined lscpu utility.
    """

    executable = shutil.which("lscpu")

    if executable is None:
        return {
            "error": "lscpu utility is not installed."
        }

    try:
        result = subprocess.run(
            [executable, "--json"],
            capture_output=True,
            text=True,
            timeout=5,
            check=True,
            shell=False
        )

        return parse_cpu_output(result.stdout)

    except subprocess.TimeoutExpired:
        return {
            "error": "CPU inspection timed out."
        }

    except subprocess.CalledProcessError:
        return {
            "error": "Unable to execute lscpu."
        }

    except OSError:
        return {
            "error": "Operating system error while detecting CPU."
        }


if __name__ == "__main__":
    import json

    information = get_cpu_info()

    print(json.dumps(information, indent=4))