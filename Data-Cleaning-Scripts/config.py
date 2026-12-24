"""Shared paths and column names."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DATA = ROOT / "Ames-Data" / "AmesHousingOriginal.csv"
EXPLORE_DATA = ROOT / "Ames-Data" / "ames_single_family.csv"
MODEL_DATA = ROOT / "Ames-Data" / "ames_model.csv"
FIGURES = ROOT / "outputs" / "figures"
PREDICTIONS = ROOT / "outputs" / "predictions.csv"

TARGET = "SalePrice"
QUALITY = ["Exter_Qual", "Bsmt_Qual", "Kitchen_Qual"]
# The eleven variables shortlisted from the correlation heat map
SHORTLIST = ["Overall_Qual", *QUALITY, "Total_Bsmt_SF", "1st_Flr_SF",
             "Gr_Liv_Area", "Full_Bath", "TotRms_AbvGrd", "Garage_Cars",
             "Garage_Area"]
# Outliers are removed one column at a time, in this order
OUTLIER_COLUMNS = [TARGET, "Garage_Area", "Gr_Liv_Area", "Total_Bsmt_SF"]
IMPUTE_COLUMNS = ["Total_Bsmt_SF", "Garage_Area"]
