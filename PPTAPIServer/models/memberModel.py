from database.danQuery import database_load
from Interface.modelInterface import ModelInterface

class MemberModel:
    async def modelCallMember():
        try:
            (connect, query) = await database_load()
            query.execute(
                "SELECT us_pk, us_verified, us_name, us_cedula, us_ubicacion, us_email, us_phone, us_estado, us_adm, imageUrl FROM db_main"
            )
            resultData = query.fetchall()
            connect.commit()
        except Exception as e:
            print(f"Error modelCallMember: {e}")
            DTOData = ModelInterface("BAD_QUERY_RESPONSE")
            return DTOData
        DTOData = ModelInterface(resultData)
        return DTOData

    async def modelAcceptMember(iduser):
        try:
            (connect, query) = await database_load()
            query.execute(
                "UPDATE db_main SET us_verified='1' WHERE us_pk = %s",
                (iduser,)
            )
            connect.commit()
        except Exception as e:
            print(f"Error modelAcceptMember: {e}")
            DTOData = ModelInterface("BAD_QUERY_RESPONSE")
            return DTOData
        DTOData = ModelInterface("SUCCESS_QUERY_RESPONSE")
        return DTOData

    async def modelKickMember(iduser):
        try:
            connect, query = await database_load()
            query.execute(
                "DELETE FROM db_message WHERE fg_user = %s OR fg_touser = %s",
                (iduser, iduser)
            )
            query.execute(
                "DELETE FROM db_main WHERE us_pk = %s",
                (iduser,)
            )
            connect.commit()
        except Exception as e:
            print("ERROR:", e)
            return ModelInterface("BAD_QUERY_RESPONSE")
        return ModelInterface("DELETE_QUERY_RESPONSE")

    async def modelChangeMember(iduser, rol, correo, cedula, estado, ubicacion, telefono):
        try:
            (connect, query) = await database_load()
            query.execute(
                "UPDATE db_main SET us_cedula=%s, us_ubicacion=%s, us_email=%s, us_phone=%s, us_estado=%s, us_adm=%s WHERE us_pk = %s",
                (cedula, ubicacion, correo, telefono, estado, rol, iduser)
            )
            connect.commit()
        except Exception as e:
            print(f"Error modelChangeMember: {e}")
            DTOData = ModelInterface("BAD_QUERY_RESPONSE")
            return DTOData
        DTOData = ModelInterface("SUCCESS_QUERY_RESPONSE")
        return DTOData