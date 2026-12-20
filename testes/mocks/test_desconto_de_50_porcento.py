import loja

def test_desconto_de_50_porcento(mocker):
    mocker.patch("loja.taxa_desconto", return_value=0.50)

    resultado = loja.calcular_preco(100)

    assert resultado == 50
