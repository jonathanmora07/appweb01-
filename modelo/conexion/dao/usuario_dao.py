from modelo.conexion.conexionbd import ConexionBD


class UsuarioDAO:
    def validar(self, nickname, password):
        """Llama a mantenimiento.fn_validar_usuario y devuelve dict {nickname, nombre} o None."""
        bd = ConexionBD()
        if not bd.conectar():
            raise ConnectionError("No se pudo conectar a la base de datos.")
        try:
            with bd.obtener_conexion().cursor() as cur:
                cur.execute(
                    "SELECT * FROM mantenimiento.fn_validar_usuario(%s, %s);",
                    (nickname, password),
                )
                fila = cur.fetchone()
                if fila:
                    return {
                        "nickname": str(fila["nickname"]).strip(),
                        "nombre": str(fila["nombre"]).strip(),
                    }
                return None
        finally:
            bd.desconectar() 