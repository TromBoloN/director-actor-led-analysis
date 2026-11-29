# Director–Lead Actor Collaboration Network

Analysis code for the article "Director–Lead Actor Collaboration Network Analysis Using Graph Theory and Centrality Measures" (Mulawarman University).

## Data

Download `movies.csv` from the Kaggle "Movie Industry" dataset (version 2):
https://www.kaggle.com/datasets/danielgrijalvas/movies

The file is not included here. Expected SHA-256:
`addcc5390a8ebca83ff24f8b8de9341ca21ed8572931fd0a055b7c212d21e142`

## Run

```
pip install -r requirements.txt
python analysis.py movies.csv results
```

## Output (`results/`)

- `report.md`: all statistics in the article. Section B holds Table I, Tables II–III (exact betweenness), the Figure 1 data, and Table IV. Section A shows the original single-seed (seed = 42) approximation for comparison.
- `figure1.png`: Figure 1, top 10 lead actors by degree.
- `environment.txt`: Python and library versions and the input file's SHA-256.

Tested with Python 3.12.2 on Windows 11.
