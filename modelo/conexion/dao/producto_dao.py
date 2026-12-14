from decimal import Decimal

from flask import app, flash, render_template, request
from modelo.conexion.conexionbd import ConexionBD
from server import login_required
from server import login_required


class ProductoDAO:
    @staticmethod
    def _limpiar_fila(fila):
        """Quita espacios sobrantes en columnas char(n) y normaliza el tipo money."""
        if not fila:
            return None
        producto = dict(fila)
        if producto.get("clave") is not None:
            producto["clave"] = str(producto["clave"]).strip()
        if producto.get("unidad") is not None:
            producto["unidad"] = str(producto["unidad"]).strip()
        if producto.get("precio") is not None:
            precio_str = str(producto["precio"]).replace("$", "").replace(",", "").strip()
            try:
                producto["precio"] = Decimal(precio_str)
            except Exception:
                pass
        return producto

    def consultar(self):
        """Llama a inventarios.fn_consultar_productos() y devuelve una lista de dicts."""
        bd = ConexionBD()
        if not bd.conectar():
            raise ConnectionError("No se pudo conectar a la base de datos.")
        try:
            with bd.obtener_conexion().cursor() as cur:
                cur.execute("SELECT * FROM inventarios.fn_consultar_productos();")
                filas = cur.fetchall()
                return [self._limpiar_fila(f) for f in filas]
        finally:
            bd.desconectar()

    def buscar(self, clave):
        """Llama a inventarios.fn_buscar_producto(p_clave) y devuelve un dict o None."""
        bd = ConexionBD()
        if not bd.conectar():
            raise ConnectionError("No se pudo conectar a la base de datos.")
        try:
            with bd.obtener_conexion().cursor() as cur:
                cur.execute(
                    "SELECT * FROM inventarios.fn_buscar_producto(%s);",
                    (clave.strip(),),
                )
                fila = cur.fetchone()
                return self._limpiar_fila(fila)
        finally:
            bd.desconectar()

    def insertar(self, clave, descripcion, unidad, precio, existencia):
        """Llama a inventarios.sp_insertar_producto y devuelve el mensaje NOTICE."""
        bd = ConexionBD()
        if not bd.conectar():
            raise ConnectionError("No se pudo conectar a la base de datos.")
        try:
            precio_dec = Decimal(str(precio))
            with bd.obtener_conexion().cursor() as cur:
                cur.execute(
                    "CALL inventarios.sp_insertar_producto(%s, %s, %s, %s::numeric::money, %s);",
                    (
                        clave.strip(),
                        descripcion.strip(),
                        unidad.strip(),
                        precio_dec,
                        int(existencia),
                    ),
                )
            bd.confirmar()
            avisos = bd.obtener_avisos()
            return " | ".join(avisos) if avisos else "Operación ejecutada sin avisos."
        except Exception:
            bd.deshacer()
            raise
        finally:
            bd.desconectar()

    def modificar(self, clave, descripcion, unidad, precio, existencia):
        """Llama a inventarios.sp_modificar_producto y devuelve el mensaje NOTICE."""
        bd = ConexionBD()
        if not bd.conectar():
            raise ConnectionError("No se pudo conectar a la base de datos.")
        try:
            precio_dec = Decimal(str(precio))
            with bd.obtener_conexion().cursor() as cur:
                cur.execute(
                    "CALL inventarios.sp_modificar_producto(%s, %s, %s, %s::numeric::money, %s);",
                    (
                        clave.strip(),
                        descripcion.strip(),
                        unidad.strip(),
                        precio_dec,
                        int(existencia),
                    ),
                )
            bd.confirmar()
            avisos = bd.obtener_avisos()
            return " | ".join(avisos) if avisos else "Operación ejecutada sin avisos."
        except Exception:
            bd.deshacer()
            raise
        finally:
            bd.desconectar()

    def eliminar(self, clave):
        """Llama a inventarios.sp_eliminar_producto y devuelve el mensaje NOTICE."""
        bd = ConexionBD()
        if not bd.conectar():
            raise ConnectionError("No se pudo conectar a la base de datos.")
        try:
            with bd.obtener_conexion().cursor() as cur:
                cur.execute(
                    "CALL inventarios.sp_eliminar_producto(%s);",
                    (clave.strip(),),
                )
            bd.confirmar()
            avisos = bd.obtener_avisos()
            return " | ".join(avisos) if avisos else "Operación ejecutada sin avisos."
        except Exception:
            bd.deshacer()
            raise
        finally:
            bd.desconectar() 
@app.route("/productos")
@login_required
def productos():
            clave_busqueda = request.args.get("clave", "").strip()
            lista_productos = []

try:
        producto_dao = ProductoDAO()
        if clave_busqueda:
            encontrado = producto_dao.buscar(clave_busqueda)
            if encontrado:
                lista_productos = [encontrado]
        else:
            lista_productos = producto_dao.consultar()
except Exception as e:
        flash(f"Error al consultar productos: {e}", "danger")

        return render_template(
            "productos.html",
            productos=lista_productos,
            clave_busqueda=clave_busqueda,) 