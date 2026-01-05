import itertools
import pandas as pd

def generate_gametes(genotype):
    pairs = []
    for i in range(0, len(genotype), 2):
        pairs.append([genotype[i], genotype[i+1]])
    return [''.join(p) for p in itertools.product(*pairs)]

def punnett_square(parent1, parent2):
    g1 = generate_gametes(parent1)
    g2 = generate_gametes(parent2)

    data = [
        [''.join(sorted(a + b)) for b in g2]
        for a in g1
    ]

    # Internal unique index to satisfy pandas
    df = pd.DataFrame(
        data,
        index=range(len(g1)),
        columns=range(len(g2))
    )

    # Display labels exactly like textbook
    df.index = g1
    df.columns = g2

    return df

def calculate_percentage(df):
    flat = df.values.flatten()
    total = len(flat)

    result = {}
    for val in flat:
        result[val] = result.get(val, 0) + 1

    return {k: round(v * 100 / total, 2) for k, v in result.items()}
