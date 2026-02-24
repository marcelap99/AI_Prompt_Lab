import os
from openai import OpenAI
from dotenv import load_dotenv
import pandas as pd
from datetime import datetime

'''
import os
Lets Python interact with your operating system
Used here to read environment variables (your API key)

from openai import OpenAI
Imports the OpenAI client class
This is what allows your program to talk to the AI model

from dotenv import load_dotenv
Loads variables from the .env file into your system
Keeps secrets (like API keys) out of your code

import pandas as pd
Pandas = data analysis library
Used here to store prompt runs into a CSV file

from datetime import datetime
Allows you to record timestamps
Useful for tracking when each prompt was tested

'''

# SETUP — Connecting to the AI, Load API key

load_dotenv()

'''
load_dotenv()
Reads the .env file
Makes OPENAI_API_KEY available to Python
'''

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

'''
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
os.getenv() pulls the key from memory
Creates an OpenAI client object called client
This object is used later to send AI requests
'''

LOG_FILE = "prompt_runs.csv"

'''
LOG_FILE = "prompt_runs.csv"
Sets the file name where results will be saved
'''

def run_prompt(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    return response.choices[0].message.content

'''
FUNCTION: run_prompt(prompt),Defines a function that sends the users prompt to the AI
response = client.chat.completions.create(
Calls the AI chat model
model="gpt-4o-mini",
Specifies which AI model to use
messages=[{"role": "user", "content": prompt}],
Chat models expect a list of messages
Here you are sending one user message
temperature=0.7 Controls randomness 0 = strict/factual 1 = creative
0.7 = balanced
return response.choices[0].message.content
The AI may return multiple options (“choices”)
You grab the first one
Return only the text answer
Purpose: Generate AI output
'''

def auto_score(prompt, response):
    evaluation_prompt = f"""
You are an AI evaluator.

Grade the AI response using a 1–5 scale for each category:

1. Accuracy
2. Clarity
3. Completeness
4. Structure

Respond ONLY in this format:
Accuracy: X
Clarity: X
Completeness: X
Structure: X

User Prompt:
{prompt}

AI Response:
{response}
"""

    eval_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": evaluation_prompt}],
        temperature=0
    )

    return eval_response.choices[0].message.content


'''
FUNCTION: auto_score(prompt, response) This function uses AI to evaluate AI.
evaluation_prompt = f""" ... """, Creates a large formatted string
Includes: Instructions for scoring, Original user prompt, AI response, This becomes the judge prompt.
eval_response = client.chat.completions.create(...), Sends the evaluation prompt to the AI
temperature=0 makes grading consistent
return eval_response.choices[0].message.content, Returns the scoring text like:
Accuracy: 4
Clarity: 5
Purpose: Automatically grade responses
'''

def log_run(prompt, response, rating="", auto_eval=""):
    data = {
        "timestamp": datetime.now(),
        "prompt": prompt,
        "response": response,
        "human_rating": rating,
        "auto_evaluation": auto_eval
    }

    df = pd.DataFrame([data])
    df.to_csv(LOG_FILE, mode='a', header=not os.path.exists(LOG_FILE), index=False)

'''
FUNCTION: log_run(...), data = {"timestamp": datetime.now(), Records the exact time
"prompt": prompt, "response": response, "human_rating": rating,
"auto_evaluation": auto_eval, Stores everything from the test
df = pd.DataFrame([data]), Converts the dictionary into a table row
df.to_csv(LOG_FILE, mode='a', header=not os.path.exists(LOG_FILE), index=False)
Appends data to CSV, Adds header only if file does not exist yet
Purpose: Save experiment history
'''



'''
In Python, the if __name__ == "__main__": block is a conditional guard that controls code execution based on how the file is invoked. Prevents Unintended Execution: When you import a module into another script, Python executes the entire file from top to bottom. Using this block ensures that specific code—like test runs or script logic—only executes when the file is run directly, not when it is imported elsewhere.
Creates an Entry Point: It allows a single file to serve dual purposes: acting as a reusable library of functions/classes and a standalone script
'''


if __name__ == "__main__":
    user_prompt = input("Enter your prompt: ")
    result = run_prompt(user_prompt)

    print("\n--- AI Response ---\n")
    print(result)

    print("\nScoring response automatically...")
    auto_eval = auto_score(user_prompt, result)
    print("\n--- Auto Evaluation ---\n")
    print(auto_eval)

    rating = input("\nYour rating (1–5, optional): ")
    log_run(user_prompt, result, rating, auto_eval)
    
    
    '''
    MAIN EXECUTION BLOCK, if __name__ == "__main__", This means, Run this part ONLY when file is executed directly, Not when imported into another file.
    user_prompt = input("Enter your prompt: "), User types a prompt
    result = run_prompt(user_prompt), Initiate func call to run_prmpt func, calls the AI
    print(result), Displays answer
    auto_eval = auto_score(user_prompt, result), AI grades its own answer
    rating = input(...), Human can also rate
    log_run(user_prompt, result, rating, auto_eval), Everything gets saved
    '''

