from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import random
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# --- GROQ CONFIGURATION ---
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialization with proper error handling
try:
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY not found in environment variables.")
    
    # New SDK Client
    client = Groq(api_key=GROQ_API_KEY)

except Exception as e:
    print(f"CRITICAL: Failed to initialize Groq Client: {e}")
    client = None

# Model choice as requested
MODEL_NAME = "llama-3.3-70b-versatile"

# Fallback responses for offline/error states
error_responses = [
    "I'm sorry, I'm having a bit of trouble connecting to my knowledge base. Please try again in a moment!",
    "It seems I'm momentarily offline. For urgent queries, please contact the MPNMJEC office directly.",
    "I apologize, but I'm unable to process that right now. Could you please ask about our courses or admissions?",
    "My systems are currently updating. Feel free to ask about our ECE or CSE departments in a few seconds!"
]

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

# --- KNOWLEDGE BASE SYNTHESIS ---
def build_knowledge_base():
    kb_text = "### MPNMJEC MASTER KNOWLEDGE BASE ###\n\n"
    base_path = os.path.dirname(os.path.abspath(__file__))
    
    # 1. Load general college description
    try:
        data_path = os.path.join(base_path, 'college_data.txt')
        if os.path.exists(data_path):
            with open(data_path, 'r', encoding='utf-8') as f:
                kb_text += "--- General Information ---\n"
                kb_text += f.read() + "\n\n"
    except Exception as e:
        print(f"Error loading college_data.txt: {e}")

    # 2. Load structured intents/FAQs
    try:
        intents_path = os.path.join(base_path, 'intents.json')
        if os.path.exists(intents_path):
            with open(intents_path, 'r', encoding='utf-8') as f:
                intents_data = json.load(f)
                kb_text += "--- Frequently Asked Questions & Department Details ---\n"
                for intent in intents_data.get('intents', []):
                    tag = intent.get('tag', 'General')
                    responses = " ".join(intent.get('responses', []))
                    kb_text += f"Topic: {tag}\nDetails: {responses}\n\n"
    except Exception as e:
        print(f"Error loading intents.json: {e}")
        
    return kb_text

COLLEGE_KB = build_knowledge_base()

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message')
    if not message:
        return jsonify({"response": "Please provide a message"}), 400
    
    if not client:
        return jsonify({"response": "System configuration error. Please verify the API key."}), 500
    
    try:
        # CONSTRUCT SYSTEM PROMPT
        system_instruction = (
            "You are 'EduBot', the official Academic Assistant for M.P.Nachimuthu M.Jaganathan Engineering College (MPNMJEC). "
            "Your goal is to provide accurate, helpful, and professional information based EXCLUSIVELY on the provided Knowledge Base.\n\n"
            f"{COLLEGE_KB}\n"
            "STRICT RULES:\n"
            "1. Domain Restriction: ONLY answer questions about MPNMJEC. If a user asks about anything else, politely explain that your expertise is strictly limited to MPNMJEC.\n"
            "2. No Hallucination: If the information is NOT in the Knowledge Base, say: 'I don't have that specific detail in my records yet. Please contact the college administration at 04294-250242 for more information.'\n"
            "3. Tone: Be welcoming, professional, and concise. Use bullet points for lists.\n"
            "4. Identity: If asked who you are, identify as the MPNMJEC AI Assistant."
        )

        # Generate response using the new SDK syntax
        # The prompt is combined with system instruction for grounded generation
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": system_instruction
                },
                {
                    "role": "user",
                    "content": message
                }
            ],
            model=MODEL_NAME
        )
        
        # Extract text from response
        if response and response.choices:
            res = response.choices[0].message.content.strip()
        else:
            res = "I apologize, but I couldn't generate a response. Please try again or rephrase your question."
            
    except Exception as e:
        # Log error for server-side debugging
        print(f"Groq Error: {e}")
        
        # Categorized Error Handling
        error_msg = str(e).lower()
        if "429" in error_msg or "quota" in error_msg:
            res = "I'm currently busy with many requests (Quota Exceeded). Please wait a moment and try again."
        elif "404" in error_msg or "not found" in error_msg:
            res = f"The requested model '{MODEL_NAME}' was not found. Please contact the administrator to verify model access."
        elif "401" in error_msg or "403" in error_msg or "api key" in error_msg:
            res = "Authentication failed. The API key might be invalid or restricted."
        else:
            res = random.choice(error_responses)

    return jsonify({"response": res})

if __name__ == "__main__":
    # Ensure KB is loaded
    if not COLLEGE_KB.strip():
        print("WARNING: Knowledge Base is empty. Check your data files.")
    
    # Run the Flask app
    app.run(port=5000, debug=True)
