from flask import Blueprint, render_template, request, redirect, session, flash
from database import conectar

auth = Blueprint("auth", __name__)

@auth.route("/")
def login():
    return render_template("login.html")


@auth.route("/login", methods=["POST"])
def validar_login():

    usuario = request.form["usuario"]
    password = request.form["password"]

    conexion = conectar()
    cursor = conexion.cursor()

    sql = "SELECT * FROM usuarios WHERE usuario=%s AND password=%s"
    cursor.execute(sql, (usuario, password))

    resultado = cursor.fetchone()

    conexion.close()

    if resultado:
        session["usuario"] = resultado["usuario"]
        return redirect("/inicio")

    flash("Usuario o contraseña incorrectos")
    return redirect("/")