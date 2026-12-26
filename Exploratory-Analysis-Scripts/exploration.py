import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.ticker import MultipleLocator, StrMethodFormatter

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "Data-Cleaning-Scripts")
)

from config import EXPLORE_DATA, FIGURES, TARGET

DOLLARS = StrMethodFormatter("${x:,.0f}")

RATING_COLUMNS = [
    "Exter_Qual", "Exter_Cond", "Bsmt_Qual", "Bsmt_Cond",
    "Heating_QC", "Kitchen_Qual", "Garage_Qual", "Garage_Cond"]

HEATMAP_COLUMNS = [
    "Lot_Area", "Overall_Qual", "Overall_Cond", "Year_Built",
    "Year_Remod_Add", "Exter_Qual", "Exter_Cond", "Bsmt_Qual", "Bsmt_Cond",
    "Bsmt_Unf_SF", "Total_Bsmt_SF", "Heating_QC", "1st_Flr_SF",
    "Gr_Liv_Area", "Full_Bath", "Bedroom_AbvGr", "Kitchen_AbvGr",
    "Kitchen_Qual", "TotRms_AbvGrd", "Garage_Yr_Blt", "Garage_Cars",
    "Garage_Area", "Garage_Qual", "Garage_Cond", "Mo_Sold", "Yr_Sold",
    "SalePrice", ]

def save(name):
    """
    Save the current figure to the figures folder
    """
    
    plt.tight_layout()
    plt.savefig(FIGURES / name, dpi=300)
    plt.close()

def plot_histogram(df, column, binwidth=None, color="lightblue"):
    """
    Create a histogram for a given column in the DataFrame
    Parameters:
    df (pd.DataFrame): The input DataFrame
    column (str): The column name for which to create the histogram
    binwidth (int, optional): The width of the bins in the histogram. Defaults to 1.
    color (str, optional): The color of the histogram bars. Defaults to "lightblue"
    """
    with sns.axes_style("darkgrid"):  # gray background and grid lines
        plt.figure(figsize=(10, 8))
        sns.histplot(df[column], binwidth=binwidth, color=color)
        if column == TARGET:
                    plt.gca().xaxis.set_major_formatter(DOLLARS)
        plt.title(f"Ames Housing {column} Histogram")
        plt.xlabel(column)
        plt.ylabel("Frequency")
        save(f"{column}_histogram.png")

def plot_boxplot(df, column, color="lightblue"):
    """
    Create a box plot for a given column in the DataFrame
    Parameters:
    df (pd.DataFrame): The input DataFrame
    column (str): The column name for which to create the box plot
    color (str, optional): The color of the box plot. Defaults to "lightblue"
    """

    with sns.axes_style("darkgrid"):  # gray background, white lines
        fig, ax = plt.subplots(figsize=(10, 8))
    sns.boxplot(x=df[column], color=color)
    plt.gca().xaxis.set_major_locator(MultipleLocator(100_000))
    plt.gca().xaxis.set_major_formatter(DOLLARS)
    plt.title(f"Ames Housing {column} Box Plot")
    plt.xlabel(column)
    save(f"{column}_boxplot.png")

def plot_scatterplot(df, x_column, y_column, color="turquoise"):
    """
    Create a scatter plot for two given columns in the DataFrame
    Parameters:
    df (pd.DataFrame): The input DataFrame
    x_column (str): The column name for the x-axis
    y_column (str): The column name for the y-axis
    color (str, optional): The color of the scatter points. Defaults to "turquoise"
    """
    with sns.axes_style("darkgrid"):  # gray background and grid lines
        plt.figure(figsize=(10, 8))
        plt.scatter(df[x_column], df[y_column], marker="x", 
                    color=color, alpha = 0.5)
        if y_column == TARGET:
            plt.gca().yaxis.set_major_formatter(DOLLARS)
        plt.title(f"{x_column} vs. {y_column}")
        plt.xlabel(x_column)
        plt.ylabel(y_column)
        plt.xlim(0, 6300)
        plt.gca().xaxis.set_major_locator(MultipleLocator(500))
        plt.ylim(0, 830_000)
        save(f"{x_column}_vs_{y_column}.png")


def main():
    FIGURES.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(EXPLORE_DATA)

    plot_histogram(df, "SalePrice", binwidth=20_000, color="lightblue")
    plot_boxplot(df, "SalePrice", color="lightblue")
    plot_scatterplot(df, "Gr_Liv_Area", "SalePrice", color="teal")

if __name__ == "__main__":
    main()
