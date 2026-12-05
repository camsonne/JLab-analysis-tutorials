"""Locate the tutorial ROOT file wherever the notebooks are running.

The notebooks use one GMn run (13747) from Hall A. This helper finds it in this
order, so the same notebook works on JLab JupyterHub, mybinder.org, Google Colab
or a laptop:

1. the path in the environment variable ``TUTORIAL_DATA`` (if it is set),
2. the full replay file on the JLab farm (``/lustre19/...``),
3. the small sample in ``data/`` (it is in the repository, so Binder and a
   laptop clone already have it) or a copy in the current folder,
4. a download of that sample (1.4 MB) from GitHub into ``data/``
   (Google Colab only has the notebook, so it goes this way),
5. as a last resort, the URL of the full 1.5 GB file on hallaweb. Nothing is
   downloaded: ROOT and uproot stream just the branches a cell reads.

The sample holds all 31213 events but only the 13 branches the notebooks use;
see tools/make_public_sample.py.

Usage::

    from tutorial_data import get_data_file
    path = get_data_file()
"""
import os
import shutil
import urllib.request

FILE_NAME = "gmn_13747_tutorial_sample.root"
FULL_NAME = "hcal_gmn_fullreplay_13747_stream0_seg0_0.root"

JLAB_PATH = "/lustre19/expphy/volatile/halla/sbs/seeds/rootfiles/" + FULL_NAME

# The small sample made by tools/make_public_sample.py, kept in the repository.
SAMPLE_URL = ("https://raw.githubusercontent.com/camsonne/JLab-analysis-tutorials/main/data/"
              + FILE_NAME)
# The full replay file, read by streaming (never downloaded whole).
FULL_URL = "https://hallaweb.jlab.org/users/camsonne/SULI/" + FULL_NAME

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "data")


def _local_candidates():
    for folder in (os.getcwd(), HERE, DATA_DIR):
        for name in (FILE_NAME, FULL_NAME):
            yield os.path.join(folder, name)


def get_data_file(verbose=True):
    """Return a path (or, as a last resort, a URL) to the tutorial ROOT file.

    Open it with ``uproot.open(...)`` or ``ROOT.TFile.Open(...)``: both accept
    either a path or a URL.
    """
    override = os.environ.get("TUTORIAL_DATA")
    if override:
        return override

    if os.path.exists(JLAB_PATH):
        if verbose:
            print("Using the JLab farm copy:", JLAB_PATH)
        return JLAB_PATH

    for path in _local_candidates():
        if os.path.exists(path) and os.path.getsize(path) > 0:
            if verbose:
                print("Using local copy:", path)
            return path

    os.makedirs(DATA_DIR, exist_ok=True)
    target = os.path.join(DATA_DIR, FILE_NAME)
    partial = target + ".part"
    try:
        if verbose:
            print("Downloading the tutorial sample (1.4 MB) ...")
        with urllib.request.urlopen(SAMPLE_URL, timeout=60) as resp, open(partial, "wb") as out:
            shutil.copyfileobj(resp, out)
        os.replace(partial, target)
        if verbose:
            print("Saved to", target)
        return target
    except Exception as exc:
        if os.path.exists(partial):
            os.remove(partial)
        if verbose:
            print(f"Could not download the sample ({exc}).")
            print("Streaming the full file from hallaweb instead:", FULL_URL)
        return FULL_URL

if __name__ == "__main__":
    print(get_data_file())
