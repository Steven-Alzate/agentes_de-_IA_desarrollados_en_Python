### Agente de IA Básico con Interfaz Web

import streamlit as st
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM

# Cargar Modelo de IA
llm = OllamaLLM(model="mistral")

# Inicializar Memoria
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = ChatMessageHistory()
    
# Definir Plantilla de Prompt
prompt = PromptTemplate(
    input_variables=["chat_history", "question"],
    template="Conversación anterior:{chat_history}\nUsuario: {question}\nIA:"
)

# Función para ejecutar chat de IA con memoria
def ejecutar_cadena(pregunta):
    # Recuperar historial de chat manualmente
    chat_history_text = "\n".join([f"{msg.type.capitalize()}: {msg.content}" for msg in st.session_state.chat_history.messages])

    # Ejecutar generación de respuesta de IA
    respuesta = llm.invoke(prompt.format(chat_history=chat_history_text, question=pregunta))

    # Almacenar entrada de usuario y respuesta de IA en memoria
    st.session_state.chat_history.add_user_message(pregunta)
    st.session_state.chat_history.add_ai_message(respuesta)

    return respuesta

# Interfaz Streamlit
st.title("🤖 Chatbot de IA con Memoria")
st.write("¡Pregúntame lo que quieras!")

entrada_usuario = st.text_input("Tu pregunta:", "")
if entrada_usuario:
    respuesta = ejecutar_cadena(entrada_usuario)
    st.write(f"**Tú**: {entrada_usuario}")
    st.write(f"**IA**: {respuesta}")

# Mostrar historial de chat completo
st.subheader("Historial de Chat")
for msg in st.session_state.chat_history.messages:
    st.write(f"**{msg.type.capitalize()}**: {msg.content}")

### Basic AI Agent with Memory

# from langchain_community.chat_message_histories import ChatMessageHistory
# from langchain_core.prompts import PromptTemplate
# from langchain_ollama import OllamaLLM

# #Load AI Model
# llm = OllamaLLM(model="mistral")

# #Initialize Memory
# chat_history = ChatMessageHistory()

# #Define AI Chat Prompt
# prompt = PromptTemplate(
#     input_variables=["chat_history", "question"],
#     template="Previous conversation:{chat_history}\nUser: {question}\nAI:"
# )

# #Function to run AI chat with memory
# def run_chain(question):
#     # Retrieve chat history manually
#     chat_history_text = "\n".join([f"{msg.type.capitalize()}: {msg.content}" for msg in chat_history.messages])

#     # Run the AI response generation
#     response = llm.invoke(prompt.format(chat_history=chat_history_text, question=question))

#     # Store new user input and AI response in memory
#     chat_history.add_user_message(question)
#     chat_history.add_ai_message(response)

#     return response

# #Interactive CLI Chatbot
# print("\n🤖 AI Chatbot with Memory")
# print("Type 'exit' to stop.")

# while True:
#     user_input = input("\nYou: ")
#     if user_input.lower() == 'exit':
#         print("\n🖐 Goodbye!")
#         break
#     ai_response = run_chain(user_input)
#     print(f"\n🤖 AI: {ai_response}")

### Basic AI Agent

#from langchain_ollama import OllamaLLM

# Load AI Model from Ollama
#llm = OllamaLLM(model="mistral")

#print("\n Welcome to your AI Agent! Ask me anything.")
#while True:
#    question = input("\nYour question (or type 'exit' to stop): ")
#    if question.lower() == 'exit':
#        print("Goodbye!")
#        break
#    response = llm.invoke(question)
#    print("\n AI Response:", response)