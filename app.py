from flask import Flask, render_template, request
from chatbot import chatbot, create_state
import os
import traceback
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    response = ""
    if request.method == "POST":
        user_input = request.form["user_input"]
        try:
            final_state = chatbot.invoke(create_state(user_input))
            response = final_state["response"]
        except Exception as e:
            # Print the error to the console
            print("Error occurred:")
            traceback.print_exc()

            # Show the error on the page for debugging
            response = f"<b>Error:</b> {str(e)}"
    return render_template("index.html", response=response)

if __name__ == "__main__":
    port = int(os.getenv('FLASK_PORT', 5004))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    app.run(debug=debug, port=port)
