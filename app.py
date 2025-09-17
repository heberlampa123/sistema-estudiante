from flask import Flask, jsonify, request

app = Flask(__name__)

# Ej 1

@app.route('/')
def home():
    return "Bienvenido al sistema de estudiantes"    

# devuelve en json
@app.route('/curso')
def curso():
    return {'curso': 'Gestion de estudiantes', 'semestre':'II-2025' ,'estudiante': 'Heber Lampa'}
    
    
# Ej 2

estudiantes = [
    {'id': 1, 'nombre': 'Ana Flores', 'carrera': 'Auditoria'},
    {'id': 2, 'nombre': 'Luis loza', 'carrera': 'Sistemas'},
    {'id': 3, 'nombre': 'Marta pinto', 'carrera': 'Derecho'},
]

#GET : obtener todas las tareas
@app.route('/estudiantes', methods=['GET'])
def listar_estudiantes():
    return jsonify(estudiantes)

#GET : obtener un estudiante por id
@app.route('/estudiantes/<int:estudiante_id>', methods=['GET'])
def obtener_estudiante(estudiante_id):
    estudiante = None
    for e in estudiantes:
        if e['id'] == estudiante_id:
            estudiante = e
            break
    if estudiante:
        return jsonify({
            'mensaje': 'Estudiante encontrado correctamente',
            'estudiante': estudiante
        }), 200
    return jsonify({'Error': 'Estudiante no encontrado'}), 404


#Post : crear un nuevo estudiante
@app.route('/estudiantes', methods=['POST'])
def crear_estudiante():
    nuevo_estudiante = {
        'id': len(estudiantes) + 1,
        'nombre': request.json.get('nombre'),
        'carrera': request.json.get('carrera')
    }
    estudiantes.append(nuevo_estudiante)
    return jsonify({
        'mensaje': 'Estudiante agregado correctamente',
        'estudiante': nuevo_estudiante
    }), 201

# ejecutar la pagina de reqbin.com con:
# 1. url: http://
# 2. metodo: POST
# 3. Body-Formato Json:
#    {"tarea": "Estudiar python", "Completada":false}


#Delete: eliminar un estudiante por id
@app.route('/estudiantes/<int:estudiante_id>', methods=['DELETE'])
def eliminar_estudiante(estudiante_id):
    global estudiantes #indicar que se va a usar la variable global estudiantes
    estudiantes = [e for e in estudiantes if e['id'] != estudiante_id] #filtrar la lista de estudiantes para eliminar el estudiante con el id especificado
    return jsonify({'Mensaje': 'Estudiante eliminado correctamente'}) #retornar un mensaje de confirmacion

# ejecutar la pagina de reqbin.com con:
# 1. url: http://
# 2. metodo: DELETE

if __name__ == '__main__':
    app.run(debug=True)