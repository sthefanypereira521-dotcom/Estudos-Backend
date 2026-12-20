from test_Simular_uma_falha import buscar_usuario

def test_api_foi_chamada(mocker):
    api = mocker.Mock()
    api.buscar.return_value = {"nome": "Ana"}

    resultado = buscar_usuario(api)

    assert resultado == {"nome": "Ana"}
    api.buscar.assert_called_once_with(10)
