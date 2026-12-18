import os
from flask import Flask, render_template, request

app = Flask(__name__)

# Tasas mensuales según el plazo del ejercicio:
# 6 meses = 1.2%, 12 meses = 1.5%, 24 meses = 1.7%, 36 meses = 1.8%.
TASAS = {
    6: 1.2,
    12: 1.5,
    24: 1.7,
    36: 1.8,
}


@app.route("/", methods=["GET", "POST"])
def index():
    resultados = []
    errores = []

    if request.method == "POST":
        nombres = request.form.getlist("nombre[]")
        capitales = request.form.getlist("capital[]")
        plazos = request.form.getlist("plazo[]")

        cantidad = max(len(nombres), len(capitales), len(plazos))

        for i in range(cantidad):
            nombre = nombres[i].strip() if i < len(nombres) else ""
            capital_texto = capitales[i].strip() if i < len(capitales) else ""
            plazo_texto = plazos[i].strip() if i < len(plazos) else ""

            if not nombre:
                errores.append(f"Estudiante {i + 1}: escriba el nombre.")
                continue

            try:
                capital = float(capital_texto)
                if capital <= 0:
                    raise ValueError
            except ValueError:
                errores.append(f"{nombre}: el capital debe ser un número mayor que cero.")
                continue

            try:
                plazo = int(plazo_texto)
            except ValueError:
                plazo = None

            tasa = TASAS.get(plazo)

            if tasa is None:
                resultados.append({
                    "nombre": nombre,
                    "capital": capital,
                    "plazo": plazo_texto or "No válido",
                    "tasa": "No válida",
                    "interes": "—",
                    "total": "—",
                    "estado": "Plazo no válido"
                })
            else:
                interes = capital * (tasa / 100) * plazo
                total = capital + interes
                resultados.append({
                    "nombre": nombre,
                    "capital": f"{capital:.2f}",
                    "plazo": plazo,
                    "tasa": f"{tasa:.1f}%",
                    "interes": f"{interes:.2f}",
                    "total": f"{total:.2f}",
                    "estado": "Calculado"
                })

        if not nombres:
            errores.append("Agregue al menos un estudiante.")

    return render_template("index.html", resultados=resultados, errores=errores)


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
