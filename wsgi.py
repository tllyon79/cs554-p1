from server import create_app

app = create_app()

def serve_app():
    from waitress import serve
    print("Now hosting on port 8080")
    serve(app, port=8080)

if __name__ == "__main__":
    serve_app()