# Taking the tutorials to students everywhere

The notebooks were written for high-school and SULI students on JLab JupyterHub.
Two things tied them to JLab, and neither was really JupyterHub itself:

1. **The data.** Every notebook opened
   `/lustre19/expphy/volatile/halla/sbs/seeds/rootfiles/hcal_gmn_fullreplay_13747_stream0_seg0_0.root`,
   which exists only on the JLab farm.
2. **The software.** ROOT is installed on JupyterHub, but not on a student's
   laptop, on Google Colab or on most school computers.

This repository now handles both, so the same notebooks run on JLab JupyterHub
and on free public services.

## What is in place

| File | What it does |
|---|---|
| `tutorial_data.py` | Finds the data file: the `TUTORIAL_DATA` variable if set, else the JLab farm path, else a local copy, else downloads a public copy into `data/`. Used by the PyROOT and uproot notebooks. |
| `root.ipynb` (first cell) | Same logic in C++: reads the farm file if it exists, otherwise `TFile::Open(url, "CACHEREAD")` downloads the public copy once. |
| `tools/make_public_sample.py` | Run on ifarm: copies only the 13 branches the notebooks use into a small file with the same tree layout. |
| `binder/environment.yml`, `binder/postBuild` | Conda-forge environment with ROOT, PyROOT, uproot and the ROOT C++ kernel. mybinder.org builds it from here, and it also works for a laptop install. |
| `requirements.txt` | Python-only environment for the uproot notebook (Colab, Kaggle, pip). |

## Still to do before it works for outside students

1. **Publish the data sample** (needs a JLab account):
   ```bash
   python3 tools/make_public_sample.py
   ```
   Then create a GitHub release in this repository tagged `data-v1` and attach
   `gmn_13747_tutorial_sample.root` to it. The URL in `tutorial_data.py` and
   `root.ipynb` already points there. Check with Hall A / the SBS collaboration
   that releasing this skim publicly is fine; a hallaweb copy of the full file is
   already public and is used as the fallback. For a citable, permanent copy,
   also deposit it on [Zenodo](https://zenodo.org) (gives a DOI) and add that
   URL to `DATA_URLS`.
2. **Merge to `main`** so the Binder and Colab badges point at working files.
3. **Try the Binder link once** to warm its cache and confirm the ROOT C++
   kernel shows up (`binder/postBuild` registers it if conda did not).

## Hosting options compared

| Option | Cost | ROOT C++ / PyROOT | Accounts | Limits | Use it for |
|---|---|---|---|---|---|
| **mybinder.org** | Free | Yes | None | Slow first start, ~1–2 GB RAM, idle timeout, nothing saved | "Click and try" for anyone; default link |
| **Google Colab** | Free | No (Python only) | Google | Some countries/schools block Google | uproot track |
| **JupyterLite** (runs in the browser, hosted on GitHub Pages) | Free | No | None | Python in WebAssembly; must check uproot/awkward work in Pyodide; data must be small | Offline-capable intro lessons, classrooms with poor connectivity |
| **Laptop install** (conda/mamba) | Free | Yes | None | Students must install software | Summer students, longer projects |
| **Own JupyterHub** (e.g. [The Littlest JupyterHub](https://tljh.jupyter.org) or Zero-to-JupyterHub on Kubernetes) with GitHub/Google/ORCID login | Server cost (a cloud VM for a class of ~30 is modest) | Yes | Login via GitHub, Google or ORCID, no JLab account | Someone must run it | Workshops and recurring courses where work must be saved |
| **JLab JupyterHub** | — | Yes | JLab account | | JLab users |

**Recommendation:** use mybinder.org as the default "launch" link, keep Colab for
the uproot track, and publish a course website (below). Add a self-hosted
JupyterHub with GitHub/ORCID login only when you run a live workshop and need
saved work and guaranteed capacity; mybinder.org is a shared community service
and not suited to 50 students starting at once.

## Making it a course rather than a set of notebooks

Suggestions for the content itself, roughly in order of value:

1. **A course website.** Build the notebooks into a static site with
   [Jupyter Book](https://jupyterbook.org) and publish it on GitHub Pages. Each
   page gets "launch on Binder / Colab" buttons, so students read in the browser
   and launch only when they want to run code. A GitHub Actions workflow can
   rebuild it on every push.
2. **A learning path.** Order the notebooks and add a short "start here" page:
   `main` (the physics and detectors) → `markdown` (using Jupyter) → `uproot`
   (Python, runs anywhere) → `pyroot` → `root` (C++). Starting with uproot means
   a student meets the easiest setup first.
3. **Exercises with checks.** After each section, add a short "your turn" cell
   (for example: "plot `bb.sh.e` only for events with one track") with the
   answer in a collapsed cell. Simple `assert` checks can tell students whether
   they got it right without a grader.
4. **Lighter pages.** `assets/` is 20 MB and some images are 2–3.5 MB; resizing
   them to ~200 KB each makes the site and Binder start faster for students on
   slow connections.
5. **Continuous testing.** A GitHub Actions job that runs the uproot and PyROOT
   notebooks against the sample file on every change catches broken lessons
   before students do.
6. **Licence and credit.** Add a licence (for example CC BY 4.0 for the text and
   BSD/MIT for code) so teachers elsewhere can reuse it, and a data citation for
   the GMn experiment.
7. **Translations.** Once the structure is stable, the markdown cells are easy
   to translate, which matters for "any student in the world".
