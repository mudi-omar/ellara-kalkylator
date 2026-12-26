from ellara import ohms_lag, effekt, serie, parallell, trefas_effekt
import math

def test_ohms_lag():
    assert ohms_lag(strom=2, resistans=12) == 24
    assert ohms_lag(spanning=24, resistans=12) == 2
    assert ohms_lag(spanning=24, strom=2) == 12

def test_effekt():
    assert effekt(230, 2) == 460

def test_serie_parallell():
    assert serie([10, 20, 30]) == 60
    assert parallell([10, 10]) == 5

def test_trefas():
    assert math.isclose(trefas_effekt(400, 16, 1.0), math.sqrt(3) * 400 * 16)
