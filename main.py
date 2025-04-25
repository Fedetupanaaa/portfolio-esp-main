# Import
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

# Página de contenidos en ejecución
@app.route('/')
def index():
    return render_template('index.html')


# Habilidades dinámicas
@app.route('/', methods=['POST'])
def process_form():
    button_db = request.form.get('button_db')
    button_html = request.form.get('button_html')
    button_discord = request.form.get('button_discord')
    button_python = request.form.get('button_python')

    return render_template('index.html',
                       button_python=button_python,
                       button_discord=button_discord,
                       button_html=button_html,
                       button_db=button_db)


@app.route('/submit', methods=['POST'])
def formulario():
    text = request.form.get('text')
    email = request.form.get('email')
    
    return render_template('index.html', text = text, email = email,)

if __name__ == "__main__":
    app.run(debug=True)
