from flask import Flask, render_template, session, redirect
from routes.auth import auth
from routes.clientes import clientes
from database import conectar

app = Flask(__name__)
app.secret_key = "123456"

app.register_blueprint(auth)
app.register_blueprint(clientes)

@app.route("/inicio")
def inicio():

    if "usuario" not in session:
        return redirect("/")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT COUNT(*) AS total FROM clientes")

    total = cursor.fetchone()["total"]

    conexion.close()

    return render_template(
        "index.html",
        total=total
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)