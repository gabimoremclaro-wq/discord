from flask import Flask, render_template
import random
app = Flask(__name__)

@app.route("/")
def hello_world():
    return  "<a href='/fatos'>Veja um fato aleatório!</a>" 

@app.route("/perfil")
def perfil():
    return render_template ('pagina1.html')

@app.route("/hobbie")
def hobbie():
    return render_template ("pagina2.html")


@app.route("/fatos")
def fatos():
    fatos = ["Danço em CTG","tenho aula de itinerario formativo na minha escola","eu nao tenho um apendice","faço curso de ingles"]
    return render_template ('pagina3.html')

















app.run(debug=True)