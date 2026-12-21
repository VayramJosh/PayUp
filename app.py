from flask import Flask, request, render_template_string
from calculator import split_bill  # your maths, reused

app = Flask(__name__)  # creates the website

# The page. {{ message }} is a gap that Python fills in
PAGE = """
<meta name="viewport" content="width=device-width, initial-scale=1">
<h1>PayUp!</h1>
<form method="post">
  <p>Cost <input name="cost" required></p>
  <p>Tip % <input name="tip" value="0"></p>
  <p>People <input name="size" required></p>
  <button>Split the bill</button>
</form>
<p>{{ message }}</p>
"""

@app.route("/", methods=["GET", "POST"])  # "/" is the home page
def home():
    message = ""
    if request.method == "POST":  # the button was clicked
        try:
            result = split_bill(request.form["cost"],
                                request.form["tip"],
                                request.form["size"])
            message = f"Each person pays ${result['each']:,.2f}"
        except ValueError as error:  # bad input
            message = str(error)
    return render_template_string(PAGE, message=message)
