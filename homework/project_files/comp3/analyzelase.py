import pandas as pd

lase_df = pd.read_csv("../comp2/project2_trainor_eli.csv", skiprows = lambda x: x in [1,2,3,4,5]) # skips the cont'd rows
lase_df = lase_df.fillna("") # fills NaN with empty strings
lase_df = lase_df.set_index("LASE") # sets the index to the INF numbers
print(lase_df.head())

sg2p = ["thee", "thou", "thine", "theeself"] 


def filter_2sg(index):
  dict = {}
  for cell in index:
    for word in cell.split(): 
      if word in sg2p: 
        if word in dict:       
          dict[word] += 1
        else:
          dict[word] = 1       
  return dict

import numpy as np
osg_npy = only_sg.to_numpy(dtype=str, na_value="")
list(osg_npy)


def series_simp(inf):
  series = pd.Series(data=None, index=tinf, dtype=str).fillna("")
  string = ""
  for cell in inf:
    string = string + ", " + cell
  series[inf] = string
  return series

only_sg.apply(series_simp)
