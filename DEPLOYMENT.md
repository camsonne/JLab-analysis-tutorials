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
| `data/gmn_13747_tutorial_sample.root` | 1.4 MB copy of run 13747 (all 31,213 events, the 13 branches the notebooks use, same tree and branch names). Checked identical to the original, value by value. |
| `tutorial_data.py` | Finds the data: `TUTORIAL_DATA` if set → the JLab farm file → the sample in `data/` → download the sample from GitHub (Colab) → stream the full file from hallaweb. |
| `root.ipynb` (first cell) | Same order in C++. |
| `tools/make_public_sample.py` | Rebuilds the sample with uproot, streaming only the needed branches from hallaweb (or reading the farm copy). Add a branch to its list when a lesson needs it, rerun, commit. |
| `binder/environment.yml`, `binder/postBuild` | Conda-forge environment with ROOT, PyROOT, uproot and the ROOT C++ kernel, for mybinder.org or a laptop. |
| `requirements.txt` | Python-only environment for the uproot notebook (Colab, Kaggle, pip). |

### Streaming from hallaweb

`hallaweb.jlab.org` serves the full file (1.5 GB, 829 branches) with HTTP range
requests, so uproot and ROOT can read just the branches a cell uses. Measured
from a cloud machine: opening took 0.5 s and reading all 13 tutorial branches
(1.6 MB) about 1 s. Streaming is the fallback, and the way to give advanced
students the other 816 branches without a download:

```python
import uproot
T = uproot.open("https://hallaweb.jlab.org/users/camsonne/SULI/hcal_gmn_fullreplay_13747_stream0_seg0_0.root")["T"]
```

uproot needs `aiohttp` for this (in both environment files). In C++/PyROOT,
`TFile::Open("https://...")` needs a ROOT built with Davix, which conda-forge
ROOT is. Students behind a proxy may need
`uproot.open(url, client_kwargs={"trust_env": True})`.

## Still to do before it works for outside students

1. **Make the repository public** (Settings → General → Change visibility).
   Binder, Colab and the sample download from raw.githubusercontent.com only
   work on a public repository.
2. **Check with Hall A / SBS** that publishing this 13-branch sample is fine.
   The full file is already public on hallaweb.
3. **Try the Binder link once** to warm its cache and confirm the ROOT C++
   kernel shows up (`binder/postBuild` registers it if conda did not).
4. Optionally, deposit the sample on [Zenodo](https://zenodo.org) for a DOI so
   the dataset can be cited.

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

1. **A course website.** Done: `myst.yml` (Jupyter Book 2) builds the
   notebooks, `index.md` and `teachers.md` into a site, and
   `.github/workflows/deploy-book.yml` publishes it to
   https://camsonne.github.io/JLab-analysis-tutorials/ on every push to `main`.
   Pages show saved outputs; refresh them with `tools/execute_notebook.py`.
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
