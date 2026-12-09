import os

import discord
from discord.ext import commands
from dotenv import load_dotenv

from utils import FormatoInvalido, fuel_needed, laps_needed, parse_duration, parse_lap_time

AYUDA = """Calcula el combustible para una carrera por tiempo.
!fuel <duración> <tiempo por vuelta> <litros por vuelta> [vueltas extra]
Duración: 45, 90m, 1:30 o 1h30
Ejemplo: !fuel 45 1:42.350 2.8"""

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"{bot.user} conectado a: {', '.join(g.name for g in bot.guilds)}")


@bot.command(name="fuel", help=AYUDA)
async def fuel(
    ctx: commands.Context,
    duration: str,
    lap_time: str,
    fuel_per_lap: str,
    extra_laps: int = 1,
):
    try:
        duration_s = parse_duration(duration)
        lap_time_s = parse_lap_time(lap_time)
        per_lap = float(fuel_per_lap.replace(",", "."))
    except (FormatoInvalido, ValueError) as e:
        await ctx.reply(f"{e}\n```{AYUDA}```")
        return

    laps = laps_needed(duration_s, lap_time_s, extra_laps)
    litres = fuel_needed(laps, per_lap)
    await ctx.reply(
        f"**{litres:.1f} L** para {laps} vueltas ({extra_laps} de margen incluida)."
    )


@fuel.error
async def fuel_error(ctx: commands.Context, error: commands.CommandError):
    if isinstance(error, (commands.MissingRequiredArgument, commands.BadArgument)):
        await ctx.reply(f"```{AYUDA}```")
    else:
        raise error


if __name__ == "__main__":
    load_dotenv()
    bot.run(os.environ["DISCORD_TOKEN"])
