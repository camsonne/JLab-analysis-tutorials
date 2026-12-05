"""Locate the tutorial ROOT file wherever the notebooks are running.

The notebooks use one GMn run (13747) from Hall A. This helper finds it in this
order, so the same notebook works on JLab JupyterHub, mybinder.org, Google Colab
or a laptop:

1. the path in the environment variable ``TUTORIAL_DATA`` (if it is set),
2. the full replay file on the JLab farm (``/lustre19/...``),
3. a copy already in the current folder or in ``data/``,
4. a download from the public URLs in ``DATA_URLS`` into ``data/``.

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

# Public copies, tried in order. The first is the small skim made with
# tools/make_public_sample.py and attached to a GitHub release; the second is
# the full file on hallaweb.
DATA_URLS = [
    "https://github.com/camsonne/JLab-analysis-tutorials/releases/download/data-v1/" + FILE_NAME,
    "https://hallaweb.jlab.org/users/camsonne/SULI/" + FULL_NAME,
]

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "data")


def _local_candidates():
    for folder in (os.getcwd(), HERE, DATA_DIR):
        for name in (FILE_NAME, FULL_NAME):
            yield os.path.join(folder, name)


def get_data_file(verbose=True):
    """Return a local path to the tutorial ROOT file, downloading it if needed."""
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
    errors = []
    for url in DATA_URLS:
        target = os.path.join(DATA_DIR, url.rsplit("/", 1)[-1])
        partial = target + ".part"
        try:
            if verbose:
                print("Downloading", url, "...")
            with urllib.request.urlopen(url, timeout=60) as resp, open(partial, "wb") as out:
                shutil.copyfileobj(resp, out)
            os.replace(partial, target)
            if verbose:
                print("Saved to", target)
            return target
        except Exception as exc:  # try the next mirror
            errors.append(f"{url}: {exc}")
            if os.path.exists(partial):
                os.remove(partial)

    raise RuntimeError(
        "Could not find or download the tutorial data. Download it by hand into "
        f"{DATA_DIR} or set TUTORIAL_DATA to its path.\n" + "\n".join(errors)
    )


if __name__ == "__main__":
    print(get_data_file())
