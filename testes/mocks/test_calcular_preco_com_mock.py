import loja


def test_calcular_preco_com_mock(mocker):
    mocker.patch("loja.taxa_desconto", return_value=0.20)

    resultado = loja.calcular_preco(100)

    assert resultado == 80
