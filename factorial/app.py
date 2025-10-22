from flask import Flask, jsonify
import math

app = Flask(__name__)

@app.route('/factorial/<int:numero>', methods=['GET'])
def factorial(numero):
    if numero < 0:  # verificar positivo
        return jsonify({"error": "El numero debe ser positivo o 0"}), 400

    factorialNum = math.factorial(numero) #calcular factorial

    parNumero = "impar" if numero % 2 != 0 else "par"
    parFactorial = "impar" if factorialNum % 2 != 0 else "par"

    #respuesta
    return jsonify({
        "numero": numero,
        "factorial": factorialNum,
        "paridad_numero": parNumero,
        "paridad_factorial": parFactorial
    })

if __name__ == '__main__':
    app.run(debug=True)