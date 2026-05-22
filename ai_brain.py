from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv('OPENAI_API_KEY')
)

def analyze_trend(keyword, trend_data, 
                  news_data, gap_score):
    
    trend_summary = "\n".join([
        f"- {country}: {score}/100 interest"
        for country, score in trend_data.items()
    ])
    
    news_summary = "\n".join([
        f"- {article['title']} ({article['source']})"
        for article in news_data[:5]
    ])
    
    prompt = f"""
    You are a world-class market trend analyst 
    with 20 years experience at McKinsey & Company.
    
    A user is searching for opportunities around:
    "{keyword}"
    
    TREND DATA (interest score 0-100 by country):
    {trend_summary}
    
    US Gap Score: {gap_score}/100
    (Higher = bigger opportunity in US market)
    
    LATEST INTERNATIONAL NEWS:
    {news_summary}
    
    Based on this data provide:
    
    1. IS THIS A REAL OPPORTUNITY?
       Yes or No and why in one sentence
    
    2. TIMING
       How many weeks before this peaks in US?
       
    3. WHAT TO DO
       Specific product or service to launch
       
    4. TARGET CUSTOMER
       Who exactly would buy this?
       
    5. BEST MARKETING CHANNEL
       Where to reach them?
       
    6. CONFIDENCE SCORE
       0-100% how confident are you?
    
    7. ONE LINE SUMMARY
       Explain this to a 10 year old
    
    Be specific, direct, and actionable.
    Sound like a smart advisor not a robot.
    Keep total response under 200 words.
    """
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=400
    )
    
    return response.choices[0].message.content