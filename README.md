# fuelito

Discord bot that works out how much fuel you need for a timed sim racing race.

```
!fuel <duration> <lap time> <litres per lap> [extra laps]
!fuel 45 1:42.350 2.8
```

- Duration: `45` (minutes), `90m`, `1:30` or `1h30`.
- Lap time: `1:42.350`, `1:42,35` or `102.35`.
- Laps are rounded up and one extra lap is added, since you finish the lap you're on when the clock runs out. Change it with the fourth argument.

The bot replies in Spanish.

## Usage

```
pip install -r requirements.txt
cp .env.example .env   # add your DISCORD_TOKEN
python bot.py
```

The bot needs the *Message Content* intent enabled in the Discord Developer Portal.

## Tests

```
pip install -r requirements-dev.txt
pytest
```
