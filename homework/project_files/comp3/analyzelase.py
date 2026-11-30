import pandas as pd

lase_df = pd.read_csv("../comp2/project2_trainor_eli.csv", skiprows = lambda x: x in [1,2,3,4,5]) # skips the cont'd rows
lase_df = lase_df.fillna("") # fills NaN with empty strings
lase_df = lase_df.set_index("LASE") # sets the index to the INF numbers
print(lase_df.head())

sg2p = ["thee", "thou", "thine", "theeself"] 
