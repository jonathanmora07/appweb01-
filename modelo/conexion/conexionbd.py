import os
import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv


class ConexionBD:
    def __init__(self):
        self.conexion = None
        self.avisos = []

    def _capturar_aviso(self, diag):
        """Callback para almacenar los mensajes RAISE NOTICE de PostgreSQL."""
        if diag.message_primary:
            self.avisos.append(diag.message_primary)

    def conectar(self):
        try:
            load_dotenv(override=True)
            self.avisos = []
            self.conexion = psycopg.connect(
                host=os.environ["DB_HOST"],
                port=os.environ.get("DB_PORT", "5432"),
                dbname=os.environ["DB_NAME"],
                user=os.environ["DB_USER"],
                password=os.environ["DB_PASSWORD"],
                row_factory=dict_row,
            )
            self.conexion.add_notice_handler(self._capturar_aviso)
            print("Conexión exitosa a la base de datos.")
            return True
        except Exception as e:
            print(f"Error al conectar a la base de datos: {e}")
            return False

    def confirmar(self):
        """Confirma (commit) los cambios pendientes en la transacción."""
        if self.conexion:
            self.conexion.commit()

    def deshacer(self):
        """Revierte (rollback) los cambios si ocurrió un error."""
        if self.conexion:
            self.conexion.rollback()

    def obtener_avisos(self):
        """Devuelve los mensajes RAISE NOTICE capturados y limpia la lista."""
        mensajes = list(self.avisos)
        self.avisos.clear()
        return mensajes

    def desconectar(self):
        if self.conexion:
            self.conexion.close()
            self.conexion = None
            print("Conexión cerrada.")

    def obtener_conexion(self):
        return self.conexion 