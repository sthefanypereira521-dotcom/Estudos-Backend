import precos


def test_preco_com_desconto_controlado(mocker):
    mock = mocker.patch(
        "precos.obter_desconto",
        return_value=0.20
    )

    resultado = precos.calcular_preco_final(100)

    assert resultado == 80
    mock.assert_called_once()
