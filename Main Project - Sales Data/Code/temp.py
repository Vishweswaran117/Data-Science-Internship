import pandas as pd
import os

current_dir = os.path.dirname(__file__)

csv_path = os.path.join(
    current_dir,
    "..",
    "Data",
    "salesdata.csv"
)

# Read tab-separated file
df = pd.read_csv(csv_path, sep='\t')

print("Dataset Loaded Successfully!\n")