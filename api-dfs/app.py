from flask import Flask, request, jsonify
from flask_cors import CORS
from arbol import Nodo
from mapa import CONEXIONES

app = Flask(__name__)
CORS(app)

def buscar_DFS(inicio, objetivo):
    nodo_inicial = Nodo(inicio)
    frontera = [nodo_inicial]
    visitados = []

    while frontera:
        nodo = frontera.pop() # LIFO
        if nodo.get_datos() == objetivo:
            return nodo
        
        visitados.append(nodo.get_datos())
        for ciudad, costo in CONEXIONES.get(nodo.get_datos(), {}).items():
            hijo = Nodo(ciudad)
            hijo.set_padre(nodo)
            hijo.set_costo(nodo.get_costo() + costo)
            if not hijo.en_lista(frontera) and hijo.get_datos() not in visitados:
                frontera.append(hijo)
    return None

@app.route('/resolver', methods=['POST'])
def resolver():
    data = request.get_json()
    resultado = buscar_DFS(data['inicio'], data['objetivo'])
    if resultado:
        camino = []
        actual = resultado
        while actual:
            camino.append({"ciudad": actual.get_datos(), "costo": actual.get_costo()})
            actual = actual.get_padre()
        return jsonify({"camino": camino[::-1]})
    return jsonify({"error": "No se encontró camino"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)