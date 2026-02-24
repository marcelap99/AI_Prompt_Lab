import re
import pandas as pd

'''
# import re: re = Regular Expressions library
Used for pattern matching inside text
Helps find numbers inside strings
# import pandas as pd
Imports Pandas Library
Used for reading CSV, creating columns, sorting, etc
'''

df = pd.read_csv('prompt_runs.csv', on_bad_lines='skip')

'''
Read CSV, #df = pd.read_csv('prompt_runs.csv', on_bad_lines='skip')
Loads your logged data into a DataFrame
# on_bad_lines='skip' prevents crashes if a row is malformed
Now df contains:
| timestamp | prompt | response | human_rating | auto_evaluation |
'''

print(df.columns.tolist())

'''
Debug Print, #print(df.columns.tolist())
Prints column names as a Python list.
'''

def extract_scores(text):
    if pd.isna(text):
        return None, None, None, None
    
    nums = re.findall(r"\d+", text)
    if len(nums) >= 4:
        return map(int, nums[:4])
    return None, None, None, None

'''
Function: extract_scores(text), #def extract_scores(text):
This function: Takes one piece of AI evaluation text, Extracts numbers
Returns them as separate values
Handle Missing Data: if #pd.isna(text): return None, None, None, None
If the evaluation is missing (NaN):
Return four None values, Prevents errors
# pd.isna(text) is a function used to detect missing values (such as NaN, None, or NaT) 
within a given object. 
Extract Numbers #nums = re.findall(r"\d", text)
Ensure Enough Numbers, #if len(nums) >= 4:
You need at least 4 digits to assign: Accuracy, Clarity, Completeness, & Structure
Convert to Integers, #return map(int, nums[:4]), Takes first 4 digits
Converts each to integer, Returns a map object (iterator)
If Not Enough Numbers, #return None, None, None, None
'''

print(df.columns.tolist())

'''
Debug Print, #print(df.columns.tolist())
Prints column names as a Python list.
'''

df[["acc", "clar", "comp", "struct"]] = df["auto_evaluation"].apply(
    lambda x: pd.Series(extract_scores(x))
)

'''
Apply Extraction to Entire Column, #df[["acc", "clar", "comp", "struct"]] = df["auto_evaluation"].apply(lambda x: pd.Series(extract_scores(x)))
Select Column: #df["auto_evaluation"], Selects the column containing evaluation text.
Apply Function Row-by-Row: #.apply(lambda x: ...)

a lambda function is a small, anonymous function that is defined without a name. Unlike standard functions defined with the def keyword, lambdas are designed for short-lived, simple operations

For each row:, Take the evaluation text, Pass it to extract_scores()
Convert Tuple to Series, #pd.Series(extract_scores(x))

Assign to New Columns, #df[["acc", "clar", "comp", "struct"]] =
This creates 4 new columns:| acc | clar | comp | struct |
Now DataFrame has numeric score columns.
'''

cols = ["acc", "clar", "comp", "struct"]

'''
Ensure Numeric Type: #cols = ["acc", "clar", "comp", "struct"]

'''


df[cols] = df[cols].apply(pd.to_numeric, errors="coerce")

'''
# df[cols] = df[cols].apply(pd.to_numeric, errors="coerce")
'''

df["auto_total"] = df[["acc", "clar", "comp", "struct"]].sum(axis=1)

'''
Calculate Total Score: #df["auto_total"] = df[["acc", "clar", "comp", "struct"]].sum(axis=1)
This sums across columns (row-by-row).
'''


print("\nBest Performing Prompts:\n")
print(df.sort_values("auto_total", ascending=False)[["prompt", "auto_total"]].head())

'''
Rank Best Prompts, #print(df.sort_values("auto_total", ascending=False)[["prompt", "auto_total"]].
# head()), This: Sorts highest scores first, Keeps only prompt + auto_total, Shows top 5
'''


