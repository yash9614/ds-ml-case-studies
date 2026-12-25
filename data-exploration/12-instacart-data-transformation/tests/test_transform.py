# Placeholder tests: replace with real checks as the pipeline grows.
import importlib

def test_modules_import():
    assert importlib.import_module("src.load") is not None
    assert importlib.import_module("src.parse") is not None
    assert importlib.import_module("src.export") is not None
