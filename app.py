from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")
@app.route('/soma/<int:numero>/<int:numero2>')
def maix(numero,numero2):
    valor=numero+numero2
    return f'seu valor é {valor}'
@app.route('/subtrair/<int:numero>/<int:numero2>')
def menux(numero,numero2):
    valor=numero-numero2
    return f'seu valor é {valor}'
@app.route('/multiplicar/<int:numero>/<int:numero2>')
def vezix(numero,numero2):
    valor=numero*numero2
    return f'seu valor é {valor}'
@app.route('/dividir/<int:numero>/<int:numero2>')
def divivir(numero,numero2):
    valor=numero/numero2
    return f'seu valor é {valor}'



if __name__ == "__main__":
    app.run(debug=True)