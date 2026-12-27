"Building Exploratory Analysis Scripts for Ames Housing Dataset"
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
from utils import QUALITY_SCORES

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

def save(name, transparent=False):
    """
    Save the current figure to the figures folder
    """
    
    plt.tight_layout()
    output_path = FIGURES / name
    plt.savefig(output_path, dpi=300, transparent=transparent)
    plt.close()
    print(f"Saved plot to {output_path}")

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

def plot_correlation_heatmap(df):
    """
    Create a correlation heatmap for the specified columns in the DataFrame
    Parameters:
    df (pd.DataFrame): The input DataFrame
    """

    for col in RATING_COLUMNS:
        df[col] = df[col].map(QUALITY_SCORES).fillna(0)

    
    matrix_size = len(HEATMAP_COLUMNS)
    annotation_fontsize = max(6, 10 - (matrix_size - 10) * 0.33)
    plt.figure(figsize=(12, 10))
    sns.heatmap(df[HEATMAP_COLUMNS].corr(), annot=True, fmt=".2f", center=0,
        square=True, linewidths=0.15, linecolor="white",
        cmap=sns.blend_palette(["black", "orange", "red"],
        as_cmap=True), annot_kws={"color": "black", "fontsize": annotation_fontsize},
        cbar_kws={"shrink": 0.2, "aspect": 20})
    plt.gca().invert_yaxis()
    plt.gca().tick_params(axis="both", labelsize=9, length=0, colors="#444444")
    plt.xticks(rotation=45, ha="right")
    plt.title("Ames Correlation Heat Map")
    save("correlation_heatmap.png")

def main():
    FIGURES.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(EXPLORE_DATA)

    plot_histogram(df, "SalePrice", binwidth=20_000, color="lightblue")
    plot_boxplot(df, "SalePrice", color="lightblue")
    plot_scatterplot(df, "Gr_Liv_Area", "SalePrice", color="teal")
    plot_correlation_heatmap(df)

if __name__ == "__main__":
    main()
