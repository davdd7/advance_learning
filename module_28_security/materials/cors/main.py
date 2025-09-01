from flask import Flask, jsonify, request, Response, render_template_string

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
    response.headers['Content-Security-Policy'] = 'default-src "self"'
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

@app.route('/game', methods=['GET'])
def game_search():
    query = request.args.get('q', '')

    some_html_before_body = '''
        <html lang="en">
        <head>    
           <meta charset="UTF-8">
           <title>Title</title>
        </head>
        <body>
            <h2>
    '''

    some_html_after_body = '''
            </h2>
        </body>
        </html>
    '''
    print(some_html_before_body + query + some_html_after_body)
    return render_template_string(some_html_before_body + query + some_html_after_body)


if __name__ == '__main__':
    app.run(port=8080, debug=True)
