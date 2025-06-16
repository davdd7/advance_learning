import json
import time


class MyWSGIApp:
    def __init__(self, name):
        self.name = name
        self.routes = {}

    def __call__(self, environ, start_response):
        request_uri = environ.get('REQUEST_URI', '/')
        path = request_uri.split('?')[0]

        handlers, kwargs = self._find_route_handler(path)

        if handlers:
            response_body = handlers(**kwargs)
            status = '200 OK'
        else:
            response_body = json.dumps({'error': '404 Not Found'}, indent=4)
            status = '404 Not Found'

        response_headers = [
            ('Content-Type', 'application/json'),
            ('Content-Length', str(len(response_body)))
        ]

        start_response(status, response_headers)

        return [response_body.encode('utf-8')]


    def _find_route_handler(self, path):
        for route_pattern, handler in self.routes.items():
            if route_pattern == path:
                return handler, {}

            if '<' in route_pattern and '>' in route_pattern:
                base_path = route_pattern.split('<')[0]
                if path.startswith(base_path):
                    param_name = route_pattern.split('<')[1].split('>')[0]
                    param_value = path[len(base_path):].split('/')[0]

                    return handler, {param_name: param_value}

        return None, None



    def route(self, path):
        def decorator(handler):
            self.routes[path] = handler
            return handler
        return decorator


    @classmethod
    def jsonify(cls, **kwargs):
        return json.dumps(kwargs, indent=4)


application = MyWSGIApp(__name__)


@application.route('/hello')
@application.route('/hello/<username>')
def hello_world(username='world'):
    return application.jsonify(message='hello', name=username)


@application.route('/long_task')
def long_task():
    time.sleep(300)
    return application.jsonify(message='We did it!')
