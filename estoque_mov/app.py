from flask import Flask, g, render_template, request, url_for, redirect, session
import psycopg2
import os

# Variáveis de conexão com banco
DB_USER = 'postegres'
DB_PORT = '5432'
DB_HOST = 'localhost'
DB_PASSWORD = 'moiapldb'
DB_NAME = 'estoque_db'

def criar_conexao_db():
    try:
        conn = psycopg2.connect(
            database=DB_NAME,
            host=DB_HOST,
            port=DB_PORT,
            password=DB_PASSWORD,
            user=DB_USER
        )
        return conn
    except Exception as e:
        print(f"Falha ao conectar ao banco: {e}")
        return None

# Verificação de conexão
active_conn = criar_conexao_db()

if active_conn:
    print("Conexão estabelecida!")
else:
    print("A Conexão falhou!")

# Aplicação FLASK
app = Flask(__name__)

app.secret_key = os.environ.get("FLASK_SECRET_KEY", "troque_esta_chave_localmente")

USUARIOS = {
    "user":"admin",
    "email":"admin@example.com",
    "password":"admin123"   
}

@app.route('/', methods=['GET'])
def index():
    if 'usuario' in session:
        return redirect(url_for("home"))
    return redirect(url_for("login"))

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'GET':
        return render_template("login.html")

    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    password = request.form.get('password', '').strip()

    if name == USUARIOS['user'] and email == USUARIOS['email'] and password == USUARIOS['password']:
        session["usuario"] = name
        return redirect(url_for("home"))
    return render_template("login.html", erro="Usuário ou senha desconhecidos")

@app.route('/home', methods=['GET'])
def home():
    if 'usuario' not in session:
        return redirect(url_for("login"))
    return render_template("home.html", usuario=session.get("usuario"))

if __name__ == "__main__":
    app.run(debug=True)