from flask import Flask, render_template, request
import json
import urllib.parse
import urllib.request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def details():

    # Display the HTML page
    if request.method == "GET":
        return render_template("index.html")

    # Get location entered by the user
    location = request.form.get("location", "").strip()

    if not location:
        return render_template(
            "index.html",
            error="Please enter a location"
        )

    try:
        # Convert location into URL format
        q = urllib.parse.quote(location)

        # Photon API URL
        url = f"https://photon.komoot.io/api/?q={q}&limit=1"

        # Send request to API
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "FlaskGeocoder/1.0"}
        )

        # Get API response
        with urllib.request.urlopen(req, timeout=10) as response:
            responseData = json.loads(response.read())

        # Extract location information
        features = responseData.get("features", [])

        if not features:
            return render_template(
                "index.html",
                error="Location not found"
            )

        # Get longitude and latitude
        lon, lat = features[0]["geometry"]["coordinates"]

        # Store results
        data = {
            "latitude": lat,
            "longitude": lon
        }

        return render_template("index.html", data=data)

    except Exception as e:
        print("Error:", e)

        return render_template(
            "index.html",
            error="Unable to fetch location. Please try again."
        )


# Run Flask application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8080,
        debug=True,
        use_reloader=False
    )



   

  