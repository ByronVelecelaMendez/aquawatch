import dataclasses

import pytest

from src.core.tipos import Ok, Err, ErrorParseo


def test_ok_es_inmutable():
    r = Ok(5)
    with pytest.raises(dataclasses.FrozenInstanceError):
        r.valor = 6


def test_err_guarda_el_error():
    e = Err(ErrorParseo(linea=9, campo="temperatura", texto="abc"))
    assert e.error.texto == "abc"
