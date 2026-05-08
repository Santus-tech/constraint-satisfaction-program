import networkx as nx
import matplotlib.pyplot as plt

def solve_and_draw(title, regions, borders, pos):
    G = nx.Graph()
    G.add_nodes_from(regions)
    G.add_edges_from(borders)

    color_map = {}
    available_colors = ['#ff9999', '#99ff99', '#9999ff', '#ffff99'] 

    for node in regions:
        neighbor_colors = {color_map[neigh] for neigh in G.neighbors(node) if neigh in color_map}
        for color in available_colors:
            if color not in neighbor_colors:
                color_map[node] = color
                break

    plt.figure(figsize=(10, 7))
    node_colors = [color_map.get(node, '#dddddd') for node in G.nodes()]
    
    nx.draw(G, pos, with_labels=True, node_color=node_colors, 
            node_size=2500, font_size=9, font_weight='bold', 
            edge_color='black', width=1.5)
    
    plt.title(title, fontsize=15)
    print(f"Showing {title}...")
    plt.show()

# --- (a) AUSTRALIA DATA (Now including Tasmania properly) ---
aust_regions = ['WA', 'NT', 'SA', 'Q', 'NSW', 'V', 'T']
aust_borders = [
    ('WA', 'NT'), ('WA', 'SA'), ('NT', 'SA'), ('NT', 'Q'),
    ('SA', 'Q'), ('SA', 'NSW'), ('SA', 'V'), ('Q', 'NSW'), ('NSW', 'V')
    # 'T' has no borders, but remains in aust_regions to be colored
]
aust_pos = {
    'WA': (0, 2), 'NT': (1, 3), 'SA': (1, 1), 'Q': (2, 3), 
    'NSW': (2.5, 1.5), 'V': (2, 0.5), 'T': (2.5, -0.5) 
}

# (b) NAIROBI DATA
nairobi_sub_counties = [
    "Westlands", "Dagoretti N", "Dagoretti S", "Kibra", "Lang'ata", 
    "Makadara", "Kamkunji", "Starehe", "Mathare", "Embakasi W", 
    "Embakasi S", "Embakasi C", "Embakasi E", "Embakasi N", 
    "Ruaraka", "Kasarani", "Roysambu"
]
nairobi_borders = [
    ("Westlands", "Dagoretti N"), ("Westlands", "Starehe"), ("Westlands", "Roysambu"),
    ("Dagoretti N", "Dagoretti S"), ("Dagoretti N", "Kibra"),
    ("Dagoretti S", "Lang'ata"), ("Kibra", "Lang'ata"),
    ("Starehe", "Kamkunji"), ("Starehe", "Mathare"), ("Starehe", "Ruaraka"),
    ("Mathare", "Ruaraka"), ("Mathare", "Kamkunji"),
    ("Kamkunji", "Makadara"), ("Makadara", "Embakasi S"), ("Makadara", "Embakasi W"),
    ("Embakasi W", "Embakasi C"), ("Embakasi W", "Embakasi N"),
    ("Embakasi N", "Kasarani"), ("Embakasi N", "Ruaraka"), ("Embakasi N", "Embakasi C"),
    ("Embakasi C", "Embakasi E"), ("Embakasi E", "Embakasi S"),
    ("Ruaraka", "Kasarani"), ("Kasarani", "Roysambu"), ("Lang'ata", "Embakasi S")
]
nairobi_pos = {
    "Westlands": (1, 5), "Dagoretti N": (0, 4), "Dagoretti S": (0, 2),
    "Kibra": (1, 3), "Lang'ata": (1, 1), "Makadara": (3, 2),
    "Kamkunji": (3, 3), "Starehe": (2, 4), "Mathare": (3, 5),
    "Embakasi W": (4, 3), "Embakasi S": (4, 1), "Embakasi C": (5, 2),
    "Embakasi E": (6, 1), "Embakasi N": (5, 4), "Ruaraka": (4, 5),
    "Kasarani": (5, 6), "Roysambu": (3, 6)
}

# EXECUTE
solve_and_draw("Task 2(a): Australia Map Coloring (T Included)", aust_regions, aust_borders, aust_pos)
solve_and_draw("Task 2(b): Nairobi Sub-County Map Coloring", nairobi_sub_counties, nairobi_borders, nairobi_pos)