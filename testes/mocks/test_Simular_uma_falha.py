def buscar_usuario(api):
    return api.buscar(10)


def test_buscar_usuario_com_erro(mocker):
    api = mocker.Mock()
    api.buscar.side_effect = ValueError("Usuário não encontrado")

    try:
        buscar_usuario(api)
        assert False
    except ValueError as erro:
        assert str(erro) == "Usuário não encontrado"
