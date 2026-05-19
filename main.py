from flask import Flask, make_response, jsonify, request
from db import Carros

app = Flask(__name__)
app.json.sort_keys = False


@app.route('/carros', methods=['GET'])
def get_carros():
    return make_response(
        jsonify(
            mensagem='Lista de carros.',
            dados=Carros
        )
    )


@app.route('/carros', methods=['POST'])
def create_carro():
    carro = request.json
    Carros.append(carro)

    return make_response(
        jsonify(
            mensagem='Carro cadastrado com sucesso',
            carro=carro
        )
    )


@app.route('/carros/<int:id>', methods=['PUT'])
def update_carro(id):

    carro_alterado = request.json

    for indice, carro in enumerate(Carros):

        if carro['id'] == id:

            Carros[indice].update(carro_alterado)

            return make_response(
                jsonify(
                    mensagem='Carro atualizado com sucesso.',
                    carro=Carros[indice]
                )
            )

    return make_response(
        jsonify(
            mensagem='Carro não encontrado.'
        )
    )


@app.route('/carros/<int:id>', methods=['DELETE'])
def delete_carro(id):

    for carro in Carros:

        if carro['id'] == id:

            Carros.remove(carro)

            return make_response(
                jsonify(
                    mensagem='Carro removido com sucesso.'
                )
            )

    return make_response(
        jsonify(
            mensagem='Carro não encontrado.'
        )
    )


app.run(debug=True)
#{
#    "id": 6,
#    "marca": "Fiat",
#    "modelo": "Elba",
#    "ano": 1997
#}