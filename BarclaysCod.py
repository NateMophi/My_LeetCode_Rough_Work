import numpy as np
import pandas as pd
from collections import Counter
# from random_clicks_generator import RandomClicksGenerator

table = pd.DataFrame([[115, 98, 123], [9885, 9902, 9877]])
def chi2_perm_test(cont_table):
    row1 = cont_table.iloc[0]
    row2 = cont_table.iloc[1]

    chi_r1, chi_r2 = 0,0
    # ones, zeros = 0,0

    np.random.seed(74)
    D = {}

    # Expected Vals
    D["expected"] = list()
    D["expected"].extend([np.mean(cont_table.iloc[0]), np.mean(cont_table.iloc[1])])

    # Chi2 Stats
    for i in row1:
        chi_r1 += np.sum((i - D["expected"][0])**2 / D["expected"][0])
    for j in row2:
        chi_r2 += np.sum((j - D["expected"][1])**2) / D["expected"][1]

    D["chi2_observed"] = chi_r1+chi_r2

    # Clicks Array
    clicks = []
    for w in range(np.sum(row1)):
        clicks.append(1)
    for z in range(np.sum(row2)):
        clicks.append(0)
    clicks = np.array(clicks)

    ## RCG
    # fuck = RandomClicksGenerator()
    # fuck.shuffled_clicks(clicks)
    np.random.shuffle(clicks)
    chunks = np.array_split(clicks, 3)
    data = []
    for i, chunk in enumerate(chunks, start=1):
        ones = np.sum(chunk==1)
        zeros = np.sum(chunk==0)
        data.append({"Chunk": i, "Ones": ones, "Zeros": zeros})
    chunks_df = pd.DataFrame(data).T
    chunks_df.columns = [f"Chunk_{i+1}" for i in range(len(chunks))]
    chunks_df_ones = chunks_df.iloc[1]
    chunks_df_zeros = chunks_df.iloc[2]

    chi_chunk_zeros, chi_chunk_ones = 0,0
    mean_clicks, mean_no_clicks = np.mean(chunks_df_ones), np.mean(chunks_df_zeros)
    for row in chunks_df_ones:
        chi_chunk_ones += np.sum((row-mean_clicks)**2 / mean_clicks)
    for row in chunks_df_zeros:
        chi_chunk_zeros += np.sum((row-mean_no_clicks)**2 / mean_no_clicks)
    return chi_chunk_zeros + chi_chunk_ones

print(chi2_perm_test(table))
