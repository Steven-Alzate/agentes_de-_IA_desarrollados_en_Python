import streamlit as st
import speech_recognition as sr
import pyttsx3
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM

# Load AI Model
llm = OllamaLLM(model="mistral")

# Initialize Memory (LangChain v1.0+)
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = ChatMessageHistory()
    
# Initialize Text-to-Speech Engine
engine = pyttsx3.init()
engine.setProperty('rate', 160)
# Seleccionar una voz en español si está disponible
for v in engine.getProperty('voices'):
    name = getattr(v, "name", "").lower()
    langs = []
    if hasattr(v, "languages"):
        langs = [l.decode('utf-8').lower() if isinstance(l, bytes) else str(l).lower() for l in v.languages]
    if any('es' in l for l in langs) or 'spanish' in name or 'español' in name:
        engine.setProperty('voice', v.id)
        break

# Speech Recognition
recognizer = sr.Recognizer()

# Function to Speak
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to Listen
def listen():
    with sr.Microphone() as source:
        st.write("Escuchando...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        # Usar reconocimiento en español (es-ES). Cambiar a 'es-419' si prefieres latam.
        query = recognizer.recognize_google(audio, language="es-ES")
        st.write(f"Dijiste: {query}")
        return query.lower()
    except sr.UnknownValueError:
        st.write("Lo siento, no pude entenderte. Intenta de nuevo.")
        return ""
    except sr.RequestError:
        st.write("Servicio de reconocimiento de voz no disponible.")
        return ""

# Define AI Chat Prompt (en español)
prompt = PromptTemplate(
    input_variables=["chat_history", "question"],
    template="Conversación previa: {chat_history}\nUsuario: {question}\nAsistente:"
)

# Function to Process AI Responses
def run_chain(question):
    # Retrieve past chat history
    chat_history = st.session_state.chat_history
    
    # Convert chat history to text format
    chat_history_text = "\n".join([f"{msg.type.capitalize()}: {msg.content}" for msg in chat_history.messages])
    
    # Run AI response generation
    response = llm.invoke(prompt.format(chat_history=chat_history_text, question=question))
    
    # Store new user input and AI response in memory
    st.session_state.chat_history.add_user_message(question)
    st.session_state.chat_history.add_ai_message(response)
    
    return response

# Streamlit Web UI (texto en español)
st.title("🤖 Asistente de Voz AI (Interfaz Web)")
st.write("Haz clic en el botón y habla con el asistente AI.")

# Button to Record Voice Input
if st.button("🎤 Iniciar escucha"):
    user_query = listen()
    if user_query:
        ai_response = run_chain(user_query)
        st.write(f"**Tú:** {user_query}")
        st.write(f"**Asistente:** {ai_response}")
        speak(ai_response)
        
# Display Full Chat History (etiquetas en español)
st.subheader("Historial de conversación")
for msg in st.session_state.chat_history.messages:
    t = msg.type.lower()
    label = "Usuario" if t == "user" else ("Asistente" if t in ("ai", "assistant") else msg.type.capitalize())
    st.write(f"**{label}:** {msg.content}")