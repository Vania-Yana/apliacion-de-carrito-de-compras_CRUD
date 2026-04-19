from flask import Flask, render_template, request, redirect

app = Flask(__name__)

carrito = []

@app.route('/')
def index():
    return render_template('index.html', carrito=carrito)

@app.route('/agregar', methods=['POST'])
def agregar():
    producto = request.form['producto']
    carrito.append(producto)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)