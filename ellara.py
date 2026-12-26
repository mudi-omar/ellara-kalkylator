"""Ellära-kalkylator: Ohms lag, effekt, serie/parallell och trefas."""
import math

def ohms_lag(spanning=None, strom=None, resistans=None):
    """Beräkna saknad storhet ur U = R * I."""
    if spanning is None: return resistans * strom
    if strom is None: return spanning / resistans
    if resistans is None: return spanning / strom
    raise ValueError("Ange exakt två av spanning, strom, resistans")

def effekt(spanning, strom):
    """Elektrisk effekt P = U * I (watt)."""
    return spanning * strom

def serie(resistanser):
    """Total resistans i serie."""
    return sum(resistanser)

def parallell(resistanser):
    """Total resistans parallellt."""
    return 1 / sum(1 / r for r in resistanser)

def trefas_effekt(huvudspanning, strom, effektfaktor=1.0):
    """Aktiv effekt i trefassystem: P = sqrt(3) * U * I * cos(phi)."""
    return math.sqrt(3) * huvudspanning * strom * effektfaktor

if __name__ == "__main__":
    print("U =", ohms_lag(strom=2, resistans=12), "V")
    print("P =", effekt(230, 4.35), "W")
    print("Serie:", serie([10, 20, 30]), "ohm")
    print("Parallell:", round(parallell([10, 10]), 2), "ohm")
    print("Trefas:", round(trefas_effekt(400, 16, 0.85), 1), "W")
