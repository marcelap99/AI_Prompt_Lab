# Prompt Engineering Lab
A beginner-friendly AI Prompt Engineering toolkit for experimenting, testing, and improving prompts using structured workflows.

This project demonstrates how prompt engineering works in real-world AI development through testing, logging, evaluation, and iteration.

## Project Goals
This app helps answer:

“How do I systematically improve prompts?”

It allows you to:

* Send prompts to an AI model

* Log prompt + response

* Generate prompt variations

* Automatically score AI responses

* Compare which prompts perform best

## Project Structure
```graphql
prompt_lab/
│
├── cli_tester.py        # Run prompts from the command line
├── prompt_templates.py  # Generate prompt variations
├── app.py               # Simple web interface (optional)
├── analyze_results.py   # View top-rated prompts
├── parse_scores.py      # Extract auto-evaluation scores
├── prompt_runs.csv      # Log file (created automatically)
├── .env                 # Stores API key (not shared)
└── README.md
```
## Install Python & Required Libraries
* Make sure “Add Python to PATH” is checked.
```bash
pip install openai flask pandas python-dotenv
```
## Run Prompt Tester (Main Tool)
```bash
python cli_tester.py
```
What it does:

* You enter a prompt

* AI generates a response

* The system automatically scores it

* You can add a human rating

* Everything is saved in prompt_runs.csv

![Screen Shot CLI Tester](Prompt_Engineering_Lab_CLI_Tester.jpg)

## Generate Prompt Variations
```bash
python prompt_templates.py
```
Helps create structured prompt experiments like:

* Step-by-step explanations

* Bullet point format

* Beginner-level explanations

## Run Web Interface (Optional)
```bash
python app.py
```
Open browser at:
```cpp
http://127.0.0.1:5000
```
Lets non-programmers test prompts.

![Screen Shot CLI Tester](Prompt_Engineering_Lab_App.jpg)

## Extract Auto Scores
```bash
python parse_scores.py
```
This:

* Reads AI evaluations

* Extracts numeric scores

* Calculates total performance score
## Automatic Scoring System
Each AI response is graded on:
| Category     | Meaning              |
| ------------ | -------------------- |
| Accuracy     | Is the info correct? |
| Clarity      | Easy to understand?  |
| Completeness | Fully answered?      |
| Structure    | Well organized?      |

Scores range from 1–5 per category.

## What This Project Demonstrates

Practical prompt engineering

LLM-as-a-judge evaluation

Data logging and analysis

Iterative optimization

Human + AI evaluation loops

## License

For educational use.
