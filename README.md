# Mapping Cross-Genre Connectivity in the Tate Collection

This project analyzes the **Tate Collection** to study how the most prolific artists act as **bridges** between different artistic movements (genres) rather than remaining specialists in a single category. The methodology is inspired by a similar study on the MoMA Collection using network science and centrality metrics.

## Dataset

The analysis uses the **Tate Collection Metadata**, which includes:

- **CSV Files**
  - `artist_data.csv` — Artist metadata (name, gender, birth/death years)
  - `artwork_data.csv` — Artwork metadata (title, year, medium)
- **JSON Files**
  - Individual files (~70,000) containing detailed metadata including `Subject` and `Movement` tags.

**Access:**

- Official Tate GitHub Repository: [tategallery/collection](https://github.com/tategallery/collection)
- Kaggle version (cleaned dataset) for easy import into Python/Jupyter: [Tate Collection on Kaggle](https://www.kaggle.com/datasets/tate)

---

## Objective

- Identify the **prolific core** (top 25 artists by volume of work).
- Construct a **bipartite network**:
  - **Node Set A:** Artists
  - **Node Set B:** Artistic Movements/Genres
  - **Edges:** Artist has at least one work in a movement
- Calculate network metrics to understand connectivity:
  - **Degree Centrality** — Most productive artists across movements
  - **Betweenness Centrality** — "Bridge" artists connecting otherwise isolated movements
  - **Clustering Coefficient** — Specialists who remain confined to a single movement

---

## Methodology

1. **Data Extraction**
   - Load `artwork_data.csv` to find the prolific core.
   - Parse JSON metadata files for `Subject` and `Movement` using Python’s `json` and `os` libraries.

2. **Network Construction**
   - Use `NetworkX` to create a **bipartite graph** of Artists ↔ Movements.
   - Filter to the top 25 artists to reduce network complexity (avoiding "hairball" graphs).

3. **Network Analysis**
   - Calculate **Degree Centrality**, **Betweenness Centrality**, and **Clustering Coefficient**.
   - Identify **bridge artists** and **specialists**.

4. **Visualization**
   - Use `Matplotlib` and `nxviz` to generate:
     - Network diagrams
     - Circos plots
     - Heatmaps comparing volume of work (node size) vs connectivity (Betweenness Centrality)

       ![Bipartite Network](IMG/Bipartite.png)
       ![Interdisciplinary](IMG/Interdisciplinary.png)
       ![StackedBar Graph](IMG/Stacked_bar.png)

---

## Tools Used

- **Python Libraries**
  - `pandas` — Data wrangling
  - `json` & `os` — Metadata parsing
  - `networkx` — Network construction and metrics
  - `matplotlib` / `seaborn` / `nxviz` — Visualization
- **Data Science Concepts**
  - Bipartite networks
  - Centrality metrics
  - Structural connectivity analysis

---

## Research Questions

- To what extent do prolific artists act as **bridges** between different artistic movements?
- Are the most productive artists confined to a single movement (**specialists**) or do they connect multiple genres?
- Does the Tate Collection exhibit an **“Archival Paradox”**, where prolific artists are not necessarily the most interdisciplinary?

---

## Expected Outcome

- Identification of **bridge artists** analogous to Sol LeWitt in the MoMA study.
- Insights into the **structural glue** of the Tate Collection (e.g., genres acting as hubs).
- Visual network representations highlighting **inter-movement connectivity**.

---

## References

- Sadat Noorbaha, M. “Mapping Interdisciplinary Connectivity in the MoMA Collection”
- Tate Collection GitHub: [https://github.com/tategallery/collection](https://github.com/tategallery/collection)
