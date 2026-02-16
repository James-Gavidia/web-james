from app import create_app, db
# AQUÍ ESTABA EL ERROR: Actualizamos los imports con los nuevos nombres
from app.models import User, Aspirante, Oposicion

app = create_app()

# Esto asegura que las tablas se creen antes de empezar
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)