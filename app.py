
from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def home1():
    return render_template('index.html')
 
@app.route("/soma/<int:numero>int:numero2>")
def soma(numero,numero2):
    valor=numero+numero2
    return f'seu valor é {valor}'

@app.route("/menos/<int:numero>/<int:numero2>")
def menos(numero,numero2):
    valor=numero-numero2
    return f'seu valor é {valor}'

@app.route("/vezes/<int:numero>/<int:numero2>")
def vezes(numero,numero2):
    valor=numero*numero2
    return f'seu valor é {valor}'


@app.route("/divisao/<int:numero>/<int:numero2>")
def div(numero,numero2):
    valor=numero/numero2
    if numero2 == 0:
     return 'Esse numero é inexistente'
    return f'seu valor{valor}'

if __name__ == "__main__":
    app.run(debug=True)
