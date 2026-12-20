from di.container import Container

if __name__ == '__main__':
    container = Container()
    app = container.get_app()
    app.run(debug=True, port=5000)