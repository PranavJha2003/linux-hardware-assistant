from tools.cpu import get_cpu_info
from tools.memory import get_memory_info
from tools.storage import get_storage_info
from tools.gpu import get_gpu_info


# Only these predefined functions can be executed.
TOOL_REGISTRY = {
    "get_cpu_info": get_cpu_info,
    "get_memory_info": get_memory_info,
    "get_storage_info": get_storage_info,
    "get_gpu_info": get_gpu_info
}


def get_available_tools():
    """
    Returns the names of all registered tools.
    """

    return list(TOOL_REGISTRY.keys())


def is_tool_allowed(tool_name: str) -> bool:
    """
    Checks whether a requested tool exists in the registry.
    """

    return tool_name in TOOL_REGISTRY