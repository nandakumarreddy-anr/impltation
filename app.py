from flask import Flask, jsonify, render_template
import requests

app = Flask(__name__)

# USGS API URL for all earthquakes in the past hour
USGS_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=now-1hour"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/disasters')
def get_disasters():
    try:
        response = requests.get(USGS_URL)
        data = response.json()
        
        # We extract only what we need: lat, long, magnitude, and place
        features = data.get('features', [])
        processed_data = []
        
        for feature in features:
            processed_data.append({
                "mag": feature['properties']['mag'],
                "place": feature['properties']['place'],
                "coords": [feature['geometry']['coordinates'][1], feature['geometry']['coordinates'][0]] # [Lat, Long]
            })
            
        return jsonify(processed_data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)