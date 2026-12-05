#!/usr/bin/env python3
"""Make the small public data file used by the online tutorials.

Run this once on a JLab machine with ROOT (ifarm or JupyterHub):

    python3 tools/make_public_sample.py            # all events
    python3 tools/make_public_sample.py -n 50000   # first 50k events

It keeps only the branches the notebooks use (plus the Podd "Ndata.*" counters
for the array branches), so the file keeps the original tree layout and every
notebook, ROOT C++ included, runs unchanged. Upload the output as an asset of a
GitHub release tagged ``data-v1`` (or put it on Zenodo and update DATA_URLS in
tutorial_data.py).
"""
import argparse
import os

import ROOT

SOURCE = ("/lustre19/expphy/volatile/halla/sbs/seeds/rootfiles/"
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
    ap.add_argument("-i", "--input", default=SOURCE)
    ap.add_argument("-o", "--output", default=OUTPUT)
    ap.add_argument("-n", "--events", type=int, default=-1,
                    help="number of events to keep (default: all)")
    args = ap.parse_args()

    fin = ROOT.TFile.Open(args.input)
    tree = fin.Get("T")
    tree.SetBranchStatus("*", 0)
    for name in BRANCHES:
        if not tree.GetBranch(name):
            raise SystemExit(f"Branch {name} is not in {args.input}")
        tree.SetBranchStatus(name, 1)
        if tree.GetBranch("Ndata." + name):
            tree.SetBranchStatus("Ndata." + name, 1)

    # LZMA (2xx): smallest file, and uproot reads it with no extra packages.
    fout = ROOT.TFile(args.output, "RECREATE", "", 207)
    out = tree.CloneTree(args.events)
    out.Write()
    n = out.GetEntries()
    fout.Close()

    print(f"Wrote {n} events, {len(BRANCHES)} branches to {args.output} "
          f"({os.path.getsize(args.output) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
