import os
import psycopg2


# Conexión con PostgreSQL usando variables de entorno.
# En Render: define estas en el panel "Environment Variables".
# En local: crea un archivo .env o configúralas en tu sistema.
async def database_load():
    try:
        connect = psycopg2.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER', 'postgres'),
            password=os.environ.get('DB_PASSWORD', ''),
            dbname=os.environ.get('DB_NAME', 'db_sql'),
            port=int(os.environ.get('DB_PORT', 5432))
        )
        query = connect.cursor()
        print('Se ha realizado una consulta con el servidor.')
        return (connect, query)
    except Exception as e:
        print(f'Error de conexión a base de datos: {e}')
        return 'Ha ocurrido un grave error.'