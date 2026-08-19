import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="$", intents=intents)

ROLES_TO_KEEP = ["verify", "trade", "smart"]

@bot.event
async def on_ready():
    print(f"{bot.user} is online and ready!")
    await bot.change_presence(activity=discord.Game(name="$temp to reset roles"))

@bot.command()
@commands.has_permissions(administrator=True)
async def temp(ctx):
    """Remove all roles from the user, then re-add only verify, trade, smart."""
    member = ctx.author

    if isinstance(member, discord.User):
        await ctx.send("This command only works in a server.")
        return

    roles_to_add = []
    missing_roles = []

    for role_name in ROLES_TO_KEEP:
        role = discord.utils.get(ctx.guild.roles, name=role_name)
        if role:
            roles_to_add.append(role)
        else:
            missing_roles.append(role_name)

    # Remove all roles except @everyone
    roles_to_remove = [r for r in member.roles if r != ctx.guild.default_role]

    try:
        await member.remove_roles(*roles_to_remove, reason="$temp role reset")
        if roles_to_add:
            await member.add_roles(*roles_to_add, reason="$temp role reset")
    except discord.Forbidden:
        await ctx.send("I don't have permission to manage that user's roles. Make sure my role is above theirs.")
        return

    msg = f"✅ {member.mention} — all roles removed, re-added: **{', '.join(ROLES_TO_KEEP)}**"
    if missing_roles:
        msg += f"\n⚠️ Couldn't find these roles: {', '.join(missing_roles)}"
    await ctx.send(msg)

@temp.error
async def temp_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ This command is for admins only.")

bot.run(os.getenv("DISCORD_TOKEN"))