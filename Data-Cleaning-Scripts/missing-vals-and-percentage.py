import pandas as pd
ames = pd.read_csv(r'C:\Users\Tahmid\Ames-Housing-Regression\Ames-Data\AmesHousing1Family.csv')

missing_counts = ames.isna().sum()
zero_counts = (
    ames.select_dtypes(include="number")
    .eq(0)
    .sum()
    .reindex(ames.columns, fill_value=0)
)

missing_summary = pd.DataFrame({
    "Missing Values": (missing_counts + zero_counts),
    "Missing Percentage": round((missing_counts + zero_counts) / len(ames) * 100, 2)
}).sort_values("Missing Percentage", ascending=False)

print(missing_summary.to_string())