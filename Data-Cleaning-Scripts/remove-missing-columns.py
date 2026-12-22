import pandas as pd
ames = pd.read_csv(r'C:\Users\Tahmid\Ames-Housing-Regression\Ames-Data\AmesHousing1Family.csv')

def zero_count(df):
    """
    Function to count the number of zero values in each column of a DataFrame.
    
    Parameters:
    df (pd.DataFrame): The input DataFrame.
    
    Returns:
    pd.Series: A Series containing the count of zero values for each column.
    """
    return (df.select_dtypes(include="number")  # Select only numeric columns
            .eq(0)  # Check for equality with zero
            .sum()  # Sum the boolean values to get counts
            .reindex(df.columns, fill_value=0))  # Reindex to include all columns, filling missing with 0

missing_counts = ames.isna().sum()
zero_counts = zero_count(ames)
true_missing_counts = missing_counts + zero_counts
true_missing_perc = round((true_missing_counts) / len(ames) * 100, 2) 
true_missing_perc = true_missing_perc[true_missing_perc > 0].sort_values(ascending=False)

columns_to_drop = true_missing_perc[true_missing_perc > 10].index  #removing variables with more than 10% true missing values
ames = ames.drop(columns=columns_to_drop)
ames.to_csv(r'C:\Users\Tahmid\Ames-Housing-Regression\Ames-Data\AmesHousingCleaned.csv', 
            index=False)