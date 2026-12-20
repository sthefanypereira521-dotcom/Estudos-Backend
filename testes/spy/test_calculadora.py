import calculadora


def test_spy_observa_soma(mocker):
    spy = mocker.spy(calculadora, "somar")

    resultado = calculadora.somar(2, 3)

    assert resultado == 5
    spy.assert_called_once_with(2, 3)
