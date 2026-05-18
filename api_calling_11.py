import os
import streamlit as st
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = st.secrets.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")

if not api_key:
    st.error("GEMINI_API_KEY is missing. Add it in Streamlit Cloud Secrets.")
    st.stop()

client = genai.Client(api_key=api_key)

def intro_generator(topic):
    prompt = f""" as a beginner teach me about: {topic}
                    for beginner introduction about topic, example, how it works, and other necessary info that a student
                    should know for the topic.
                    - if it is relevent with the topic give beginner friendly easy algorithm
                    - if it is relevent with the topic teach me time and sapce complexity.
                """
    response = client.models.generate_content (
        model = "gemini-2.5-flash",
        contents = [topic, prompt]
    )
    return response.text

def quiz_generator(topic):
    prompt = f""" Create 20 exam preperation quiz questions about: {topic}
                that i learned the topic properly and in deepth.
                also generate quiz that will help for my exam preperation. Also please ignore my spelling mistake. Correct it by yourself.
                - must follow this rule:
                    each question sholud have 4 option.
                - after question give solution with short explanation."""
    response = client.models.generate_content (
        model = "gemini-2.5-flash",
        contents = [topic, prompt]
    )
    return response.text
    

def question_generator(topic):
    prompt = """About this topic create short question for my exam preparation. Use most common and in depth quesion for my preparation.
                Also provide mini code (for logic practice) question. Also please ignore my spelling mistake. Correct it by yourself.
                after question give solution with explanation with easy."""
    response = client.models.generate_content (
        model = "gemini-2.5-flash",
        contents = [topic, prompt]
    )
    return response.text

def exam_style_Q_generator(topic):
    prompt = f"""About this topic create exam style for my exam preparation. Use most common and in depth quesion for my preparation.
                Also provide mini code (for logic practice) question. Give me critical thinking type question.
                Give question that is in used in famous books.
                Also give question that is most come to university question.
                Also please ignore my spelling mistake. Correct it by yourself.
                after question give solution with explanation with easy."""
    response = client.models.generate_content (
        model = "gemini-2.5-flash",
        contents = [topic, prompt]
    )
    return response.text

def interview_style_Q_generator(topic):
    prompt = f"""About this topic create interview exam style for my exam preparation. Use most common and in depth quesion for my preparation.
                Also provide mini code (for logic practice) question. Give me critical thinking type question.
                Give question that is in used in famous books.
                Also give question that is most come to university question as faculty recruitment.
                Also please ignore my spelling mistake. Correct it by yourself.
                after question give solution with explanation with easy."""
    response = client.models.generate_content (
        model = "gemini-2.5-flash",
        contents = [topic, prompt]
    )
    return response.text