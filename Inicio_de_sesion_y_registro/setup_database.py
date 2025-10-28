import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

load_dotenv('config.env')

def create_database():
    try:
        connection = mysql.connector.connect(
            host=os.getenv('MYSQL_HOST'),
            user=os.getenv('MYSQL_USER'),
            password=os.getenv('MYSQL_PASSWORD')
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {os.getenv('MYSQL_DB')}")
            print(f"Base de datos '{os.getenv('MYSQL_DB')}' creada o ya existente.")
            
            cursor.execute(f"USE {os.getenv('MYSQL_DB')}")
            
            create_table_query = """
            CREATE TABLE IF NOT EXISTS usuarios (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(50) NOT NULL,
                apellido VARCHAR(50) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                password_hash VARCHAR(255) NOT NULL,
                fecha_nacimiento DATE,
                genero ENUM('masculino', 'femenino', 'otro'),
                acepta_terminos BOOLEAN DEFAULT FALSE,
                fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
            
            cursor.execute(create_table_query)
            print("Tabla 'usuarios' creada exitosamente.")
            
            connection.commit()
            
    except Error as e:
        print(f"Error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("Conexión a MySQL cerrada.")

if __name__ == "__main__":
    create_database()
