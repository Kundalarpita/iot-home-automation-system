#Python Backend

from flask import Flask, render_template, request

app = Flask(__name__)

# device status store
devices = {
    "light": "OFF",
    "fan": "OFF"
}

@app.route("/")
def home():
    return render_template("index.html", devices=devices)

@app.route("/control/<device>/<action>")
def control(device, action):
    devices[device] = action.upper()
    return render_template("index.html", devices=devices)

if __name__ == "__main__":
    app.run(debug=True)


HTML (Frontend UI)
<!DOCTYPE html>
<html>
<head>
    <title>IoT Home Control</title>
</head>
<body>

<h2>Home Automation System</h2>

<p>Light Status: {{ devices['light'] }}</p>
<p>Fan Status: {{ devices['fan'] }}</p>

<a href="/control/light/on">Turn Light ON</a><br>
<a href="/control/light/off">Turn Light OFF</a><br>

<a href="/control/fan/on">Turn Fan ON</a><br>
<a href="/control/fan/off">Turn Fan OFF</a><br>

</body>
</html>
