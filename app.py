from flask import Flask, request, render_template_string
from calculator import split_bill  # your maths, reused

app = Flask(__name__)  # creates the website

# HTML is what's on the page, CSS (inside <style>) is how it looks.
# Parts in {{ }} or {% %} are filled in by Python.
PAGE = """
<!DOCTYPE html>
<title>PayUp!</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  body { background: #14453d; font-family: sans-serif; padding: 24px; }
  main { background: #fffef8; color: #17211f; max-width: 340px; margin: auto;
         padding: 24px; border-radius: 12px; }
  input, button { box-sizing: border-box; width: 100%; padding: 10px;
                  margin: 4px 0 12px; font-size: 16px; }
  button { background: #ffd23f; border: 0; font-weight: bold; cursor: pointer; }
  .row { display: flex; justify-content: space-between; font-family: monospace; }
  .each { font-size: 36px; font-weight: bold; text-align: center; }
  .error { color: #b3261e; }
</style>
<main>
  <h1>PayUp!</h1>
  <form method="post">
    <label>Event name <input name="event" value="{{ form.get('event', '') }}"></label>
    <label>Cost <input name="cost" value="{{ form.get('cost', '') }}" required></label>
    <label>Tip or service charge (%) <input name="tip" value="{{ form.get('tip', '0') }}"></label>
    <label>People in the group <input name="size" value="{{ form.get('size', '') }}" required></label>
    <button>Split the bill</button>
  </form>

  <p class="error">{{ error }}</p>

  {% if result %}
    <p class="row"><span>Cost</span><span>${{ "{:,.2f}".format(result.cost) }}</span></p>
    <p class="row"><span>Service charge</span><span>${{ "{:,.2f}".format(result.service) }}</span></p>
    <p class="row"><span>Grand total</span><span>${{ "{:,.2f}".format(result.total) }}</span></p>
    <p class="each">${{ "{:,.2f}".format(result.each) }}</p>
    <p>Each person pays this for {{ form.get('event') or 'your outing' }}.</p>
  {% endif %}
</main>
"""


@app.route("/", methods=["GET", "POST"])  # "/" is the home page
def home():
    result, error = None, ""
    if request.method == "POST":  # the button was clicked
        try:
            result = split_bill(request.form["cost"],
                                request.form["tip"],
                                request.form["size"])
        except ValueError as problem:  # bad input
            error = str(problem)
    # request.form keeps what you typed in the boxes
    return render_template_string(PAGE, result=result, error=error,
                                  form=request.form)
