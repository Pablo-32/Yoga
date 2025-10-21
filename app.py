import sqlite3
from flask import Flask, render_template, request, redirect, session, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from flask_mail import Mail, Message
from itsdangerous import URLSafeTimedSerializer
from models import db, Nivel, Estilo, Video
import os
from authlib.integrations.flask_client import OAuth
from dotenv import load_dotenv


load_dotenv()

print("CLIENT_ID cargado:", os.getenv("GOOGLE_CLIENT_ID"))
print("CLIENT_SECRET cargado:", os.getenv("GOOGLE_CLIENT_SECRET"))

# ================== APP ==================
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///base_datos.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.secret_key = os.urandom(24)

# ================== MAIL CONFIG ==================
app.config.update(
    MAIL_SERVER="smtp.gmail.com",
    MAIL_PORT=587,
    MAIL_USE_TLS=True,
    MAIL_USERNAME="yogazen36@gmail.com",
    MAIL_PASSWORD="otmv mfhj xrhi jkdp"
)
mail = Mail(app)

db.init_app(app)

# ================== TOKEN ==================
s = URLSafeTimedSerializer(app.secret_key)

# ================== DB ==================
DB_PATH = 'base_datos.db'

def crear_tabla_si_no_existe():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_usuario TEXT NOT NULL,
            correo TEXT NOT NULL UNIQUE,
            contrasena TEXT
        );
    ''')
    conn.commit()
    conn.close()

crear_tabla_si_no_existe()

# ================== CONFIGURACIÓN GOOGLE OAUTH ==================
oauth = OAuth(app)

google = oauth.register(
    name='google',
    CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID"),
    CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET"),
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={
        'scope': 'openid email profile'
    }
)

# ================== RUTAS ==================

@app.route('/')
def index():
    return render_template('index.html')

# ===== LOGIN USUARIO NORMAL =====
@app.route('/login', methods=['POST'])
def login_usuario():
    correo = request.form.get('correo', '').strip().lower()
    contrasena = request.form.get('contrasena', '').strip()

    if not correo or not contrasena:
        return "Todos los campos son obligatorios", 400

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT nombre_usuario, contrasena FROM usuarios WHERE correo = ?", (correo,))
    usuario = cursor.fetchone()
    conn.close()

    if usuario and check_password_hash(usuario[1], contrasena):
        session['usuario'] = usuario[0]
        session['usuario_correo'] = correo
        return redirect(url_for('home'))
    else:
        flash("Correo o contraseña incorrectos", "error")
        return redirect(url_for('index'))

# ===== LOGIN CON GOOGLE =====
@app.route('/login/google')
def login_google():
    redirect_uri = url_for('authorize_google', _external=True)
    print("Redirect URI:", redirect_uri)  # para debug
    return oauth.google.authorize_redirect(redirect_uri)

@app.route('/login/callback')
def authorize_google():
    token = google.authorize_access_token()
    resp = google.get('https://www.googleapis.com/oauth2/v1/userinfo')
    user_info = resp.json()

    nombre = user_info.get('name')
    correo = user_info.get('email')

    if not correo:
        flash("No se pudo obtener el correo del usuario.", "error")
        return redirect(url_for('index'))

    # Guardar o verificar si el usuario ya existe
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE correo = ?", (correo,))
    usuario = cursor.fetchone()

    if not usuario:
        cursor.execute(
            "INSERT INTO usuarios (nombre_usuario, correo, contrasena) VALUES (?, ?, ?)",
            (nombre, correo, '')
        )
        conn.commit()

    conn.close()

    session['usuario'] = nombre
    session['usuario_correo'] = correo

    return redirect(url_for('home'))


# ===== REGISTRO =====
@app.route('/registrar_usuario', methods=['POST'])
def registrar_usuario():
    nombre_usuario = request.form.get('nombre', '').strip()
    correo = request.form.get('correo', '').strip().lower()
    contrasena = request.form.get('contrasena', '').strip()
    rep_contrasena = request.form.get('rep_contrasena', '').strip()

    if not nombre_usuario or not correo or not contrasena:
        return "Todos los campos son obligatorios", 400
    if contrasena != rep_contrasena:
        return "Las contraseñas no coinciden", 400

    hash_contrasena = generate_password_hash(contrasena)

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO usuarios (nombre_usuario, correo, contrasena) VALUES (?, ?, ?)",
            (nombre_usuario, correo, hash_contrasena)
        )
        conn.commit()
        conn.close()
    except sqlite3.IntegrityError:
        return "Ya existe un usuario con ese correo", 400

    session['usuario'] = nombre_usuario
    session['usuario_correo'] = correo
    return redirect(url_for('home'))

# ===== HOME =====
@app.route('/home')
def home():
    if 'usuario' not in session:
        return redirect(url_for('index'))
    return render_template('home.html', usuario=session['usuario'])

# ===== TU RUTINA =====
@app.route('/tu-rutina', methods=['GET', 'POST'])
def tu_rutina():
    if 'usuario' not in session:
        return redirect(url_for('index'))

    niveles = Nivel.query.all()
    estilos = Estilo.query.all()
    videos = []
    selected_nivel_id = None
    selected_estilo_id = None

    if request.method == 'POST':
        selected_nivel_id = request.form.get('nivel')
        selected_estilo_id = request.form.get('estilo')

        if selected_nivel_id:
            selected_nivel_id = int(selected_nivel_id)
        if selected_estilo_id:
            selected_estilo_id = int(selected_estilo_id)

        if selected_nivel_id and selected_estilo_id:
            videos_query = Video.query.filter_by(
                nivel_id=selected_nivel_id,
                estilo_id=selected_estilo_id
            ).all()
            videos = [
                {"id": v.id, "titulo": v.titulo, "url": v.url}
                for v in videos_query
            ]

    return render_template(
        'tu_rutina.html',
        niveles=niveles,
        estilos=estilos,
        videos=videos,
        selected_nivel_id=selected_nivel_id,
        selected_estilo_id=selected_estilo_id
    )

# ===== CUENTA =====
@app.route('/mi_cuenta')
def cuenta():
    if 'usuario_correo' not in session:
        return redirect(url_for('index'))

    correo_usuario = session['usuario_correo']
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT nombre_usuario, correo FROM usuarios WHERE correo = ?", (correo_usuario,))
    usuario = cursor.fetchone()
    conn.close()

    if usuario:
        usuario_dict = {"nombre_usuario": usuario[0], "correo": usuario[1]}
        return render_template('cuenta.html', usuario=usuario_dict)
    else:
        session.clear()
        return redirect(url_for('index'))

# ===== CERRAR SESIÓN =====
@app.route('/cerrar_sesion')
def cerrar_sesion():
    session.clear()
    return redirect(url_for('index'))
# ===== OLVIDÉ MI CONTRASEÑA =====

@app.route("/forgot_password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST":
        correo = request.form["correo"]

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE correo = ?", (correo,))
        usuario = cursor.fetchone()
        conn.close()

        if usuario:
            # Generar token
            token = s.dumps(correo, salt="password-reset")
            reset_url = url_for("reset_password", token=token, _external=True)

            # Enviar correo
            msg = Message(
                subject="Recupera tu contraseña - YogaZen",
                sender=app.config["MAIL_USERNAME"],
                recipients=[correo],
                body=f"Hola, haz clic en este enlace para restablecer tu contraseña:\n\n{reset_url}\n\nEl enlace expira en 1 hora."
            )
            mail.send(msg)

            flash("Te hemos enviado un correo para recuperar tu contraseña.", "success")
            return redirect(url_for("index"))
        else:
            flash("El correo no está registrado.", "error")

    return render_template("forgot_password.html")

@app.route("/reset_password/<token>", methods=["GET", "POST"])
def reset_password(token):
    try:
        correo = s.loads(token, salt="password-reset", max_age=3600)
    except Exception:
        flash("El enlace es inválido o ha expirado.", "error")
        return redirect(url_for("forgot_password"))

    if request.method == "POST":
        nueva_password = request.form["password"]
        hash_password = generate_password_hash(nueva_password)

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("UPDATE usuarios SET contrasena = ? WHERE correo = ?", (hash_password, correo))
        conn.commit()
        conn.close()

        flash("Tu contraseña ha sido restablecida con éxito.", "success")
        return redirect(url_for("index"))

    return render_template("reset_password.html")

@app.route('/test_base')
def test_base():
    return render_template("base.html")

# ================== RUN ==================
if __name__ == '__main__':
    app.debug = True
    app.run()
