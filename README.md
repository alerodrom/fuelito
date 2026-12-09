# fuelito

Bot de Discord que calcula el combustible para una carrera de simracing por tiempo.

```
!fuel <duración> <tiempo por vuelta> <litros por vuelta> [vueltas extra]
!fuel 45 1:42.350 2.8
```

- Duración: `45` (minutos), `90m`, `1:30` o `1h30`.
- Tiempo por vuelta: `1:42.350`, `1:42,35` o `102.35`.
- Redondea las vueltas hacia arriba y suma 1 de margen, porque al acabar el tiempo se termina la vuelta en curso. Cámbialo con el cuarto parámetro.

## Uso

```
pip install -r requirements.txt
cp .env.example .env   # pon tu DISCORD_TOKEN
python bot.py
```

El bot necesita el intent *Message Content* activado en el portal de desarrolladores de Discord.

## Tests

```
pip install -r requirements-dev.txt
pytest
```
