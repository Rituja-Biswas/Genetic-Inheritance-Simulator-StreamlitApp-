import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder

def train_model():
    data = {
        "parent1": ["TT", "Tt", "tt"],
        "parent2": ["TT", "Tt", "tt"],
        "result": ["TT", "Tt", "tt"]
    }

    df = pd.DataFrame(data)

    le = LabelEncoder()
    df["p1"] = le.fit_transform(df["parent1"])
    df["p2"] = le.fit_transform(df["parent2"])
    df["res"] = le.fit_transform(df["result"])

    X = df[["p1", "p2"]]
    y = df["res"]

    model = DecisionTreeClassifier()
    model.fit(X, y)

    return model, le
