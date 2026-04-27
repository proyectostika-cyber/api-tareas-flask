from flask import Flask, jsonify, request

app = Flask(__name__)

tareas = [
	{"id": 1, "titulo": "Leer sobre apis", "completada": False},
	{"id": 2, "titulo": "Probar Postman", "completada": True}
]

@app.get("/tareas")
def obtener_tareas():
	return jsonify(tareas), 200

@app.get("/tareas/<int:id>")
def obtener_tarea(id):
	for tarea in tareas:
		if tarea["id"] == id:
			return jsonify(tarea), 200

@app.post("/tareas")
def crear_tarea():
    datos = request.get_json()

    if not datos:
        return jsonify({"error": "Debe enviar un JSON"}), 400

    if "titulo" not in datos:
        return jsonify({"error": "Falta el campo 'titulo'"}), 400

    nuevo_id = tareas[-1]["id"] + 1 if tareas else 1

    nueva_tarea = {
        "id": nuevo_id,
        "titulo": datos["titulo"],
        "completada": datos.get("completada", False)
    }

    tareas.append(nueva_tarea)

    return jsonify(nueva_tarea), 201


@app.put("/tareas/<int:id>")
def actualizar_tarea(id):
    datos = request.get_json()

    if not datos:
        return jsonify({"error": "Debe enviar un JSON"}), 400

    for tarea in tareas:
        if tarea["id"] == id:
            if "titulo" in datos:
                tarea["titulo"] = datos["titulo"]

            if "completada" in datos:
                tarea["completada"] = datos["completada"]

            return jsonify(tarea), 200

    return jsonify({"error": "Tarea no encontrada"}), 404


@app.delete("/tareas/<int:id>")
def eliminar_tarea(id):
    for tarea in tareas:
        if tarea["id"] == id:
            tareas.remove(tarea)
            return jsonify({"mensaje": "Tarea eliminada correctamente"}), 200

    return jsonify({"error": "Tarea no encontrada"}), 404


if __name__ == "__main__":
    app.run(debug=True)
