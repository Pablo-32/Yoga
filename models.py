from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Tabla para niveles de yoga
class Nivel(db.Model):
    __tablename__ = "niveles"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False, unique=True)
    videos = db.relationship("Video", backref="nivel", lazy=True)

    def __repr__(self):
        return f"<Nivel {self.nombre}>"

# Tabla para estilos de yoga

class Estilo(db.Model):
    __tablename__ = "estilos"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False, unique=True)
    videos = db.relationship("Video", backref="estilo", lazy=True)

    def __repr__(self):
        return f"<Estilo {self.nombre}>"

# Tabla para videos/playlists de yoga

class Video(db.Model):
    __tablename__ = "videos"
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    url = db.Column(db.String(300), nullable=False)
    nivel_id = db.Column(db.Integer, db.ForeignKey("niveles.id"), nullable=False)
    estilo_id = db.Column(db.Integer, db.ForeignKey("estilos.id"), nullable=False)

    def __repr__(self):
        return f"<Video {self.titulo}>"
