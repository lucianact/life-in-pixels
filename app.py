import os # Load Python's built-in "os" module so we can read environment variables
from flask import Flask, jsonify # Import Flask (framework) and jsonify (helper to turn Python dicts into JSON HTTP responses)
from flask_cors import CORS # Import CORS to allow API to be called from other domains

# Read the environment variable PORT (or use "5000" as default), then convert to int.
# This is the TCP port your server will listen on.
PORT = int(os.getenv("PORT", "5000"))

# Read the environment variable ALLOWED_ORIGINS (or use "*" as default) and split it into a list.
# This tells CORS which origins (websites) are allowed to make requests to your API.
ALLOWED = os.getenv("ALLOWED_ORIGINS", "*").split(",")

# Create the Flask application instance. "__name__" lets Flask know where to find static files & templates.
app = Flask(__name__)

# Apply CORS rules to the app. Here, "resources" says: for all paths ("/*"), allow requests
# coming from the origins listed in ALLOWED.
CORS(app, resources={r"/*": {"origins": ALLOWED}})

# Define a route handler for GET requests to "/ping".
# This is a health-check endpoint you can hit to verify the server is alive.
@app.get("/ping")
def ping():
    # Return a JSON response with a simple status message.
    return jsonify({"ok": True, "service": "life-in-pixels-api"})

# This block runs only when you execute "python app.py" directly (not when imported as a module).
if __name__ == "__main__":
    # Start the Flask development server listening on 127.0.0.1:<PORT>, with debug mode on.
    app.run(host="127.0.0.1", port=PORT, debug=True)
