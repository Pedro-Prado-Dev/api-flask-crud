from app import create_app

app = create_app()

if __name__ == "__main__":
    # debug=True recarrega o servidor ao salvar arquivos (útil em aula)
    app.run(host="127.0.0.1", port=5000, debug=True)
