from flask import Flask, render_template, request
import psycopg2
from psycopg2 import OperationalError

app = Flask(__name__)

DB_CONFIG = {
    "host": "localhost",
    "database": "Formulario", 	
    "user": "postgres", 		
    "password": "123456" 		
}

def get_db_connection():
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except OperationalError as e:
        print(f"Error de conexión: {e}")
        return None

@app.route('/')
def formulario():
    return render_template('formulario.html')

@app.route('/enviar', methods=['POST'])
def enviar():
    conn = get_db_connection()
    
    if conn is None:
        return "ERROR 500: No se pudo conectar a la base de datos.", 500

    try:
        cur = conn.cursor()
        
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        direccion = request.form.get('direccion') 
        telefono = request.form.get('telefono')
        correo = request.form['correo']
        mensaje = request.form.get('mensaje')

        insert_query = """
            INSERT INTO registros (nombre, apellido, direccion, telefono, correo, mensaje) 
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        cur.execute(
            insert_query,
            (nombre, apellido, direccion, telefono, correo, mensaje)
        )
        
        conn.commit()
        cur.close()
        conn.close()

        return "Se ha registrado exitosamentente :)"
        
    except Exception as e:
        if conn:
            conn.rollback()
            conn.close()
        print(f"Error al guardar los datos: {e}")
        return f"ERROR 500: Ocurrió un error al intentar guardar los datos. Error: {e}", 500

if __name__ == '__main__':
    app.run(debug=True)