"""Building the exploration dataset from the original Ames data."""
from config import EXPLORE_DATA
from utils import encode_scores, load_single_family

def missing_percentages(df):
    """
    Function to find percentage of each column that is NA or 0, 
    greatest to lowest

    Parameters:
    df (pd.DataFrame): The input DataFrame

    Returns:
    pd.Series: The percentage of missing values for each column
    """
    pct = (df.isna() | (df == 0)).mean().mul(100).round(2)
    return pct[pct > 0].sort_values(ascending=False)

def fill_missing(df):
    """
    Function to fill missing values in the DataFrame

    Parameters:
    df (pd.DataFrame): The input DataFrame

    Returns:
    pd.DataFrame: The DataFrame with missing values filled
    """
    LEAVE_BLANK = ["Garage_Yr_Blt"]
    df = df.copy()
    numbers = df.select_dtypes("number").columns.difference(LEAVE_BLANK)
    categories = df.select_dtypes(exclude="number").columns
    df[numbers] = df[numbers].fillna(0)
    df[categories] = df[categories].fillna("NA")
    return df

def main():
    homes = load_single_family()
    missing = missing_percentages(homes)

    print(f"{len(homes)} single-family homes\n\nNA or 0 (%):")
    print(missing.to_string())

    dropped = missing[missing > 10].index
    print(f"\nDropping {len(dropped)} columns over 10%")

    fill_missing(homes.drop(columns=dropped)).to_csv(EXPLORE_DATA
        , index=False)
    print(f"\nSaved {EXPLORE_DATA}")

if __name__ == "__main__":
    main()