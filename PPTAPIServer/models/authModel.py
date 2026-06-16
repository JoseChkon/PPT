from database.danQuery import database_load
import time
from Interface.modelInterface import ModelInterface

class AuthModels:
    async def modelAuth(email, password):
        try:
            (connect, query) = await database_load()
            query.execute(
                "SELECT us_pk, us_verified, us_name, us_password, us_cedula, us_ubicacion, us_email, us_phone, us_estado, us_adm, imageUrl FROM db_main WHERE us_email = %s AND us_password = %s",
                (email, password)
            )
            resultData = query.fetchall()
            connect.commit()
        except Exception as e:
            print(f"Error modelAuth: {e}")
            DTOData = ModelInterface("BAD_QUERY_RESPONSE")
            return DTOData
        DTOData = ModelInterface(resultData)
        return DTOData


    async def modelChangePasword(iduser, contranueva, contravieja):
        try:
            (connect, query) = await database_load()
            query.execute(
                "UPDATE db_main SET us_password=%s WHERE us_password = %s AND us_pk = %s",
                (contranueva, contravieja, iduser)
            )
            connect.commit()
            affected_rows = query.rowcount
            if affected_rows <= 0:
                DTOData = ModelInterface("BAD_QUERY_RESPONSE")
                return DTOData
        except Exception as e:
            print(f"Error modelChangePasword: {e}")
            DTOData = ModelInterface("BAD_QUERY_RESPONSE")
            return DTOData
        DTOData = ModelInterface("SUCCESS_QUERY_RESPONSE")
        return DTOData

    async def modelChangeImage(fileimage, user_id):
        try:
            (connect, query) = await database_load()
            query.execute(
                "UPDATE db_main SET imageUrl=%s WHERE us_pk = %s",
                (fileimage, user_id)
            )
            connect.commit()
        except Exception as e:
            print(f"Error modelChangeImage: {e}")
            DTOData = {'avatarUrl': "BAD_QUERY_RESPONSE"}, 200
            return DTOData
        DTOData = {'avatarUrl': fileimage}, 200
        return DTOData


    async def modelRegister(email, name, cedula, password, ubicacion, estado, telefono):
        try:
            (connect, query) = await database_load()
            query.execute(
                "INSERT INTO db_main(us_verified, us_name, us_password, us_ubicacion, us_email, us_estado, us_phone, us_adm, us_cedula) VALUES (0, %s, %s, %s, %s, %s, %s, 0, %s)",
                (name, password, ubicacion, email, estado, telefono, cedula)
            )
            connect.commit()
            DTOData = ModelInterface("SUCCESS_QUERY_RESPONSE")
            return DTOData
        except Exception as e:
            print(f"Error modelRegister: {e}")
            DTOData = ModelInterface("BAD_QUERY_RESPONSE")
            return DTOData


    async def Auditory(iduser, cambio, status):
        try:
            (connect, query) = await database_load()
            query.execute(
                "INSERT INTO db_audit(fg_user, audit_control, audit_change, audit_rank) VALUES (%s, %s, %s, 1)",
                (iduser, cambio, status)
            )
            connect.commit()
            DTOData = ModelInterface("SUCCESS_QUERY_RESPONSE")
            return DTOData
        except Exception as e:
            print(f"Error Auditory: {e}")

    async def modelCallAudit():
        try:
            connect, query = await database_load()
            query.execute("SELECT fg_user, audit_control, audit_change, audit_date FROM db_audit")
            resultData = query.fetchall()
            connect.commit()
            logs = []
            for row in resultData:
                logs.append({
                    "usuario": row[0],
                    "accion": row[2],
                    "detalle": row[1],
                    "fecha": row[3].isoformat()
                })
            return logs
        except Exception as e:
            print(f"Error al obtener auditoría: {e}")
            return []