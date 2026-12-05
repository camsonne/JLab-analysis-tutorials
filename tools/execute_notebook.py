#!/usr/bin/env python3
"""Run a tutorial notebook and save its outputs, so the website shows them.

    python3 tools/execute_notebook.py root.ipynb

ROOT canvases are saved as PNG images (a temporary ``%jsroot off`` cell is
added for the run and removed afterwards), because interactive JSROOT output
needs a live kernel. Students running the notebook still get JSROOT.
"""
import sys

import nbformat
from nbclient import NotebookClient

for path in sys.argv[1:]:
    nb = nbformat.read(path, as_version=4)
    kernel = nb.metadata.get("kernelspec", {}).get("name", "python3")
    uses_root = kernel == "root" or any(
        "import ROOT" in c.source for c in nb.cells if c.cell_type == "code")
    if uses_root:
        nb.cells.insert(0, nbformat.v4.new_code_cell("%jsroot off"))
    NotebookClient(nb, timeout=600, kernel_name=kernel,
                   resources={"metadata": {"path": "."}}).execute()
    if uses_root:
        nb.cells.pop(0)
    for cell in nb.cells:  # keep cell ids stable and drop run metadata noise
        cell.metadata.pop("execution", None)
    nbformat.write(nb, path)
    print("executed", path)
