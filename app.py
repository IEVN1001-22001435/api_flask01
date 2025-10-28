from flask import Flask, render_template, request
import math

app = Flask(__name__)

@app.route("/")
def home():
    return "Hola mundo"

@app.route("/index")
def index():
    titulo="IEVN1001"
    listado=["Python", "Flask", "HTML", "CSS", "JavaScript"]
    return render_template('index.html', titulo=titulo, listado=listado)

@app.route("/aporb")
def apor():
    return render_template('aporb.html')

@app.route('/resultado', methods=['POST']) #INDICAR EL METODO
def resultado():
    n1 = request.form.get("a") #poner el valor del name del input
    n2 = request.form.get("b")
    return "La multiplicación de {} y {} es {}".format(n1,n2,int(n1)*int(n2))

# @app.route("/distancia")  #practica
# def distancia():
#     return render_template('distancia.html')

@app.route("/distancia", methods=['GET', 'POST'])
def distancia():
    resultado_final = None 

    if request.method == 'POST':
        
        x1 = int(request.form.get("x1"))
        y1 = int(request.form.get("y1"))
        x2 = int(request.form.get("x2"))
        y2 = int(request.form.get("y2"))
        
        distancia_calc = math.sqrt( (x2 - x1)**2 + (y2 - y1)**2 )
        
        resultado_final = "La distancia entre P1({}, {}) y P2({}, {}) es: {}".format(x1, y1, x2, y2, distancia_calc)
    return render_template('distancia.html', resultado=resultado_final)

@app.route("/figuras", methods=['POST', 'GET'])
def figuras():
    resultado_area = None

    if request.method == 'POST':
        figura = request.form.get('figura')


        base = float(request.form.get('base')or 0)
        altura = float(request.form.get('altura') or 0)
        radio = float(request.form.get('radio') or 0)
        apotema = float(request.form.get('apotema') or 0)

        if figura == 'rectangulo':
            if base > 0 and altura > 0:
                resultado_area = base * altura
 
        elif figura == 'triangulo':
            if base > 0 and altura > 0:
                resultado_area = (base * altura) / 2

        elif figura == 'circulo':
            if radio > 0:
                resultado_area = math.pi * (radio ** 2)
 
        elif figura == 'pentagono':
            if base > 0 and apotema > 0:
                perimetro = 5 * base
                resultado_area = (perimetro * apotema) / 2


        resultado_final = f"El área de {figura} es: {resultado_area}"
        return render_template('figuras.html', resultado_area=resultado_final)
    return render_template('figuras.html')

@app.route("/hola")
def func():
    return "<h1>¡Hola!</h1>"

@app.route("/user/<string:user>")
def user(user):
    return "<h1>¡Hola, {}!</h1>".format(user)

@app.route("/square/<int:num>")
def square(num):
    return "<h1>El cuadrado de {} es: {}!</h1>".format(num, num**2)

@app.route("/repeat/<string:text>/<int:times>")
def repeat(text, times):
    return "<h1>"+ "".join([text] * times) + "</h1>"

@app.route("/suma/<float:a>/<float:b>")
def suma(a, b):
    return "<h1>La suma de {} y {} es igual a {}.</h1>".format(a, b, a+b)




if __name__ == '__main__':
    app.run(debug=True)

