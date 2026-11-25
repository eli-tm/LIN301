import pandas as pd
import os

sg2p = ["thee", "thou", "thine", "theeself"]    # a list of the target pronouns
def has_2p(cell):
    for word in cell.split():   # splits each word in each cell of a spreadsheet
        if word in sg2p:        # if the word is one of the target pronouns
            return True         
    return False

# opening the .csv files
def lase_csvdf(file):
    df = pd.read_csv(file, usecols = lambda s: not (s=="" or ("Unnamed") in s)) # deletes unnamed columns
    df = df.dropna(subset=["LASE"]).astype("str")  # gets rid of the notes at the bottom of each spreadsheet
    df = df.fillna("")  # replace NaN with empty strings
    df = df.set_index("LASE")   # set the index to the INF numbers for merging
    all_sg2p = df.map(has_2p).any()     # searches for all second person singular pronouns
    return df[all_sg2p[all_sg2p].keys()]    # returns a df with only the collumns containing the target pronouns

dfs = []
for file in os.listdir("raw_lase"):     # loops through all the .csv files in the folder
    dfs.append(lase_csvdf("raw_lase/" + file))  # creates the customized df and adds it to a list of dfs

lase_df = pd.merge(dfs[0], dfs[1], left_index=True, right_index=True, how="outer")  # merges the first 2 dfs to start
for df in dfs[2:]:
    lase_df = pd.merge(lase_df, df, left_index=True, right_index=True, how="outer") # merges each df in list together

lase_df.to_csv("project2_trainor_eli.csv", encoding="utf-8-sig")     # saves the master df as a new .csv and keeps the INF numbers as the index
