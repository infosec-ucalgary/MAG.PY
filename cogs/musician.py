import discord
from discord import app_commands
from discord.ext import commands


class Musician(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.queues = {}
        # TODO: Implement seperate dashboards for each server
        #           - Each dashboard updates when user calls play/remove 
        self.dashboards = {}

    # Helper function to separate queues for each server
    def get_queue(self, guild_id: int):
        if guild_id not in self.queues:
            self.queues[guild_id] = []

        return self.queues[guild_id]


    # Create queue dashboard
    def build_queue_embed(self, guild_id: int):
        songs = self.get_queue(guild_id)

        queue_message = ""
        if not songs:
            queue_message = "The queue is empty."
        else:
            for index, song in enumerate(songs, start=1):
                queue_message += f"{index}. {song}\n"

        embed = discord.Embed(title="Music queue", description="No song is playing.", color=discord.Color.purple())
        embed.add_field(name="Up next", value=queue_message, inline=False)

        return embed


    # Show queue
    @app_commands.command(name="queue", description="Show the music queue and controls")
    @app_commands.guild_only()
    async def queue(self, interaction: discord.Interaction):
        message = "Here is your current music queue!"

        embed = self.build_queue_embed(interaction.guild_id)

        await interaction.response.send_message(embed=embed, content=message, ephemeral=True)

    # Play a song or add a song to queue already exists
    @app_commands.command(name="play", description="Play a song")
    @app_commands.guild_only()
    async def play(self, interaction: discord.Interaction, song: str):
        message = f"Playing: {song}"

        guild_id = interaction.guild_id
        songs = self.get_queue(guild_id)
        songs.append(song)
        await interaction.response.send_message(content=message)

    # Remove a song from the queue by index number
    @app_commands.command(name="remove", description="Remove song in queue")
    @app_commands.guild_only()
    async def remove(self, interaction: discord.Interaction, position: int):
        guild_id = interaction.guild_id
        songs = self.get_queue(guild_id)

        if not songs:
            message = "The queue is empty."
        elif position <= 0 or position > len(songs):
            message = f"No song in queue position: {position}"
        else:
            message = f"Removed: {songs.pop(position-1)}"

        await interaction.response.send_message(content=message)



async def setup(bot: commands.Bot):
    await bot.add_cog(Musician(bot))