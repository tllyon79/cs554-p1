def test_imports():
    import flask
    import waitress

try:
    test_imports()
except ModuleNotFoundError:
    import sys
    import subprocess
    subprocess.call([sys.executable, "-m", "ensurepip"])
    subprocess.call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "--upgrade"])

from math import isnan
import flask
import json
import re

LB_KG_COEFF = 0.45359237


def create_app():
    server_app = flask.Flask(__name__)

    @server_app.route("/convert", methods=("GET",))
    def lbs_to_kg() -> flask.Response:
        if flask.request.method == "GET":
            req = flask.request
            lbs_str = flask.request.args.get("lbs", None)
            if lbs_str is not None: # We do want 0 to be a valid option
                if not re.fullmatch(r"[\d.-]+", lbs_str):
                    return flask.Response(json.dumps({"error":"LBS must be numeric"}), 400)
                lbs = float(lbs_str)
                if isnan(lbs):
                    return flask.Response(json.dumps({"error":"LBS must be numeric"}), 400)
                if lbs < 0:
                    return flask.Response(json.dumps({"error":"LBS must be non-negative"}), 422)
                kg = lbs * LB_KG_COEFF
                return flask.Response(json.dumps({"lbs": lbs, "kg": kg,
                                                  "formula": f"kg = lbs * {LB_KG_COEFF}"}), 200)
        return flask.Response(json.dumps({"error":"LBS must be numeric"}), 400)

    return server_app

def serve_app():
    from waitress import serve
    print("Now hosting on port 80")
    app = create_app()
    serve(app, port=80)

if __name__ == "__main__":
    serve_app()