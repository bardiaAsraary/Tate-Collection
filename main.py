import os
import json
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from collections import defaultdict
import itertools

# ====================== PATHS ======================
base_dir = os.path.dirname(os.path.abspath(__file__))
artworks_dir = os.path.join(base_dir, "artworks")
csv_path = os.path.join(base_dir, "artwork_data.csv")

# ====================== LOAD CSV ======================
df = pd.read_csv(csv_path, sep=None, engine='python', on_bad_lines='skip')

artist_col = 'artist'
accession_col = 'accession_number'

# Top 25 artists
top_25_artists = df[artist_col].value_counts().head(25).index.tolist()
top_df = df[df[artist_col].isin(top_25_artists)]

# ====================== JSON MAPPING ======================
json_map = {}

for root, _, files in os.walk(artworks_dir):
    for file in files:
        if file.endswith(".json"):
            key = file.split('-')[0].lower()
            json_map[key] = os.path.join(root, file)

# ====================== SUBJECT EXTRACTION ======================
def extract_subjects(node):
    names = []
    if isinstance(node, dict):
        if 'name' in node:
            names.append(node['name'])
        if 'children' in node:
            for child in node['children']:
                names.extend(extract_subjects(child))
    elif isinstance(node, list):
        for item in node:
            names.extend(extract_subjects(item))
    return names

artist_subjects = defaultdict(set)

for _, row in top_df.iterrows():
    artist = str(row[artist_col]).strip()
    accession = str(row[accession_col]).strip().lower()

    if accession in json_map:
        with open(json_map[accession], 'r', encoding='utf-8') as f:
            data = json.load(f)

        subjects = extract_subjects(data.get('subjects', {}))
        artist_subjects[artist].update(subjects)

# ====================== BUILD GRAPH ======================
G = nx.Graph()

artists = list(artist_subjects.keys())
subjects = set()

for subs in artist_subjects.values():
    subjects.update(subs)

G.add_nodes_from(artists, bipartite=0)
G.add_nodes_from(subjects, bipartite=1)

for artist, subs in artist_subjects.items():
    for sub in subs:
        G.add_edge(artist, sub)

print(f"Graph: {len(artists)} artists, {len(subjects)} subjects")

# ====================== FIGURE 1 (STACKED BAR) ======================
data_list = []

for artist in artists:
    for sub in artist_subjects[artist]:
        data_list.append({'Artist': artist, 'Subject': sub})

count_df = pd.DataFrame(data_list)

top_subjects = count_df['Subject'].value_counts().head(10).index
filtered_df = count_df[count_df['Subject'].isin(top_subjects)]

pivot = filtered_df.groupby(['Artist', 'Subject']).size().unstack(fill_value=0)
pivot = pivot.div(pivot.sum(axis=1), axis=0)

pivot.plot(kind='bar', stacked=True, figsize=(14, 8))
plt.title("Top Artists by Subject")
plt.tight_layout()
plt.savefig("figure1.png")
plt.show()

# ====================== FIGURE 2 (BIPARTITE CLEAN) ======================
# pos = {}

# for i, artist in enumerate(artists):
#     pos[artist] = (-1, i)

# for i, sub in enumerate(subjects):
#     pos[sub] = (1, i)

# plt.figure(figsize=(12, 10))
# nx.draw(G, pos, node_size=30, edge_color='gray', with_labels=False)

# nx.draw_networkx_labels(G, pos,
#     labels={a: a for a in artists},
#     font_size=8
# )

# plt.title("Bipartite Network")
# plt.savefig("figure2.png")
# plt.show()

# ====================== FIGURE 3 (ARTIST-ARTIST) ======================
# G2 = nx.Graph()
# G2.add_nodes_from(artists)

# for a1, a2 in itertools.combinations(artists, 2):
#     if artist_subjects[a1].intersection(artist_subjects[a2]):
#         G2.add_edge(a1, a2)

# plt.figure(figsize=(12, 10))
# pos = nx.spring_layout(G2, k=0.5)

# nx.draw(G2, pos, node_size=100, with_labels=True, font_size=7)
# plt.title("Artist-Artist Network")
# plt.savefig("figure3.png")
# plt.show()

# ====================== CENTRALITY ======================
deg = nx.degree_centrality(G)
bet = nx.betweenness_centrality(G)

artist_deg = {a: deg[a] for a in artists}
artist_bet = {a: bet[a] for a in artists}

top = sorted(artist_bet.items(), key=lambda x: x[1], reverse=True)[:10]

table = pd.DataFrame(top, columns=["Artist", "Betweenness"])
table["Degree"] = table["Artist"].map(artist_deg)

print(table)

print("✅ DONE")