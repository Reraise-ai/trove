#!/usr/bin/env python3
"""Hermes loads the plugin in its own venv, which has none of the PDF/OCR packages (they run as a subprocess in the system Python).
This test blocks pypdfium2, pikepdf, numpy, PIL and rapidocr, loads the backend like Hermes does, and checks that plugin.yaml does not
declare them (Hermes would try to resolve them together with its own pins and disable the plugin)."""
import importlib.abc
import importlib.util
import os
import re
import shutil
import sys
import tempfile
import warnings

warnings.filterwarnings("ignore")
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GESPERRT = ("pypdfium2", "pikepdf", "numpy", "PIL", "rapidocr_onnxruntime")


class Sperre(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path=None, target=None):
        if name.split(".")[0] in GESPERRT:
            raise ImportError("blocked for this test: " + name)


def main():
    yaml_text = open(os.path.join(REPO, "plugin", "plugin.yaml"), encoding="utf-8").read()
    deklariert = [z for z in yaml_text.splitlines() if re.match(r"\s*-\s*[\"']?(pypdfium2|pikepdf|numpy|pillow)\b", z, re.I)]
    assert not deklariert, "plugin.yaml declares packages that Hermes cannot resolve with its own pins: %r" % deklariert
    assert not re.search(r"^(python|pip)_dependencies\s*:", yaml_text, re.M), "plugin.yaml declares python_dependencies/pip_dependencies (Hermes resolves them)"
    assert not os.path.exists(os.path.join(REPO, "plugin", "pyproject.toml")), "plugin/pyproject.toml would be read by Hermes before plugin.yaml"
    for n in GESPERRT:
        assert n not in sys.modules, n + " was imported before the block"
    sys.meta_path.insert(0, Sperre())
    tmp = tempfile.mkdtemp(prefix="trove-ohnepdf-")
    try:
        plugin = os.path.join(tmp, "plugins", "reraise-trove")
        shutil.copytree(os.path.join(REPO, "plugin"), plugin, ignore=shutil.ignore_patterns("__pycache__"))
        os.environ["TROVE_DATEN"] = os.path.join(tmp, "data")
        os.environ["HOME"] = os.environ["USERPROFILE"] = os.path.join(tmp, "home")
        os.environ.pop("TROVE_KONFIG", None)
        os.makedirs(os.environ["HOME"])
        dash = os.path.join(plugin, "dashboard")
        spec = importlib.util.spec_from_file_location("hermes_dashboard_plugin_trove", os.path.join(dash, "plugin_api.py"))
        mod = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = mod
        spec.loader.exec_module(mod)
        for m in ("erkennung", "gesundheit", "lese_treppe", "verprobung", "wissenskarte"):  # what the backend loads in-process
            __import__(m)
        assert sys.modules["lese_treppe"].felder_aus_text("Rechnung Nr. 1\nGesamt 119,00 EUR") is not None
        from fastapi import FastAPI
        from fastapi.testclient import TestClient
        app = FastAPI()
        app.include_router(mod.router, prefix="/api/plugins/reraise-trove")
        r = TestClient(app).get("/api/plugins/reraise-trove/status")
        assert r.status_code == 200 and r.json()["ok"], r.text
        geladen = [n for n in GESPERRT if n in sys.modules]
        assert not geladen, "in-process code imported %s" % geladen
        print("ohne PDF-Pakete geladen ok")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(REPO, "tools"))
    main()
