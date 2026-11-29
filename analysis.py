"""Director-lead-actor bipartite network analysis (reproducible version).

Usage: python analysis.py path/to/movies.csv [out_dir]
Writes report.md (all statistics and Tables I-IV), figure1.png and environment.txt
to out_dir (default: results/).
"""
import hashlib
import platform
import sys
import unicodedata
from pathlib import Path
from statistics import mean, median, stdev

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import pandas as pd
import scipy
from scipy.stats import spearmanr

GENERIC_DIRECTORS = {"Director", "Directors"}
SEEDS = [42, 2026, 1, 2, 3, 4, 5, 6, 7, 8]
K = 1000


def load(path):
    df = pd.read_csv(path)
    raw = len(df)
    for c in ("name", "director", "star"):
        df[c] = df[c].astype("string").str.strip()
    n_missing_star = int(df["star"].isna().sum())
    df = df[df["star"].notna()]
    n_generic = int(df["director"].isin(GENERIC_DIRECTORS).sum())
    df = df[~df["director"].isin(GENERIC_DIRECTORS) & df["director"].notna()]
    return df, {"raw_rows": raw, "cols": df.shape[1], "missing_star": n_missing_star,
                "generic_director": n_generic, "retained": len(df)}


def normalize(s):
    return " ".join(unicodedata.normalize("NFKC", s).split())


def build(df):
    G = nx.Graph()
    for d, a in zip(df["director"], df["star"]):
        u, v = ("D", d), ("A", a)
        if G.has_edge(u, v):
            G[u][v]["weight"] += 1
        else:
            G.add_edge(u, v, weight=1)
    return G


def summary(G):
    D = [n for n in G if n[0] == "D"]
    A = [n for n in G if n[0] == "A"]
    comps = list(nx.connected_components(G))
    lcc = G.subgraph(max(comps, key=len)).copy()
    deg = dict(G.degree())
    d1, a1 = sum(deg[n] == 1 for n in D), sum(deg[n] == 1 for n in A)
    return lcc, {
        "directors": len(D), "actors": len(A), "nodes": G.number_of_nodes(),
        "edges": G.number_of_edges(),
        "weight_sum": sum(w for *_, w in G.edges(data="weight")),
        "edges_w_gt1": sum(1 for *_, w in G.edges(data="weight") if w > 1),
        "components": len(comps), "lcc_nodes": lcc.number_of_nodes(), "lcc_edges": lcc.number_of_edges(),
        "lcc_share_of_nodes": f"{100 * lcc.number_of_nodes() / G.number_of_nodes():.2f}%",
        "density": f"{G.number_of_edges() / (len(D) * len(A)):.6f}",
        "dir_median_deg": median(deg[n] for n in D), "act_median_deg": median(deg[n] for n in A),
        "dir_deg1": f"{d1} ({100 * d1 / len(D):.2f}%)", "act_deg1": f"{a1} ({100 * a1 / len(A):.2f}%)",
        "dir_mean_deg": f"{mean(deg[n] for n in D):.2f}", "act_mean_deg": f"{mean(deg[n] for n in A):.2f}",
    }


def top(G, bc, role, n=5):
    nodes = [v for v in G if v[0] == role]
    s = dict(G.degree(weight="weight"))
    nodes.sort(key=lambda v: (-G.degree(v), -s[v], v[1]))
    return [(v[1], G.degree(v), s[v], bc.get(v)) for v in nodes[:n]]


def top_by_bc(bc, role, n=10):
    return [v for v, _ in sorted(((v, x) for v, x in bc.items() if v[0] == role), key=lambda t: -t[1])[:n]]


def table(rows, header):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(f"{c:.4f}" if isinstance(c, float) else str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def section(title, G, cleaning, md, exact=False):
    lcc, s = summary(G)
    if exact:
        bc, label = nx.betweenness_centrality(lcc, normalized=True), "exact"
    else:
        bc, label = nx.betweenness_centrality(lcc, k=min(K, len(lcc)), normalized=True, seed=42), "k=1000, seed=42"
    md.append(f"## {title}\n")
    md.append("Table I / Section III.A statistics\n")
    md.append(table([(k, v) for k, v in {**cleaning, **s}.items()], ["Measure", "Value"]) + "\n")
    md.append(f"Table II: top 5 lead actors by degree (betweenness: {label})\n")
    md.append(table(top(G, bc, "A"), ["Lead actor", "Degree", "Strength", "Betweenness"]) + "\n")
    md.append(f"Table III: top 5 directors by degree (betweenness: {label})\n")
    md.append(table(top(G, bc, "D"), ["Director", "Degree", "Strength", "Betweenness"]) + "\n")
    md.append("Figure 1 data: top 10 lead actors by degree\n")
    md.append(table(top(G, bc, "A", 10), ["Lead actor", "Degree", "Strength", "Betweenness"]) + "\n")
    md.append("Top 3 by betweenness — actors: " + ", ".join(v[1] for v in top_by_bc(bc, "A", 3))
              + "; directors: " + ", ".join(v[1] for v in top_by_bc(bc, "D", 3)) + "\n")
    heavy = sorted(G.edges(data="weight"), key=lambda e: -e[2])[:6]
    md.append("Heaviest ties: " + "; ".join(f"{u[1] if u[0]=='D' else v[1]}–{v[1] if v[0]=='A' else u[1]} ({w})"
                                             for u, v, w in heavy) + "\n")
    return lcc, bc


def figure1(G, path):
    rows = top(G, {}, "A", 10)
    fig, ax = plt.subplots(figsize=(6, 3.5))
    bars = ax.barh([r[0] for r in rows][::-1], [r[1] for r in rows][::-1], color="#4c72b0")
    ax.bar_label(bars, padding=3)
    ax.set_xlim(0, rows[0][1] * 1.1)  
    ax.set_xlabel("Degree (distinct directors)")
    ax.set_title("Top 10 lead actors ranked by degree")
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)


def sensitivity(lcc, exact, md):
    nodes = list(lcc)
    runs = {s: nx.betweenness_centrality(lcc, k=K, normalized=True, seed=s) for s in SEEDS}

    def rho(a, b, role=None):
        ns = [n for n in nodes if role is None or n[0] == role]
        return spearmanr([a[n] for n in ns], [b[n] for n in ns])[0]

    md.append(f"## Sensitivity analysis ({len(SEEDS)} seeds, k={K}) vs exact betweenness\n")
    rows = []
    for s, bc in runs.items():
        err = [abs(bc[n] - exact[n]) for n in nodes]
        rows.append((s, rho(bc, exact), rho(bc, exact, "D"), rho(bc, exact, "A"), max(err), mean(err),
                     len(set(top_by_bc(bc, "D")) & set(top_by_bc(exact, "D"))),
                     len(set(top_by_bc(bc, "A")) & set(top_by_bc(exact, "A")))))
    md.append(table(rows, ["Seed", "ρ all", "ρ dir", "ρ act", "Max abs err", "Mean abs err",
                           "Top10 dir ∩ exact", "Top10 act ∩ exact"]) + "\n")
    pair = [rho(runs[a], runs[b]) for i, a in enumerate(SEEDS) for b in SEEDS[i + 1:]]
    col = lambda i: [r[i] for r in rows]
    md.append("Table IV: sampled (k=1000) vs exact betweenness across seeds\n")
    md.append(table([
        ("Spearman ρ with exact, all LCC nodes (mean; range)", f"{mean(col(1)):.3f}; {min(col(1)):.3f}–{max(col(1)):.3f}"),
        ("Spearman ρ with exact, directors (mean)", f"{mean(col(2)):.3f}"),
        ("Spearman ρ with exact, lead actors (mean)", f"{mean(col(3)):.3f}"),
        (f"Spearman ρ between seeds, all nodes (mean; range; {len(pair)} pairs)",
         f"{mean(pair):.3f}; {min(pair):.3f}–{max(pair):.3f}"),
        ("Maximum absolute error (worst seed)", f"{max(col(4)):.4f}"),
        ("Mean absolute error (all seeds)", f"{mean(col(5)):.4f}"),
        ("Top-10 overlap with exact, directors", f"{min(col(6))}–{max(col(6))} of 10"),
        ("Top-10 overlap with exact, lead actors", f"{min(col(7))}–{max(col(7))} of 10"),
    ], ["Measure", "Value"]) + "\n")
    md.append(f"Pairwise Spearman between seeds (all LCC nodes): mean {mean(pair):.3f}, "
              f"min {min(pair):.3f}, max {max(pair):.3f} ({len(pair)} pairs)\n")
    md.append(f"Seed 42 vs 2026: ρ all {rho(runs[42], runs[2026]):.3f}, dir {rho(runs[42], runs[2026], 'D'):.3f}, "
              f"act {rho(runs[42], runs[2026], 'A'):.3f}; top-10 overlap dir "
              f"{len(set(top_by_bc(runs[42], 'D')) & set(top_by_bc(runs[2026], 'D')))}/10, act "
              f"{len(set(top_by_bc(runs[42], 'A')) & set(top_by_bc(runs[2026], 'A')))}/10\n")
    rows = []
    for role in ("A", "D"):
        for v in top_by_bc(exact, role):
            xs = [runs[s][v] for s in SEEDS]
            rows.append(("Actor" if role == "A" else "Director", v[1], exact[v], mean(xs), stdev(xs), min(xs), max(xs)))
    md.append("Top 10 by EXACT betweenness, with spread across seeds\n")
    md.append(table(rows, ["Role", "Name", "Exact", "Mean (seeds)", "SD", "Min", "Max"]) + "\n")


def main():
    path = Path(sys.argv[1])
    out = Path(sys.argv[2] if len(sys.argv) > 2 else "results")
    out.mkdir(exist_ok=True)
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    md = [f"# Analysis report\n\nInput: `{path.name}`, SHA-256 `{sha}`\n"]

    df, cleaning = load(path)
    section("A. Original pipeline (as in manuscript)", build(df), cleaning, md)

    dup_mask = df.duplicated(subset=["name", "year"], keep=False)
    md.append(f"## Duplicate screening\n\nRows sharing (name, year): {int(dup_mask.sum())}\n")
    if dup_mask.any():
        md.append(table(df[dup_mask].sort_values(["name", "year"])[["name", "year", "director", "star"]]
                        .values.tolist(), ["name", "year", "director", "star"]) + "\n")
    df2 = df.copy()
    for c in ("name", "director", "star"):
        df2[c] = df2[c].map(normalize)
    before = len(df2)
    df2 = df2.drop_duplicates(subset=["name", "year", "director", "star"])
    exact_dups = before - len(df2)
    df2 = df2.drop_duplicates(subset=["name", "year"])
    clean2 = {**cleaning, "exact_dup_rows_removed": exact_dups,
              "title_year_dup_rows_removed": before - exact_dups - len(df2), "retained_after_dedup": len(df2)}
    names = pd.concat([df2["director"], df2["star"]]).drop_duplicates()
    case_clash = names.groupby(names.str.casefold()).filter(lambda g: len(g) > 1)
    md.append(f"Names differing only by letter case after normalization: {len(case_clash)}"
              + (f" ({', '.join(case_clash)})" if len(case_clash) else "") + "\n")
    G2 = build(df2)
    lcc2, exact = section("B. Final analysis reported in the article (after dedup + normalization, exact betweenness)",
                          G2, clean2, md, exact=True)
    figure1(G2, out / "figure1.png")

    sensitivity(lcc2, exact, md)

    env = (f"Python {platform.python_version()} ({platform.platform()})\nnetworkx {nx.__version__}\n"
           f"pandas {pd.__version__}\nscipy {scipy.__version__}\nmatplotlib {matplotlib.__version__}\n"
           f"input sha256 {sha}\n")
    (out / "environment.txt").write_text(env, encoding="utf-8")
    (out / "report.md").write_text("\n".join(md), encoding="utf-8")
    print(f"Wrote {out / 'report.md'}, {out / 'figure1.png'} and {out / 'environment.txt'}")


if __name__ == "__main__":
    main()
