from flask import Blueprint, render_template, request, redirect, session, flash
from database import conectar

clientes = Blueprint("clientes", __name__)

# Listar clientes
@clientes.route("/clientes")
def listar_clientes():

    if "usuario" not in session:
        return redirect("/")

    buscar = request.args.get("buscar", "").strip()

    conexion = conectar()
    cursor = conexion.cursor()

    if buscar:

        sql = """
        SELECT *
        FROM clientes
        WHERE nombre LIKE %s
           OR apellido LIKE %s
           OR correo LIKE %s
        ORDER BY id DESC
        """

        dato = "%" + buscar + "%"

        cursor.execute(sql, (dato, dato, dato))

    else:

        cursor.execute("""
            SELECT *
            FROM clientes
            ORDER BY id DESC
        """)

    datos = cursor.fetchall()

    conexion.close()

    return render_template(
        "clientes.html",
        clientes=datos,
        buscar=buscar
    )


# Guardar cliente
import re

@clientes.route("/clientes/guardar", methods=["POST"])
def guardar_cliente():

    nombre = request.form["nombre"].strip()
    apellido = request.form["apellido"].strip()
    correo = request.form["correo"].strip()
    telefono = request.form["telefono"].strip()

    # Validar campos vacíos
    if not nombre or not apellido or not correo or not telefono:
        flash("Todos los campos son obligatorios.", "danger")
        return redirect("/clientes")

    # Validar correo
    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    if not re.match(patron, correo):
        flash("El correo no es válido.", "danger")
        return redirect("/clientes")

    # Validar teléfono
    if not telefono.isdigit():
        flash("El teléfono solo puede contener números.", "danger")
        return redirect("/clientes")

    conexion = conectar()
    cursor = conexion.cursor()

    # Verificar correo duplicado
    cursor.execute(
        "SELECT id FROM clientes WHERE correo=%s",
        (correo,)
    )

    if cursor.fetchone():
        conexion.close()
        flash("El correo ya existe.", "warning")
        return redirect("/clientes")

    sql = """
        INSERT INTO clientes
        (nombre,apellido,correo,telefono)
        VALUES(%s,%s,%s,%s)
    """

    cursor.execute(sql, (nombre, apellido, correo, telefono))

    conexion.commit()
    conexion.close()

    flash("Cliente registrado correctamente.", "success")

    return redirect("/clientes")


# Editar cliente
@clientes.route("/clientes/editar/<int:id>", methods=["POST"])
def editar_cliente(id):

    nombre = request.form["nombre"]
    apellido = request.form["apellido"]
    correo = request.form["correo"]
    telefono = request.form["telefono"]

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    UPDATE clientes
    SET nombre=%s,
        apellido=%s,
        correo=%s,
        telefono=%s
    WHERE id=%s
    """

    cursor.execute(sql, (nombre, apellido, correo, telefono, id))

    conexion.commit()
    conexion.close()

    return redirect("/clientes")


# Eliminar cliente
@clientes.route("/clientes/eliminar/<int:id>")
def eliminar_cliente(id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM clientes WHERE id=%s", (id,))

    conexion.commit()
    conexion.close()

    return redirect("/clientes")