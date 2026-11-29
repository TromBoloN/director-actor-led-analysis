# Analysis report

Input: `movies.csv`, SHA-256 `addcc5390a8ebca83ff24f8b8de9341ca21ed8572931fd0a055b7c212d21e142`

## A. Original pipeline (as in manuscript)

Table I / Section III.A statistics

| Measure | Value |
|---|---|
| raw_rows | 7668 |
| cols | 15 |
| missing_star | 1 |
| generic_director | 31 |
| retained | 7636 |
| directors | 2946 |
| actors | 2797 |
| nodes | 5743 |
| edges | 6994 |
| weight_sum | 7636 |
| edges_w_gt1 | 449 |
| components | 796 |
| lcc_nodes | 3898 |
| lcc_edges | 5944 |
| lcc_share_of_nodes | 67.87% |
| density | 0.000849 |
| dir_median_deg | 1.0000 |
| act_median_deg | 1 |
| dir_deg1 | 1618 (54.92%) |
| act_deg1 | 1794 (64.14%) |
| dir_mean_deg | 2.37 |
| act_mean_deg | 2.50 |

Table II: top 5 lead actors by degree (betweenness: k=1000, seed=42)

| Lead actor | Degree | Strength | Betweenness |
|---|---|---|---|
| Nicolas Cage | 38 | 43 | 0.0449 |
| Bruce Willis | 32 | 34 | 0.0531 |
| Robert De Niro | 31 | 41 | 0.0396 |
| Tom Hanks | 28 | 41 | 0.0235 |
| Tom Cruise | 27 | 34 | 0.0339 |

Table III: top 5 directors by degree (betweenness: k=1000, seed=42)

| Director | Degree | Strength | Betweenness |
|---|---|---|---|
| Woody Allen | 21 | 38 | 0.0212 |
| Steven Spielberg | 21 | 27 | 0.0244 |
| Ridley Scott | 20 | 23 | 0.0361 |
| Joel Schumacher | 20 | 22 | 0.0236 |
| Ron Howard | 18 | 24 | 0.0190 |

Figure 1 data: top 10 lead actors by degree

| Lead actor | Degree | Strength | Betweenness |
|---|---|---|---|
| Nicolas Cage | 38 | 43 | 0.0449 |
| Bruce Willis | 32 | 34 | 0.0531 |
| Robert De Niro | 31 | 41 | 0.0396 |
| Tom Hanks | 28 | 41 | 0.0235 |
| Tom Cruise | 27 | 34 | 0.0339 |
| John Travolta | 27 | 31 | 0.0162 |
| Sylvester Stallone | 26 | 32 | 0.0249 |
| Jeff Bridges | 26 | 27 | 0.0171 |
| Robin Williams | 25 | 27 | 0.0267 |
| Matthew McConaughey | 25 | 25 | 0.0189 |

Top 3 by betweenness — actors: Bruce Willis, Nicolas Cage, Robert De Niro; directors: Ridley Scott, Steven Spielberg, Walter Hill

Heaviest ties: Clint Eastwood–Clint Eastwood (16); Woody Allen–Woody Allen (14); Dennis Dugan–Adam Sandler (8); Tim Burton–Johnny Depp (7); Martin Scorsese–Robert De Niro (6); Richard Donner–Mel Gibson (6)

## Duplicate screening

Rows sharing (name, year): 0

Names differing only by letter case after normalization: 0

## B. Final analysis reported in the article (after dedup + normalization, exact betweenness)

Table I / Section III.A statistics

| Measure | Value |
|---|---|
| raw_rows | 7668 |
| cols | 15 |
| missing_star | 1 |
| generic_director | 31 |
| retained | 7636 |
| exact_dup_rows_removed | 0 |
| title_year_dup_rows_removed | 0 |
| retained_after_dedup | 7636 |
| directors | 2946 |
| actors | 2797 |
| nodes | 5743 |
| edges | 6994 |
| weight_sum | 7636 |
| edges_w_gt1 | 449 |
| components | 796 |
| lcc_nodes | 3898 |
| lcc_edges | 5944 |
| lcc_share_of_nodes | 67.87% |
| density | 0.000849 |
| dir_median_deg | 1.0000 |
| act_median_deg | 1 |
| dir_deg1 | 1618 (54.92%) |
| act_deg1 | 1794 (64.14%) |
| dir_mean_deg | 2.37 |
| act_mean_deg | 2.50 |

Table II: top 5 lead actors by degree (betweenness: exact)

| Lead actor | Degree | Strength | Betweenness |
|---|---|---|---|
| Nicolas Cage | 38 | 43 | 0.0470 |
| Bruce Willis | 32 | 34 | 0.0515 |
| Robert De Niro | 31 | 41 | 0.0382 |
| Tom Hanks | 28 | 41 | 0.0256 |
| Tom Cruise | 27 | 34 | 0.0345 |

Table III: top 5 directors by degree (betweenness: exact)

| Director | Degree | Strength | Betweenness |
|---|---|---|---|
| Woody Allen | 21 | 38 | 0.0236 |
| Steven Spielberg | 21 | 27 | 0.0232 |
| Ridley Scott | 20 | 23 | 0.0371 |
| Joel Schumacher | 20 | 22 | 0.0277 |
| Ron Howard | 18 | 24 | 0.0193 |

Figure 1 data: top 10 lead actors by degree

| Lead actor | Degree | Strength | Betweenness |
|---|---|---|---|
| Nicolas Cage | 38 | 43 | 0.0470 |
| Bruce Willis | 32 | 34 | 0.0515 |
| Robert De Niro | 31 | 41 | 0.0382 |
| Tom Hanks | 28 | 41 | 0.0256 |
| Tom Cruise | 27 | 34 | 0.0345 |
| John Travolta | 27 | 31 | 0.0178 |
| Sylvester Stallone | 26 | 32 | 0.0235 |
| Jeff Bridges | 26 | 27 | 0.0177 |
| Robin Williams | 25 | 27 | 0.0238 |
| Matthew McConaughey | 25 | 25 | 0.0199 |

Top 3 by betweenness — actors: Bruce Willis, Nicolas Cage, Robert De Niro; directors: Ridley Scott, Joel Schumacher, Walter Hill

Heaviest ties: Clint Eastwood–Clint Eastwood (16); Woody Allen–Woody Allen (14); Dennis Dugan–Adam Sandler (8); Tim Burton–Johnny Depp (7); Martin Scorsese–Robert De Niro (6); Richard Donner–Mel Gibson (6)

## Sensitivity analysis (10 seeds, k=1000) vs exact betweenness

| Seed | ρ all | ρ dir | ρ act | Max abs err | Mean abs err | Top10 dir ∩ exact | Top10 act ∩ exact |
|---|---|---|---|---|---|---|---|
| 42 | 0.9896 | 0.9864 | 0.9925 | 0.0042 | 0.0003 | 10 | 8 |
| 2026 | 0.9887 | 0.9853 | 0.9919 | 0.0065 | 0.0003 | 10 | 8 |
| 1 | 0.9889 | 0.9856 | 0.9919 | 0.0038 | 0.0003 | 10 | 10 |
| 2 | 0.9898 | 0.9864 | 0.9928 | 0.0042 | 0.0003 | 9 | 9 |
| 3 | 0.9886 | 0.9851 | 0.9918 | 0.0068 | 0.0003 | 10 | 8 |
| 4 | 0.9890 | 0.9846 | 0.9928 | 0.0060 | 0.0003 | 9 | 9 |
| 5 | 0.9888 | 0.9855 | 0.9917 | 0.0047 | 0.0003 | 10 | 8 |
| 6 | 0.9887 | 0.9845 | 0.9924 | 0.0045 | 0.0003 | 9 | 9 |
| 7 | 0.9887 | 0.9856 | 0.9916 | 0.0051 | 0.0003 | 10 | 8 |
| 8 | 0.9892 | 0.9853 | 0.9927 | 0.0047 | 0.0003 | 9 | 7 |

Table IV: sampled (k=1000) vs exact betweenness across seeds

| Measure | Value |
|---|---|
| Spearman ρ with exact, all LCC nodes (mean; range) | 0.989; 0.989–0.990 |
| Spearman ρ with exact, directors (mean) | 0.985 |
| Spearman ρ with exact, lead actors (mean) | 0.992 |
| Spearman ρ between seeds, all nodes (mean; range; 45 pairs) | 0.980; 0.978–0.982 |
| Maximum absolute error (worst seed) | 0.0068 |
| Mean absolute error (all seeds) | 0.0003 |
| Top-10 overlap with exact, directors | 9–10 of 10 |
| Top-10 overlap with exact, lead actors | 7–10 of 10 |

Pairwise Spearman between seeds (all LCC nodes): mean 0.980, min 0.978, max 0.982 (45 pairs)

Seed 42 vs 2026: ρ all 0.981, dir 0.976, act 0.986; top-10 overlap dir 10/10, act 7/10

Top 10 by EXACT betweenness, with spread across seeds

| Role | Name | Exact | Mean (seeds) | SD | Min | Max |
|---|---|---|---|---|---|---|
| Actor | Bruce Willis | 0.0515 | 0.0513 | 0.0021 | 0.0472 | 0.0531 |
| Actor | Nicolas Cage | 0.0470 | 0.0468 | 0.0035 | 0.0402 | 0.0521 |
| Actor | Robert De Niro | 0.0382 | 0.0388 | 0.0035 | 0.0336 | 0.0447 |
| Actor | Tom Cruise | 0.0345 | 0.0351 | 0.0016 | 0.0332 | 0.0379 |
| Actor | Denzel Washington | 0.0275 | 0.0259 | 0.0019 | 0.0237 | 0.0294 |
| Actor | Eddie Murphy | 0.0263 | 0.0269 | 0.0016 | 0.0242 | 0.0298 |
| Actor | Tom Hanks | 0.0256 | 0.0258 | 0.0017 | 0.0232 | 0.0285 |
| Actor | Arnold Schwarzenegger | 0.0249 | 0.0246 | 0.0013 | 0.0221 | 0.0261 |
| Actor | Matt Damon | 0.0246 | 0.0234 | 0.0020 | 0.0204 | 0.0267 |
| Actor | John Cusack | 0.0244 | 0.0246 | 0.0018 | 0.0225 | 0.0291 |
| Director | Ridley Scott | 0.0371 | 0.0367 | 0.0024 | 0.0325 | 0.0396 |
| Director | Joel Schumacher | 0.0277 | 0.0274 | 0.0019 | 0.0236 | 0.0302 |
| Director | Walter Hill | 0.0242 | 0.0242 | 0.0017 | 0.0213 | 0.0271 |
| Director | Woody Allen | 0.0236 | 0.0227 | 0.0008 | 0.0212 | 0.0245 |
| Director | Tony Scott | 0.0233 | 0.0228 | 0.0017 | 0.0205 | 0.0262 |
| Director | Steven Spielberg | 0.0232 | 0.0232 | 0.0020 | 0.0212 | 0.0275 |
| Director | Lasse Hallström | 0.0220 | 0.0226 | 0.0028 | 0.0189 | 0.0280 |
| Director | Oliver Stone | 0.0210 | 0.0210 | 0.0013 | 0.0186 | 0.0227 |
| Director | Ron Howard | 0.0193 | 0.0200 | 0.0011 | 0.0190 | 0.0216 |
| Director | Rob Reiner | 0.0183 | 0.0190 | 0.0011 | 0.0172 | 0.0215 |
