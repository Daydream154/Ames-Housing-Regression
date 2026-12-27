"""Helpers shared by the two data preparation scripts."""
import re

import pandas as pd

from config import QUALITY, RAW_DATA

QUALITY_SCORES = {"Ex": 5, "Gd": 4, "TA": 3, "Fa": 2, "Po": 1}

def standardize_name(name):
    """'Gr Liv Area' -> 'Gr_Liv_Area'."""
    return re.sub(r"[^0-9A-Za-z]+", "_", name.strip()).strip("_")


def load_single_family():
    raw = pd.read_csv(RAW_DATA).rename(columns=standardize_name)
    return raw[raw["Bldg_Type"] == "1Fam"]


def encode_scores(df):
    """Convert quality ratings to 1-5 (0 means missing / no basement)."""
    df = df.copy()
    for col in QUALITY:
        df[col] = df[col].map(QUALITY_SCORES).fillna(0).astype(int)
    return df
