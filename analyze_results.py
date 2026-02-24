import pandas as pd

'''
# import pandas as pd
Imports the Pandas library, pd is just a nickname (alias).
Pandas is used for: Reading CSV files, Cleaning data, Sorting, Filtering, & Calculations.
This file depends entirely on Pandas to analyze your experiment results.
'''

df = pd.read_csv('prompt_runs.csv', on_bad_lines='skip')

'''
# Read the CSV File
# df = pd.read_csv('prompt_runs.csv', on_bad_lines='skip')
What this does: Reads your prompt_runs.csv file, Converts it into a DataFrame
Stores it in variable df
A DataFrame is basically a spreadsheet inside Python.
# on_bad_lines='skip'? If your CSV has: Formatting issues, 
Broken lines, Extra commas, Malformed entries
This tells Pandas: “Skip rows that cause errors instead of crashing.”
This makes your analysis more robust.
'''

df["human_rating"] = pd.to_numeric(df["human_rating"], errors="coerce")

'''
Convert Human Ratings to Numbers
# df["human_rating"] = pd.to_numeric(df["human_rating"], errors="coerce")
This is very important. 
Select a Column #df["human_rating"], Selects the human_rating column.
Convert to Numeric #pd.to_numeric(...), Converts values to numbers.
# errors="coerce": If conversion fails (like empty string or invalid text):
Instead of crashing, It converts the value to NaN (Not a Number)
That keeps the DataFrame clean.
'''

print("\nTop Rated Prompts:\n")
print(df.sort_values("human_rating", ascending=False)[["prompt", "human_rating"]].head())


'''
Print Header, #print("nTop Rated Prompts:n")
Just formatting output, #n = new line.
Sort and Display Results, #print(df.sort_values("human_rating", ascending=False)[["prompt", "human_rating"]].head())
This line does multiple operations in one chain.
Sort, #df.sort_values("human_rating", ascending=False)
Sorts rows by human_rating, Highest scores first
# ascending=False means descending order
Select Specific Columns, #[["prompt", "human_rating"]]
From the sorted DataFrame, keep only: prompt, human_rating
This hides other columns like response, timestamp, etc.
Get Top 5 Rows, #.head(), By default: Returns first 5 rows
'''
