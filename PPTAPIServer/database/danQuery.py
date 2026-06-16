import os
import psycopg2


# Conexión con PostgreSQL usando variables de entorno.
# Compatible con Supabase, Render PostgreSQL, o cualquier servidor PostgreSQL.
# En Supabase: las credenciales se obtienen en Settings → Database → Connection parameters.
async def database_load():
    try:
        # sslmode='require' es obligatorio para Supabase
        connect = psycopg2.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER', 'postgres'),
            password=os.environ.get('DB_PASSWORD', ''),
            dbname=os.environ.get('DB_NAME', 'postgres'),
            port=int(os.environ.get('DB_PORT', 5432)),
            sslmode=os.environ.get('DB_SSLMODE', 'require')
        )
        query = connect.cursor()
        print('Conexión exitosa con la base de datos.')
        return (connect, query)
    except Exception as e:
        print(f'Error de conexión a base de datos: {e}')
        return 'Ha ocurrido un grave error.'