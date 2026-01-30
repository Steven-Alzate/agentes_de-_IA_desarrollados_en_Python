import requests
from bs4 import BeautifulSoup
import streamlit as st
import faiss
import numpy as np
from langchain_ollama import OllamaLLM
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import CharacterTextSplitter
from langchain_core.documents import Document

# Cargar Modelo de IA
llm = OllamaLLM(model="mistral")

# Cargar Embeddings de Hugging Face (Actualizado)
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Inicializar FAISS Vector Database
index = faiss.IndexFlatL2(384)
vector_store = {}

# Función para scrapear un sitio web
def scrape_website(url):
    try:
        st.write(f"Scrapeando sitio web: {url}")
        headers = {'User-Agent': 'Mozilla/5.0 '}
        response = requests.get(url, headers=headers)
        
        if response.status_code != 200:
            return f" Falló al obtener {url}"
            
        # Extraer contenido de texto
        soup = BeautifulSoup(response.text, 'html.parser')
        paragraphs = soup.find_all('p')
        text = " ".join([para.get_text() for para in paragraphs])
        
        return text[:5000]
    except Exception as e:
        return f" Error: {str(e)}"
    
    # Función para almacenar datos en FAISS
def store_in_faiss(text, url):
    global index, vector_store
    st.write("Almacenando datos en FAISS...")
    
    # Dividir texto en fragmentos
    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    texts = splitter.split_text(text)
    
    # Convertir texto en embeddings
    vectors = embeddings.embed_documents(texts)
    vectors = np.array(vectors, dtype=np.float32)
    
    # Almacenar en FAISS
    index.add(vectors)
    vector_store[len(vector_store)] = (url, texts)
    
    return "Datos almacenados exitosamente."

# Función para recuperar fragmentos relevantes y responder preguntas
def retrieve_and_answer(query):
    global index, vector_store
    
    # Convertir consulta en embedding
    query_vector = np.array(embeddings.embed_query(query), dtype=np.float32).reshape(1, -1)
    
    # Buscar en FAISS
    D, I = index.search(query_vector, k=2)
    
    context = ""
    for idx in I[0]:
        if idx in vector_store:
            context += " ".join(vector_store[idx][1]) + "\n\n"
    
    if not context:
        return "No se encontró información relevante."
    
    # Pedir a la IA que genere una respuesta
    return llm.invoke(f"Basado en el siguiente contexto, responde la pregunta:\n\nContexto: {context}")

# Interfaz Web de Streamlit
st.title("Scraper Web Potenciado por IA con Almacenamiento FAISS")
st.write("¡Ingresa una URL de sitio web a continuación y almacena su conocimiento para preguntas y respuestas basadas en IA!")

# Entrada de usuario para sitio web
url = st.text_input("Ingresa URL del Sitio Web:")
if url:
    content = scrape_website(url)
    
    if "Failed" in content or "Error" in content:
        st.write(content)
    else:
        store_message = store_in_faiss(content, url)
        st.write(store_message)
        
# Entrada de usuario para preguntas y respuestas
query = st.text_input("Haz una pregunta basada en el contenido almacenado:")
if query:
    answer = retrieve_and_answer(query)
    st.subheader("Respuesta de IA")
    st.write(answer)