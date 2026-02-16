from . import db
from flask_login import UserMixin

# --- TABLA INTERMEDIA (Relación N-M: Inscripciones) ---
inscripciones = db.Table('inscripciones',
    db.Column('aspirante_id', db.Integer, db.ForeignKey('aspirante.id'), primary_key=True),
    db.Column('oposicion_id', db.Integer, db.ForeignKey('oposicion.id'), primary_key=True)
)

# --- MODELOS ---
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))
    role = db.Column(db.String(20), default='user') # 'admin' gestiona, 'user' solo mira

class Aspirante(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    dni = db.Column(db.String(20), unique=True)
    nivel_estudios = db.Column(db.String(100)) # Bachiller, Grado, ESO...
    # Relación inversa
    oposiciones = db.relationship('Oposicion', secondary=inscripciones, back_populates='aspirantes')

class Oposicion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150)) # Ej: "Policía Nacional - Escala Básica"
    cuerpo = db.Column(db.String(100)) # Ej: "Fuerzas y Cuerpos de Seguridad"
    plazas = db.Column(db.Integer)     # Ej: 2500
    estado = db.Column(db.String(50))  # 'Abierta', 'Cerrada', 'En Curso'
    # Relación N-M
    aspirantes = db.relationship('Aspirante', secondary=inscripciones, back_populates='oposiciones')