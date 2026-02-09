import discord
from discord.ext import commands
import platform  

# 1. Bot Setup 
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='&', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')

# 2. Check Network Latency (Command)
@bot.command()
async def ping(ctx):
    await ctx.send(f'❗ Latency: {round(bot.latency * 1000)}ms')

# 3. Hardware & OS Audit (Command)
@bot.command()
async def status(ctx):
    info = f"Operating System: {platform.system()}\nVersion: {platform.release()}"
    await ctx.send(f"🖥️ **System Diagnostics:**\n{info}")

# 4. Automated Help Desk (Command)
@bot.command()
async def helpdesk(ctx):
    await ctx.send("🎫 Support Ticket System: Please contact the admin for hardware troubleshooting.")

# Replacing 'TOKEN' with my actual bot token from the Discord Developer Portal
bot.run('TOKEN')