from quarry.app import create_app
from quarry.settings import load_settings

def main():
    settings = load_settings()
    app = create_app(settings)
    app.run(host="0.0.0.0", port=8080)

if __name__ == "__main__":
    main()
