import pandas as pd

# opening the .csv files
def lase_csvdf(file):
    df = pd.read_csv(file)
    print(df.head())
    # print the collumn headers, rebuild df with collumn headers renamed 14_line_1, rename comments_1
    return df
lase_csvdf("raw_lase/LASE_p14.csv")

#lase_14 = pd.read_csv("raw_lase/LASE_p14.csv")
#lase_15 = pd.read_csv("raw_lase/LASE_p15.csv")
#lase_22 = pd.read_csv("raw_lase/LASE_p22.csv") # stand still wilt thou
#lase_25 = pd.read_csv("raw_lase/LASE_p25.csv")

#lase_df = pd.merge(lase_14, lase_15, on="Unnamed: 0", how="outer")

#print(lase_df.tail())
#lase_df.to_csv("lase_dataframe.csv", index=False, encoding="utf-8-sig")