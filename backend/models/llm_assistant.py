import os, openai
from dotenv import load_dotenv
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_summary_for_candidate(resume_text, jd_text, score):
    if not openai.api_key:
        return f"Summary unavailable (no OpenAI key). Score: {score:.2f}"
    prompt = f"""You are a recruitment assistant. JD: {jd_text}\nResume: {resume_text}\nScore: {score:.2f}\nProvide a short JSON with keys: summary, top_skills, interview_questions."""
    try:
        resp = openai.ChatCompletion.create(
            model="gpt-4o-mini" if "gpt-4o-mini" in openai.Model.list()['data'] else "gpt-4o",
            messages=[{"role":"user","content":prompt}],
            temperature=0.2,
            max_tokens=400
        )
        return resp['choices'][0]['message']['content']
    except Exception as e:
        return f"Error calling OpenAI: {e}"

def chat_assistant(conversation, context):
    if not openai.api_key:
        return "Chat assistant disabled (no OpenAI key)."
    messages = [{"role":"system","content":"You are a helpful recruitment assistant."},
                {"role":"user","content":conversation}]
    if context:
        messages.insert(1, {"role":"system","content":f"Context: {context}"})
    resp = openai.ChatCompletion.create(
        model="gpt-4o-mini" if "gpt-4o-mini" in openai.Model.list()['data'] else "gpt-4o",
        messages=messages,
        temperature=0.3,
        max_tokens=500
    )
    return resp['choices'][0]['message']['content']
