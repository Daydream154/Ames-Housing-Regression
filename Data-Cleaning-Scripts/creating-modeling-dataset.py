"""Building Data Cleaning Scripts for Ames Housing Dataset"""
import pandas as pd
from config import IMPUTE_COLUMNS, MODEL_DATA, OUTLIER_COLUMNS, QUALITY, EXPLORE_DATA
from utils import encode_scores

QUALITY_PREFIX = {"Exter_Qual": "ExtQual", "Bsmt_Qual": "BsmtQual",
                  "Kitchen_Qual": "KtchnQual"}
LEVELS = {"Ex": 5, "Gd": 4, "Avg": 3, "Fair": 2}
# Overall_Qual is rated 1-10; 1-2 is the reference group
OVERALL_BINS = {"Ex": [9, 10], "Gd": [7, 8], "Avg": [5, 6], 
                "Fair": [3, 4]}

def remove_outliers(df):
    """
    Apply the 1.5 * IQR rule one column at a time, keeping missing values
    Parameters:
        df (pandas.DataFrame): The input DataFrame
    Returns:
        pandas.DataFrame: The DataFrame with outliers removed
    """
    for col in OUTLIER_COLUMNS:
        q1, q3 = df[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        keep = df[col].isna() | ((df[col] > q1 - 1.5 * iqr) &
                                 (df[col] < q3 + 1.5 * iqr))
        print(f"{col}: removed {(~keep).sum()} outliers")
        df = df[keep]
    return df.copy()

def add_dummies(df):
    """
    Add dummy variables for quality ratings and overall quality bins
    Parameters:
        df (pandas.DataFrame): The input DataFrame
    Returns:
        pandas.DataFrame: The DataFrame with dummy variables added
    """
    for col in QUALITY:
        for label, score in LEVELS.items():
            df[f"{label}_{QUALITY_PREFIX[col]}"] = (df[col] == score).astype(int)
    for label, ratings in OVERALL_BINS.items():
        df[f"{label}_Ovr"] = df["Overall_Qual"].isin(ratings).astype(int)
    return df

def modeling_set(homes):
    """
    Create a modeling dataset of normal sales of one- and two-story homes, cleaned for regression
    Parameters:
        homes (pandas.DataFrame): The input DataFrame of homes
    Returns:
        pandas.DataFrame: The cleaned modeling dataset
    """
    keep = (homes["House_Style"].isin(["1Story", "2Story"]) &
            (homes["Sale_Condition"] == "Normal"))
    # Row order affects the train/test split, utilizing stable sort
    df = homes[keep].sort_values("House_Style", kind="stable")
    df = encode_scores(df)
    for col in IMPUTE_COLUMNS:
        df[col] = df[col].mask(df[col] == 0)
    print(f"\n{len(df)} homes before removing outliers")
    df = remove_outliers(df)
    for col in IMPUTE_COLUMNS:
        df[col] = df[col].fillna(round(df[col].mean(), 2))
    return add_dummies(df)

def main():
    model = modeling_set(pd.read_csv(EXPLORE_DATA))
    model.to_csv(MODEL_DATA, index=False)
    print(f"\nSaved {len(model)} rows to {MODEL_DATA}")

if __name__ == "__main__":
    main()