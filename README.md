# Data Analysis of Hall A Using ROOT Applications in Jupyter

[![Launch on Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/camsonne/JLab-analysis-tutorials/main?urlpath=lab/tree/README.md)
[![Website](https://img.shields.io/badge/website-tutorials-blue)](https://camsonne.github.io/JLab-analysis-tutorials/)
[![Open uproot tutorial in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/camsonne/JLab-analysis-tutorials/blob/main/uproot.ipynb)

This repository continues the tutorials first written by high-school and SULI students in [JeffersonLab/JupyterAnalysis](https://github.com/JeffersonLab/JupyterAnalysis); the full history is kept here.

## Run the tutorials (no JLab account needed)

Read them as a website: **https://camsonne.github.io/JLab-analysis-tutorials/**

| Where | Who it is for | Notebooks that work | What you need |
|---|---|---|---|
| [mybinder.org](https://mybinder.org/v2/gh/camsonne/JLab-analysis-tutorials/main?urlpath=lab/tree/README.md) | Anyone, in the browser | All (ROOT C++, PyROOT, uproot) | Nothing. First start can take a few minutes; idle sessions stop after ~10 min and files are not saved. |
| [Google Colab](https://colab.research.google.com/github/camsonne/JLab-analysis-tutorials/blob/main/uproot.ipynb) | Anyone with a Google account | `uproot.ipynb`, `nps.ipynb` (Python only) | A Google account. |
| Your own computer | Students who want to keep working | All | `mamba env create -f binder/environment.yml`, or `pip install -r requirements.txt` for the uproot notebook only. |
| [JLab JupyterHub](https://jupyterhub.jlab.org) | JLab users | All | A JLab account. |

The notebooks find the data by themselves: on the JLab farm they read the full 1.5 GB replay file; anywhere else they use [`data/gmn_13747_tutorial_sample.root`](data/), a 1.4 MB copy of the same 31,213 events with only the 13 branches the tutorials use. Colab downloads it, and if that fails the notebooks stream the needed parts of the full file from hallaweb.jlab.org (see [`tutorial_data.py`](tutorial_data.py)). See [DEPLOYMENT.md](DEPLOYMENT.md) for how this is set up and the plan for a full online course.

Contents
* [Run the tutorials](#run-the-tutorials-no-jlab-account-needed)
* [Detectors](#detectors)
* [Jupyter](#jupyter)
* [ROOT](#root)
* [PyROOT](#pyroot)
* [Uproot](#uproot)
* [NPS: finding the π⁰](#nps-finding-the-π⁰)
* [References](#references)

## Detectors

In Hall A of Jefferson Labs, the exploration of deep-inelastic electron scattering is facilitated by two matching high-resolution spectrometers: BigBite and SuperBigBite. This repository contains Jupyter Notebook tutorials detailing data acquisition with the two spectrometers and data analysis using ROOT, PyROOT, and Uproot.

For an overview of the detectors, visit the <a href="main.ipynb">main.ipynb</a> notebook.

## Jupyter

Jefferson Lab employees and users often utilize Jupyter environments to analyze data with ROOT, facilitated by JLab's JupyterHub.

An introduction to some of the features of Jupyter Notebooks can be found in the <a href="markdown.ipynb">markdown.ipynb</a> notebook.

## ROOT

ROOT is a C++ data analysis framework created by CERN and commonly used by high energy physicists.

Our ROOT tutorial:  <a href="root.ipynb">root.ipynb</a>

Official ROOT documentation:  <a href="https://root.cern/">https://root.cern/</a>

## PyROOT

PyROOT creates bindings between Python and C++, allowing for the full funcionality of ROOT while in Python.

Our PyROOT tutorial:  <a href="pyroot.ipynb">pyroot.ipynb</a>

Official PyROOT documentation:  <a href="https://root.cern/manual/python/">https://root.cern/manual/python/</a>

## Uproot

Uproot is a Python library which enables the input and output of ROOT files directly in Python, removing the need for the ROOT framework.

Our Uproot tutorial:  <a href="uproot.ipynb">uproot.ipynb</a>

Official Uproot documentation:  <a href="https://uproot.readthedocs.io/en/latest/index.html">https://uproot.readthedocs.io/en/latest/index.html</a>

## NPS: finding the π⁰

A second experiment, in Hall C: the Neutral Particle Spectrometer (NPS) with the HMS. The notebook streams a 17 GB data file from hallaweb, selects events with a scattered electron and two photons, and reconstructs the π⁰ → γγ mass peak.

Our NPS tutorial:  <a href="nps.ipynb">nps.ipynb</a>

## References

* Jefferson Labs. (n.d.). HCAL-J OSP. SuperBigBite Documents. https://hallaweb.jlab.org/12GeV/SuperBigBite/documents/ERR2017/final/HCal_OSP.pdf

* Lee, S. W. (2019). On the limits of the hadronic energy resolution of calorimeters. 1162, 012043–012043. https://doi.org/10.1088/1742-6596/1162/1/012043

* Mack, D. (n.d.). Introduction to Detectors in  Nuclear Physics (By Jefferson Labs) [Slide show]. Summer Lecture Series, JLab. https://www.jlab.org/user_resources/pizza_seminars/2023/DMack.pdf

* Nandhu, & Nathaniel. (n.d.). GMn Experiment. Hallaweb.jlab.org. Retrieved July 18, 2023, from https://hallaweb.jlab.org/experiment/SBS/GMn/GMn_Website.html#detectors

* Particle Detectors at Accelerators (By Particle Data Group). (2023, May 25). https://pdg.lbl.gov/2023/web/viewer.html?file=../reviews/rpp2022-rev-particle-detectors-accel.pdf

* ROOT. (n.d.). Python Interface: PyROOT. CERN. 
https://root.cern/manual/python/