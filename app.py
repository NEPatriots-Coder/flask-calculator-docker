from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('calculator.html')


@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        num1 = float(data.get('num1', 0))
        num2 = float(data.get('num2', 0))
        operation = data.get('operation')

        result = None
        error = None

        if operation == 'add':
            result = num1 + num2
        elif operation == 'subtract':
            result = num1 - num2
        elif operation == 'multiply':
            result = num1 * num2
        elif operation == 'divide':
            if num2 == 0:
                error = "Cannot divide by zero"
            else:
                result = num1 / num2
        elif operation == 'sqrt':
            if num1 < 0:
                error = "Cannot calculate square root of negative number"
            else:
                result = math.sqrt(num1)
        else:
            error = "Invalid operation"

        if error:
            return jsonify({'error': error}), 400

        return jsonify({'result': result})

    except ValueError:
        return jsonify({'error': 'Invalid input - please enter valid numbers'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)