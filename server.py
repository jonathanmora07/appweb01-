import os
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash
from dotenv import load_dotenv

from modelo.conexion.conexionbd import ConexionBD
from modelo.conexion.dao.usuario_dao import UsuarioDAO
from modelo.conexion.dao.producto_dao import ProductoDAO

load_dotenv(override=True)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "clave_respaldo_desarrollo")


def login_required(f):
    """Decorador que verifica si existe una sesión activa antes de entrar a la ruta."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "nickname" not in session:
            flash("Debes iniciar sesión para acceder a esta sección.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function


@app.route("/")
def home():
    return render_template(
        "index.html",
        titulo="Inicio",
        mensaje="Bienvenido a la website de la UDL-ICO",
    )


@app.route("/servicios")
def servicios():
    return render_template(
        "servicios.html",
        mensaje="Estos son los servicios que ofrecemos.",
    )


@app.route("/contacto")
def contacto():
    return render_template(
        "contacto.html",
        mensaje="Contáctanos para más información.",
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        nickname = request.form.get("nickname", "").strip()
        password = request.form.get("password", "")

        try:
            usuario_dao = UsuarioDAO()
            usuario = usuario_dao.validar(nickname, password)

            if usuario:
                session["nickname"] = usuario["nickname"]
                session["nombre"] = usuario["nombre"]
                flash(f"Bienvenido, {usuario['nombre']}.", "success")
                return redirect(url_for("productos"))
            else:
                flash("Usuario o contraseña incorrectos.", "danger")
        except Exception as e:
            flash(f"Error al validar credenciales: {e}", "danger")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Has cerrado sesión correctamente.", "info")
    return redirect(url_for("login"))


@app.route("/productos")
@login_required
def productos():
    clave_busqueda = request.args.get("clave", "").strip()
    lista_productos = []

    try:
        producto_dao = ProductoDAO()
        if clave_busqueda:
            encontrado = producto_dao.buscar(clave_busqueda)
            lista_productos = [encontrado] if encontrado else []
        else:
            lista_productos = producto_dao.consultar()
    except Exception as exc:
        flash(f"Error al consultar productos: {exc}", "danger")

    return render_template(
        "productos.html",
        mensaje="Estos son los productos que ofrecemos.",
        productos=lista_productos,
        clave_busqueda=clave_busqueda,
    )


@app.route("/productos/agregar", methods=["POST"])
@login_required
def agregar_producto():
    clave = request.form.get("clave", "").strip()
    descripcion = request.form.get("descripcion", "").strip()
    unidad = request.form.get("unidad", "").strip()
    precio = request.form.get("precio", "").strip()
    existencia = request.form.get("existencia", "").strip()

    if not all([clave, descripcion, unidad, precio, existencia]):
        flash("Todos los campos son obligatorios.", "warning")
        return redirect(url_for("productos"))

    try:
        precio_numero = float(precio)
        existencia_numero = int(existencia)
        if precio_numero < 0 or existencia_numero < 0:
            raise ValueError
        aviso = ProductoDAO().insertar(
            clave, descripcion, unidad, precio_numero, existencia_numero
        )
        flash(aviso, "success")
    except (ValueError, OverflowError):
        flash("Precio o existencia tienen un formato inválido.", "warning")
    except Exception as exc:
        flash(f"No se pudo agregar el producto: {exc}", "danger")

    return redirect(url_for("productos"))


@app.route("/productos/modificar", methods=["POST"])
@login_required
def modificar_producto():
    clave = request.form.get("clave", "").strip()
    descripcion = request.form.get("descripcion", "").strip()
    unidad = request.form.get("unidad", "").strip()
    precio = request.form.get("precio", "").strip()
    existencia = request.form.get("existencia", "").strip()

    if not all([clave, descripcion, unidad, precio, existencia]):
        flash("Todos los campos son obligatorios.", "warning")
        return redirect(url_for("productos"))

    try:
        precio_numero = float(precio)
        existencia_numero = int(existencia)
        if precio_numero < 0 or existencia_numero < 0:
            raise ValueError
        aviso = ProductoDAO().modificar(
            clave, descripcion, unidad, precio_numero, existencia_numero
        )
        flash(aviso, "success")
    except (ValueError, OverflowError):
        flash("Precio o existencia tienen un formato inválido.", "warning")
    except Exception as exc:
        flash(f"No se pudo modificar el producto: {exc}", "danger")

    return redirect(url_for("productos"))


@app.route("/productos/eliminar", methods=["POST"])
@login_required
def eliminar_producto():
    clave = request.form.get("clave", "").strip()
    if not clave:
        flash("No se indicó la clave del producto.", "warning")
        return redirect(url_for("productos"))

    try:
        aviso = ProductoDAO().eliminar(clave)
        flash(aviso, "success")
    except Exception as exc:
        flash(f"No se pudo eliminar el producto: {exc}", "danger")

    return redirect(url_for("productos"))


@app.route("/conectar_bd", methods=["POST"])
def conectar_bd():
    bd = ConexionBD()
    if bd.conectar():
        bd.desconectar()
        return render_template(
            "index.html",
            titulo="Home",
            mensaje="Bienvenido a la página de inicio",
        )
    else:
        return render_template(
            "errorbd.html",
            titulo="Error",
            mensaje="No se pudo conectar a la base de datos",
        )


if __name__ == "__main__":
    app.run(debug=True, port=5050) 