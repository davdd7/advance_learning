from flask import Flask, jsonify, request, Response

app = Flask(__name__)


@app.route('/', methods=['GET'])
def handler():
    print(request.headers)
    return jsonify({"Hello": "User"})


@app.after_request
def add_cors(response: Response):
    response.headers['Access-Control-Allow-Origin'] = 'https://www.etm.ru'
    response.headers['Access-Control-Allow-Methods'] = 'POST, GET'
    response.headers['Access-Control-Allow-Headers'] = 'X-My-Fancy-Header, Content-Type'
    return response

@app.route('/user', methods=['POST'])
def hello_user():
    print(request.headers)
    username = request.json.get('name')
    header = request.headers.get('X-My-Fancy-Header')
    if header == 'hi there':
        return f'{username} say {header}'
    return jsonify({
        'HELLO': username,
        'header': header
    })


if __name__ == '__main__':
    app.run(port=8080, debug=True)
