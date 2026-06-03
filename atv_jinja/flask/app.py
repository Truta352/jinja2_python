import funcoes
import dados
from flask import Flask, jsonify, request , render_template

app = Flask(__name__)

biblioteca = dados.carregar_do_arquivo()

@app.route('/biblioteca', methods=['GET', 'POST'])
@app.route('/biblioteca/<isbn>', methods=['GET', 'PUT', 'DELETE'])
def exibir_json(isbn=None):
    if request.method == 'GET':
        return render_template('lista.html', biblioteca=biblioteca), 200
    elif request.method == 'POST':
        novo_livro = request.get_json()
        biblioteca.append(novo_livro)
        dados.salvar_no_arquivo(biblioteca)
        return jsonify('Novo livro inserido'), 201
    elif request.method == 'PUT':
        alteracoes = request.get_json()
        for l in biblioteca:
            if l['isbn'] == isbn:
                for key, value in alteracoes.items():
                    l[key] = value
                dados.salvar_no_arquivo(biblioteca)
            return jsonify('Livro atualizado'), 200
    elif request.method == 'DELETE':
        for l in biblioteca:
            if l['isbn'] == isbn:
                biblioteca.remove(l)
                dados.salvar_no_arquivo(biblioteca) 
                return jsonify('Livro deletado com sucesso')
    return jsonify('Livro não encontrado'), 404


if __name__ == "__main__":
    app.run(debug=True)