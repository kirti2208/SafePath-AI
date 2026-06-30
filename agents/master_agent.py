import google.generativeai as genai

from backend.config import GEMINI_API_KEY

from agents.risk_agent import analyze_risk
from agents.safety_agent import get_safety_tips
from agents.weather_agent import get_weather
from agents.emergency_agent import emergency_help

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def ask_agent(message):

    risk = analyze_risk(message)

    weather = get_weather()

    tips = get_safety_tips(message)

    emergency = emergency_help()

    prompt = f"""
You are SafePath AI.

Create a professional Women's Safety Report.

User Message:
{message}

Risk Score:
{risk['score']}/100

Risk Level:
{risk['level']}

Reasons:
{risk['reasons']}

Weather:
{weather}

Safety Tips:
{tips}

Emergency Numbers:
{emergency}

Give the answer with headings, emojis and practical advice.
"""

    response = model.generate_content(prompt)

    return response.text