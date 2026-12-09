"""Cálculo de vueltas y combustible para carreras por tiempo."""

import math
import re


class FormatoInvalido(ValueError):
    pass


def parse_lap_time(value: str) -> float:
    """Tiempo por vuelta en segundos.

    Acepta "1:42.350", "1:42,35", "102.35" y el formato antiguo "1:42:350".
    """
    value = value.strip().replace(",", ".")
    m = re.fullmatch(r"(?:(\d+):)?(\d+)(?:[.:](\d{1,3}))?", value)
    if not m:
        raise FormatoInvalido(f"Tiempo por vuelta no válido: {value!r}")
    minutes, seconds, fraction = m.groups()
    total = int(minutes or 0) * 60 + int(seconds)
    if fraction:
        total += int(fraction) / 10 ** len(fraction)
    if minutes and int(seconds) >= 60:
        raise FormatoInvalido(f"Segundos fuera de rango: {value!r}")
    if total <= 0:
        raise FormatoInvalido("El tiempo por vuelta tiene que ser mayor que 0")
    return total


def parse_duration(value: str) -> float:
    """Duración de la carrera en segundos.

    Acepta minutos ("45"), horas y minutos ("1:30", "1h30", "2h") o "90m".
    """
    value = value.strip().lower()
    patterns = [
        r"(?P<m>\d+)m?",
        r"(?P<h>\d+):(?P<m>\d{2})",
        r"(?P<h>\d+)h(?:(?P<m>\d{1,2})m?)?",
    ]
    for pattern in patterns:
        m = re.fullmatch(pattern, value)
        if m:
            parts = m.groupdict()
            total = int(parts.get("h") or 0) * 3600 + int(parts.get("m") or 0) * 60
            if total <= 0:
                break
            return total
    raise FormatoInvalido(f"Duración no válida: {value!r}")


def laps_needed(duration_s: float, lap_time_s: float, extra_laps: int = 1) -> int:
    """Vueltas a cargar en una carrera por tiempo.

    Al acabar el tiempo se completa la vuelta en curso, así que se redondea
    hacia arriba y se suma una vuelta de margen por defecto.
    """
    return math.ceil(duration_s / lap_time_s) + extra_laps


def fuel_needed(laps: int, fuel_per_lap: float) -> float:
    """Litros necesarios, redondeados hacia arriba a 0,1 L."""
    return math.ceil(laps * fuel_per_lap * 10) / 10
