'''
This file: Creates a small web server, Displays a webpage with a text box, Sends the users prompt to your AI function, Logs the result, Displays the AI response in the browser
It connects your backend (AI logic) to a frontend (web page).
'''


from flask import Flask, request, render_template_string
from cli_tester import run_prompt, log_run


'''
# from flask import Flask, request, render_template_string
This imports parts of Flask:
Flask
Creates the web application object.
request
Lets you access user-submitted form data.
render_template_string
Lets you render HTML directly from a Python string
'''

app = Flask(__name__)

'''
# app = Flask(__name__)
Creates a Flask application instance.
__name__ tells Flask where the app is located.
This is required for routing and server configuration.
Think of this as: "Create my web app container."
'''


HTML = """
<h2>Prompt Engineering Lab</h2>
<form method="post">
    <textarea name="prompt" rows="5" cols="60"></textarea><br><br>
    <input type="submit" value="Run Prompt">
</form>

{% if response %}
<h3>AI Response</h3>
<p>{{ response }}</p>
{% endif %}
"""


'''
# THE HTML TEMPLATE
# HTML = """..."""
This is a multi-line string (triple quotes allow multiple lines).
Inside it is raw HTML, <form method="post">, This tells the browser:
When submitted, send data using POST
POST sends data securely in the body (not in the URL)
# <textarea name="prompt" rows="5" cols="60"></textarea>
Creates a large text box. Important part: name="prompt"
This is how Flask retrieves the input later: request.form["prompt"]
# Conditional Display (Jinja Template)
{% if response %}
<h3>AI Response</h3>
<p>{{ response }}</p>
{% endif %}
This is Jinja templating syntax.
It means:
If response exists
Display the AI response
{{ response }} injects Python variable into HTML.
'''


@app.route("/", methods=["GET", "POST"])

def home():
    response = None
    if request.method == "POST":
        prompt = request.form["prompt"]
        response = run_prompt(prompt)
        log_run(prompt, response)
    return render_template_string(HTML, response=response)


'''
# ROUTE DEFINITION
# @app.route("/", methods=["GET", "POST"])
This defines a route.
/ means homepage
It accepts both GET and POST requests
'''

'''

# THE home() FUNCTION, def home():
This runs whenever someone visits the homepage.
Step 1: Initialize response, response = None
Prevents errors before a prompt is submitted.
Step 2: Check request type, if request.method == "POST":
This checks:, Did the user submit the form?
If yes, do AI processing.
Step 3: Get User Input, prompt = request.form["prompt"]
request.form contains submitted form data.
"prompt" matches the textarea name.
Now you have the users prompt.
Step 4: Call AI, response = run_prompt(prompt)
Calls your function from cli_tester.py.
This is the same function used in the CLI version.
Step 5: Log It, log_run(prompt, response)
Saves the prompt + response to CSV.
Step 6: Render HTML, return render_template_string(HTML, response=response)
This: Renders your HTML template, Injects the response variable into it, 
So the page reloads with the AI output visible.
'''

if __name__ == "__main__":
    app.run(debug=True)


'''
# STARTING THE SERVER
if __name__ == "__main__":
Same concept as before:, Only run this if file is executed directly
Not when imported elsewhere
# app.run(debug=True), Starts the web server.
# debug=True means:
Auto-reloads on changes
Shows detailed error messages
Should NOT be used in production
'''
