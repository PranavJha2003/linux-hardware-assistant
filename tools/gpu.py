import subprocess
import shutil

from parsers.gpu_parser import parse_gpu_output


def get_gpu_info():
    """
    Detects GPU devices using the lspci utility.
    """

    executable = shutil.which("lspci")

    if executable is None:
        return {
            "error": "lspci utility is not installed."
        }

    try:

        result = subprocess.run(
            [executable, "-D", "-vmm"],
            capture_output=True,
            text=True,
            timeout=5,
            check=True,
            shell=False
        )

        return parse_gpu_output(result.stdout)

    except subprocess.TimeoutExpired:

        return {
            "error": "GPU inspection timed out."
        }

    except subprocess.CalledProcessError:

        return {
            "error": "Unable to execute lspci."
        }

    except OSError:

        return {
            "error": "Operating system error during GPU detection."
        }


if __name__ == "__main__":

    import json

    information = get_gpu_info()

    print(json.dumps(information, indent=4))