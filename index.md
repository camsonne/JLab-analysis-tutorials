---
title: Data Analysis with Jefferson Lab Hall A Data
short_title: Start here
---

These tutorials teach how physicists analyse experimental data, using real
data from the **GMn experiment in Hall A at Jefferson Lab**. In that experiment,
electrons scattered off nucleons, and two spectrometers, **BigBite** and
**Super BigBite**, detected the outgoing particles. You will look at what the
detectors recorded and learn the tools used to study it.

They were first written with high school and SULI students at Jefferson Lab.
No physics or programming background is assumed beyond high school.

## Learning path

1. **[The experiment](main.ipynb)**: the detectors (calorimeters, GEM
   trackers, Cherenkov, hodoscope) and what each one measures.
2. **[Jupyter and Markdown](markdown.ipynb)**: how to use a notebook.
3. **[Uproot](uproot.ipynb)**: read the data and plot it in Python with NumPy
   and Matplotlib. The easiest place to start coding; it runs anywhere.
4. **[PyROOT](pyroot.ipynb)**: the same analysis with ROOT, the framework used
   at CERN and Jefferson Lab, from Python. Includes selecting elastic
   scattering events with cuts.
5. **[ROOT C++](root.ipynb)**: ROOT in its native language.
6. **[Finding the π⁰ with NPS](nps.ipynb)**: a second experiment, in Hall C.
   Read a 17 GB file over the internet, select events with an electron and two
   photons, and reconstruct the π⁰ mass peak.

## Running the code

You can read every page here with its results. To run and change the code:

| Where | What you need | Notebooks |
|---|---|---|
| [mybinder.org](https://mybinder.org/v2/gh/camsonne/JLab-analysis-tutorials/main?urlpath=lab) | Nothing; opens in your browser. The first start can take a few minutes, and your changes are not saved. | All |
| [Google Colab](https://colab.research.google.com/github/camsonne/JLab-analysis-tutorials/blob/main/uproot.ipynb) | A Google account | Uproot, [NPS](https://colab.research.google.com/github/camsonne/JLab-analysis-tutorials/blob/main/nps.ipynb) |
| Your computer | Install [conda or mamba](https://conda-forge.org/download/), then `mamba env create -f binder/environment.yml` | All |
| [JLab JupyterHub](https://jupyterhub.jlab.org) | A Jefferson Lab account | All |

## The data

The notebooks use run 13747 of the GMn experiment: 31,213 events. The small
file that comes with the tutorials holds the 13 detector quantities used here
(1.4 MB). The full file, with all 829 quantities, is 1.5 GB and can be read
directly from the web without downloading it:

```python
import uproot
T = uproot.open("https://hallaweb.jlab.org/users/camsonne/SULI/hcal_gmn_fullreplay_13747_stream0_seg0_0.root")["T"]
```
