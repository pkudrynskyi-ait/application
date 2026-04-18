from flask import Flask, render_template_string
import platform
import os

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Test App</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: #f0f2f5;
            display: flex;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
        }
        .card {
            background: #fff;
            border-radius: 12px;
            box-shadow: 0 4px 24px rgba(0,0,0,.08);
            padding: 48px 56px;
            max-width: 480px;
            width: 100%;
            text-align: center;
        }
        h1 { font-size: 2rem; color: #1a1a2e; margin-bottom: 8px; }
        .badge {
            display: inline-block;
            background: #4caf50;
            color: #fff;
            border-radius: 999px;
            padding: 4px 16px;
            font-size: .85rem;
            margin-bottom: 32px;
        }
        .info { text-align: left; border-top: 1px solid #eee; padding-top: 24px; }
        .info dl { display: grid; grid-template-columns: 1fr 1fr; gap: 12px 8px; }
        dt { color: #888; font-size: .85rem; }
        dd { font-weight: 600; color: #333; font-size: .9rem; word-break: break-all; }
    </style>
</head>
<body>
    <div class="card">
        <h1>Test Application</h1>
        <span class="badge">Running</span>
        <div class="info">
            <dl>
                <dt>Hostname</dt><dd>{{ hostname }}</dd>
                <dt>Python</dt><dd>{{ python }}</dd>
                <dt>Platform</dt><dd>{{ platform }}</dd>
                <dt>Environment</dt><dd>{{ env }}</dd>
            </dl>
        </div>
    </div>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(
        HTML,
        hostname=platform.node(),
        python=platform.python_version(),
        platform=platform.system(),
        env=os.getenv("APP_ENV", "development"),
    )


@app.route("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
