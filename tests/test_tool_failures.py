import subprocess

from tools import cpu, memory, storage, gpu


def test_cpu_utility_missing(monkeypatch):
    monkeypatch.setattr(cpu.shutil, "which", lambda name: None)

    result = cpu.get_cpu_info()

    assert "error" in result
    assert "not installed" in result["error"]


def test_storage_utility_missing(monkeypatch):
    monkeypatch.setattr(storage.shutil, "which", lambda name: None)

    result = storage.get_storage_info()

    assert "error" in result
    assert "not installed" in result["error"]


def test_gpu_timeout(monkeypatch):
    monkeypatch.setattr(gpu.shutil, "which", lambda name: "/usr/bin/lspci")

    def simulate_timeout(*args, **kwargs):
        raise subprocess.TimeoutExpired("lspci", 5)

    monkeypatch.setattr(gpu.subprocess, "run", simulate_timeout)

    result = gpu.get_gpu_info()

    assert "error" in result
    assert "timed out" in result["error"]


def test_memory_file_missing(monkeypatch):
    def simulate_missing_file(*args, **kwargs):
        raise FileNotFoundError

    monkeypatch.setattr("builtins.open", simulate_missing_file)

    result = memory.get_memory_info()

    assert "error" in result
    assert "not available" in result["error"]
