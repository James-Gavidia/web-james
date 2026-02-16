from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, login_required, logout_user, current_user
from . import db, login_manager
from .models import User, Oposicion, Aspirante

main_bp = Blueprint('main', __name__)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@main_bp.route('/setup')
def setup():
    db.create_all()
    # Crear datos dummy si no existen
    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin', password='123', role='admin')
        db.session.add(admin)
        
        # Crear aspirantes de prueba
        a1 = Aspirante(nombre="Laura Gómez", dni="12345678A", nivel_estudios="Grado Derecho")
        a2 = Aspirante(nombre="Pedro Ruiz", dni="87654321B", nivel_estudios="Bachillerato")
        db.session.add_all([a1, a2])
        
        # Crear una opo de prueba
        opo1 = Oposicion(nombre="Auxiliar Administrativo del Estado", cuerpo="Administración General", plazas=1500, estado="Abierta")
        db.session.add(opo1)
        
        db.session.commit()
        return "BD Inicializada con Oposiciones."
    return "BD ya existente."

@main_bp.route('/')
@login_required
def dashboard():
    oposiciones = Oposicion.query.all()
    return render_template('dashboard.html', oposiciones=oposiciones)

@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and user.password == password:
            login_user(user)
            return redirect(url_for('main.dashboard'))
        flash('Error de acceso', 'danger')
    return render_template('login.html')

@main_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.login'))

# RUTA PARA CREAR/EDITAR (Simplificada en una sola para el ejemplo)
@main_bp.route('/oposicion/gestionar', methods=['GET', 'POST'])
@main_bp.route('/oposicion/<int:id>/gestionar', methods=['GET', 'POST'])
@login_required
def gestionar_oposicion(id=None):
    if current_user.role != 'admin':
        flash('Acceso denegado', 'danger')
        return redirect(url_for('main.dashboard'))

    oposicion = Oposicion.query.get_or_404(id) if id else None
    aspirantes = Aspirante.query.all()

    if request.method == 'POST':
        if not oposicion:
            oposicion = Oposicion()
            db.session.add(oposicion)
        
        oposicion.nombre = request.form['nombre']
        oposicion.cuerpo = request.form['cuerpo']
        oposicion.plazas = int(request.form['plazas'])
        oposicion.estado = request.form['estado']

        # Lógica N-M: Inscribir Aspirantes seleccionados
        ids_aspirantes = request.form.getlist('aspirantes')
        oposicion.aspirantes = [] # Resetear lista
        for aid in ids_aspirantes:
            asp = Aspirante.query.get(aid)
            oposicion.aspirantes.append(asp)
        
        db.session.commit()
        flash('Oposición guardada correctamente', 'success')
        return redirect(url_for('main.dashboard'))

    return render_template('oposicion_form.html', oposicion=oposicion, aspirantes=aspirantes)

# --- NUEVA RUTA: CREAR ASPIRANTE ---
@main_bp.route('/aspirante/nuevo', methods=['GET', 'POST'])
@login_required
def nuevo_aspirante():
    if request.method == 'POST':
        nombre = request.form['nombre']
        dni = request.form['dni']
        estudios = request.form['nivel_estudios']
        
        # Guardamos en la BD
        nuevo_asp = Aspirante(nombre=nombre, dni=dni, nivel_estudios=estudios)
        db.session.add(nuevo_asp)
        try:
            db.session.commit()
            flash('Aspirante registrado con éxito', 'success')
            return redirect(url_for('main.dashboard'))
        except:
            flash('Error: Ese DNI ya existe.', 'danger')
            
    return render_template('aspirante_form.html')
# --- RUTA DE REGISTRO ---
@main_bp.route('/registro', methods=['GET', 'POST'])
def registro():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        # Validaciones básicas
        if password != confirm_password:
            flash('Las contraseñas no coinciden', 'danger')
            return redirect(url_for('main.registro'))
        
        if User.query.filter_by(username=username).first():
            flash('Ese usuario ya existe. Prueba con otro.', 'warning')
            return redirect(url_for('main.registro'))

        # Crear nuevo usuario (Rol 'user' por defecto)
        new_user = User(username=username, password=password, role='user')
        db.session.add(new_user)
        db.session.commit()

        flash('¡Cuenta creada! Ahora puedes iniciar sesión.', 'success')
        return redirect(url_for('main.login'))

    return render_template('register.html')