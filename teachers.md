---
title: For teachers and contributors
---

## Using the tutorials in a class

- **A few students, or self-study:** send them to this site and the
  "Launch on Binder" button. Nothing to install.
- **A workshop with many students at once:** mybinder.org is a free shared
  service and may be slow when a whole class starts together. Ask students to
  install the environment beforehand (`binder/environment.yml`), use Colab for
  the uproot track, or run a JupyterHub for the event (for example
  [The Littlest JupyterHub](https://tljh.jupyter.org) with GitHub or Google
  login).
- **At Jefferson Lab:** the notebooks run unchanged on
  [JupyterHub](https://jupyterhub.jlab.org) and read the full data from the farm.

## Changing the tutorials

The source is on [GitHub](https://github.com/camsonne/JLab-analysis-tutorials).
Each page is a Jupyter notebook in the repository root.

- After changing a notebook, run it and save its outputs so this site shows the
  results: `python3 tools/execute_notebook.py root.ipynb`.
- If a lesson needs a detector quantity that is not in the sample file, add it
  to the list in `tools/make_public_sample.py`, run the script and commit the
  new `data/gmn_13747_tutorial_sample.root`.
- Every push to `main` rebuilds and publishes this site.
- To preview the site on your computer:

  ```bash
  pip install "jupyter-book>=2"
  jupyter book start
  ```
