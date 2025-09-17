def test_imports():
    import flask
    import waitress

try:
    test_imports()
except ModuleNotFoundError:
    import sys
    import subprocess
    subprocess.call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "--upgrade"])

from math import nan
import flask
import json

LB_KG_COEFF = 0.49437


def create_app():
    server_app = flask.Flask(__name__)

    @server_app.route("/convert", methods=("GET",))
    def lbs_to_kg():
        if flask.request.method == "GET":
            lbs = flask.request.form.get("lbs", None)
            if lbs is not None: # We do want 0 to be a valid option
                if lbs < 0 or lbs == nan:
                    return "Malformed data", 422
                kg = lbs * LB_KG_COEFF
                return json.dumps({"lbs": lbs, "kg": kg, "formula": f"kg = lbs * {LB_KG_COEFF}"}), 200
            return "Bad Request made", 400

    return server_app

if __name__ == "__main__":
    from waitress import serve
    print("Now hosting on port 80")
    app = create_app()
    serve(app, port=80)