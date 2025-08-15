from flask import Flask
 

app = Flask(__name__)


@app.route("/")
@app.route("/en/<nombre>")
def saludo_es_default():
    return f"Hola mundo {nombre}"

@app.route("/en/<nombre>")
def saludo_en(nombre = "David"):
    return f"Hello world {nombre}"

@app.route("/fr/<nombre>")
def saludo_fr(nombre = "David"):
    return f"Bonjour le monde {nombre}"

@app.route("/de/<nombre>")
def saludo_de(nombre = "David"):
    return f"Hallo Welt {nombre}"

@app.route("/it/<nombre>")
def saludo_it(nombre = "David"):
    return f"Ciao mondo {nombre}"

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0',port=53)


    





