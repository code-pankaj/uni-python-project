from flask import Flask, render_template, request, jsonify

app = Flask(__name__, static_folder='static', template_folder='templates')


UNITS = {
    'length': ['meter', 'kilometer', 'mile', 'foot'],
    'weight': ['kilogram', 'gram', 'pound', 'ounce'],
    'temperature': ['celsius', 'fahrenheit', 'kelvin']
}


def convert_length(value, from_unit, to_unit):
    # convert everything via meters
    to_meters = {
        'meter': 1.0,
        'kilometer': 1000.0,
        'mile': 1609.344,
        'foot': 0.3048
    }
    meters = value * to_meters[from_unit]
    return meters / to_meters[to_unit]


def convert_weight(value, from_unit, to_unit):
    # convert everything via kilograms
    to_kg = {
        'kilogram': 1.0,
        'gram': 0.001,
        'pound': 0.45359237,
        'ounce': 0.028349523125
    }
    kg = value * to_kg[from_unit]
    return kg / to_kg[to_unit]


def convert_temperature(value, from_unit, to_unit):
    # convert from source to celsius, then to target
    def to_celsius(v, u):
        if u == 'celsius':
            return v
        if u == 'fahrenheit':
            return (v - 32.0) * 5.0 / 9.0
        if u == 'kelvin':
            return v - 273.15

    def from_celsius(v, u):
        if u == 'celsius':
            return v
        if u == 'fahrenheit':
            return v * 9.0 / 5.0 + 32.0
        if u == 'kelvin':
            return v + 273.15

    c = to_celsius(value, from_unit)
    return from_celsius(c, to_unit)


def convert_value(category, from_unit, to_unit, value):
    if category == 'length':
        return convert_length(value, from_unit, to_unit)
    if category == 'weight':
        return convert_weight(value, from_unit, to_unit)
    if category == 'temperature':
        return convert_temperature(value, from_unit, to_unit)
    raise ValueError('Unsupported category')


@app.route('/')
def index():
    # send units mapping to template via rendering
    return render_template('index.html', units=UNITS)


@app.route('/convert', methods=['POST'])
def convert():
    data = request.get_json(force=True)
    try:
        category = data['category']
        from_unit = data['from']
        to_unit = data['to']
        value = float(data['value'])
    except Exception as e:
        return jsonify({'error': 'invalid request', 'details': str(e)}), 400

    if category not in UNITS:
        return jsonify({'error': 'unsupported category'}), 400
    if from_unit not in UNITS[category] or to_unit not in UNITS[category]:
        return jsonify({'error': 'unsupported unit for category'}), 400

    try:
        result = convert_value(category, from_unit, to_unit, value)
    except Exception as e:
        return jsonify({'error': 'conversion failed', 'details': str(e)}), 500

    return jsonify({'result': result})


if __name__ == '__main__':
    app.run(debug=True)
