import pandas as pd

ames = pd.read_csv(r'C:\Users\Tahmid\Ames-Housing-Regression\Ames-Data\AmesHousingOriginal.csv')
ames = ames[ames['Bldg Type'] == '1Fam']
ames.to_csv(r'C:\Users\Tahmid\Ames-Housing-Regression\Ames-Data\AmesHousing1Family.csv', 
            index=False)