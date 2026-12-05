#!/usr/bin/env python3
"""Make the small public data file used by the online tutorials.

The full replay file is 1.5 GB with 829 branches; the notebooks use 13 of them
(about 2 MB). This script copies just those branches into a new file with the
same tree name, branch names and "Ndata.*" counters, so every notebook, ROOT
C++ included, runs on it unchanged.

It needs only uproot and runs anywhere: by default it streams the needed
branches from hallaweb over HTTPS, so nothing large is downloaded.

    pip install uproot awkward aiohttp
    python3 tools/make_public_sample.py                     # from hallaweb
    python3 tools/make_public_sample.py -i /lustre19/...    # on the JLab farm

Then attach the output to a GitHub release tagged ``data-v1`` (the address
tutorial_data.py and root.ipynb use), or commit it under ``data/``.
"""
import argparse
import os

import uproot

SOURCE = ("https://hallaweb.jlab.org/users/camsonne/SULI/"
          "hcal_gmn_fullreplay_13747_stream0_seg0_0.root")
OUTPUT = "gmn_13747_tutorial_sample.root"

# Every branch the notebooks read. Add to this list when a lesson needs more.
BRANCHES = [
    "sbs.hcal.e", "sbs.hcal.x", "sbs.hcal.y",
    "bb.ps.e", "bb.ps.x",
    "bb.sh.e", "bb.sh.x", "bb.sh.y",
    "bb.tr.n", "bb.tr.vz", "bb.tr.r_x", "bb.tr.r_th",
    "e.kine.W2",
]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("-i", "--input", default=SOURCE, help="path or URL of the full file")
    ap.add_argument("-o", "--output", default=OUTPUT)
    ap.add_argument("-n", "--events", type=int, default=None,
                    help="number of events to keep (default: all)")
    args = ap.parse_args()

    # trust_env: honour http(s)_proxy settings, as on many campus networks.
    options = {"client_kwargs": {"trust_env": True}} if "://" in args.input else {}
    tree = uproot.open(args.input, **options)["T"]
    missing = [b for b in BRANCHES if b not in tree]
    if missing:
        raise SystemExit(f"Not in {args.input}: {missing}")
    data = tree.arrays(BRANCHES, entry_stop=args.events, how=dict)

    # Podd names the array counters "Ndata.<branch>"; keep that so TTree::Draw
    # expressions like "bb.tr.vz[0]" behave as on the original file.
    with uproot.recreate(args.output, compression=uproot.LZMA(7)) as out:
        out.mktree("T", {b: data[b].type for b in BRANCHES},
                   counter_name=lambda name: "Ndata." + name,
                   title=tree.title)
        out["T"].extend(data)

    print(f"Wrote {tree.num_entries if args.events is None else args.events} events, "
          f"{len(BRANCHES)} branches to {args.output} "
          f"({os.path.getsize(args.output) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
