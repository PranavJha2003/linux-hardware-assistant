import subprocess
import shutil

from parsers.storage_parser import parse_storage_output


def get_storage_info():
    """
    Collects storage information using the lsblk utility.
    """

    executable = shutil.which("lsblk")

    if executable is None:
        return {
            "error": "lsblk utility is not installed."
        }

    command = [
        executable,
        "--json",
        "--bytes",
        "--output",
        "NAME,SIZE,TYPE,MODEL,ROTA,TRAN,FSTYPE,MOUNTPOINTS,RM,RO"
    ]

    try:

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=5,
            check=True,
            shell=False
        )

        return parse_storage_output(result.stdout)

    except subprocess.TimeoutExpired:

        return {
            "error": "Storage inspection timed out."
        }

    except subprocess.CalledProcessError:

        return {
            "error": "Unable to execute lsblk."
        }

    except OSError:

        return {
            "error": "Operating system error during storage detection."
        }


if __name__ == "__main__":

    import json

    information = get_storage_info()

    print(json.dumps(information, indent=4))