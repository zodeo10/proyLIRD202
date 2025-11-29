from flask import Flask, render_template_string, request, jsonify
import requests
import json

app = Flask(__name__)

APOD_API_KEY = 'S7nGQs5bLuhKAKYB38FcnkiR6KVLVz12rcUTdH6Q'
MARS_API_KEY = 'xSacboim3hveyNYZBgsYBUYK2OdIZXplhw9guSP2'

def get_apod(date):
    url = f'https://api.nasa.gov/planetary/apod?api_key={APOD_API_KEY}&date={date}'
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return None

def get_mars_photos(date):
    url = f'https://api.nasa.gov/mars-photos/api/v1/rovers/curiosity/photos?earth_date={date}&api_key={MARS_API_KEY}'
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data.get('photos', [])[:5]
    return []

@app.route('/')
def index():
    return render_template_string(open('templates/index.html').read())

@app.route('/api/<api>')
def api_endpoint(api):
    date = request.args.get('date')
    if api == 'apod':
        data = get_apod(date)
        return jsonify(data)
    elif api == 'mars':
        data = get_mars_photos(date)
        return jsonify(data)
    return jsonify({'error': 'API no válida'})

if __name__ == '__main__':
    app.run(debug=True)
