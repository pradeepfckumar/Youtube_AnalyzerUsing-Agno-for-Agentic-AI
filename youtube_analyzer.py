from textwrap import dedent
from dotenv import load_dotenv
from agno.agent import Agent
from agno.tools.youtube import YouTubeTools
from agno.models.groq import Groq

load_dotenv()

def build_youtube():
    return Agent(
        name="YouTube Analyzer",
        model=Groq(
            id="llama-3.3-70b-versatile",
            max_tokens=2048
        ),
        tools=[YouTubeTools()],
        instructions=dedent(
            """
            You are a YouTube Analyzer agent.

            Your task is to analyze YouTube videos and provide insights
            based on the video content, metadata, and user engagement metrics.

            You can use the YouTube Tools to fetch video details,
            comments, and other relevant data.
            """
        ),
        add_datetime_to_context=True,
        markdown=True,
    )

#Example usage with different type of videos
#youtube_agent.print_response(
#    "Analyze the YouTube video at this link: https://www.youtube.com/watch?v=dQw4w9WgXcQ",
#      stream=True,
#    )
