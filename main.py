from flask import Flask, render_template


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(DEBUG=False, TESTING=False)
    app.config.from_prefixed_env(prefix="FLASK")

    if test_config is not None:
        app.config.from_mapping(test_config)

    from items import bp

    app.register_blueprint(bp)

    @app.get("/")
    def read_root():
        return render_template("index.html")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(
        debug=app.config["DEBUG"],
        host="0.0.0.0",
        port=5001,
    )
