import streamlit as st
import faiss
import numpy as np
import PyPDF2
from langchain_ollama import OllamaLLM
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import CharacterTextSplitter
from langchain_core.documents import Document

# Cargar Modelo de IA
llm = OllamaLLM(model="mistral")

# Cargar Embeddings de Hugging Face (Actualizado)
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Inicializar Base de Datos Vectorial FAISS
index = faiss.IndexFlatL2(384)
vector_store = {}
summary_text = ""

# Función para leer y extraer texto de un documento PDF
def extract_text_from_pdf(uploaded_file):
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text

# Función para almacenar datos en FAISS
def store_in_faiss(text, filename):
    global index, vector_store
    st.write("Almacenando datos en FAISS...")
    
    # Dividir texto en fragmentos
    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    texts = splitter.split_text(text)
    texts = [t for t in texts if t.strip()]  # Filtrar textos vacíos
    
    if not texts:
        return "No se pudo extraer texto válido del documento."
    
    # Convertir texto en embeddings
    vectors = embeddings.embed_documents(texts)
    vectors = np.array(vectors, dtype=np.float32)
    
    # Almacenar en FAISS
    index.add(vectors)
    vector_store[len(vector_store)] = (filename, texts)
    
    return "Datos almacenados exitosamente."

# Funcion para generar resumen del documento
def generate_summary(text):
    st.write("Generando resumen del documento...")
    summary = llm.invoke(f"Resume el siguiente contenido en español:\n\n{text[:3000]}")
    return summary_text

# Función para responder y recuperar preguntas
def retrieve_and_answer(query):
    global index, vector_store
    
    if index.ntotal == 0:
        return "No hay documentos almacenados aún. Sube un PDF primero."
    
    # Convertir la consulta en embedding
    query_vector = np.array(embeddings.embed_query(query), dtype=np.float32).reshape(1, -1)
    
    # Buscar en FAISS
    D, I = index.search(query_vector, k=2)
    
    context =""
    for idx in I[0]:
        if idx >= 0:
            context += " ".join(vector_store[idx][1]) + "\n\n"
        
    if not context:
        return "Lo siento, no pude encontrar información relevante."
    
    # Generar respuesta usando el modelo de IA
    return llm.invoke(f"Usando el siguiente contexto, responde la pregunta en español:\n\nContexto:\n{context}\n\nPregunta: {query}")

# Funcion para extraer resumen del documento
def download_summary():
    if summary_text:
        st.download_button(
            label="Descargar Resumen",
            data=summary_text,
            file_name="AI_Summary.txt",
            mime="text/plain"
        )

# Interfaz Web de Streamlit
st.title("Lector de Documentos Potenciado por IA")
#st.write("Sube un documento PDF y haz preguntas sobre su contenido!")
st.write("¡Sube un documento PDF a continuación y obtén resúmenes y respuestas basadas en IA!")

# Carga de archivo PDF
uploaded_file = st.file_uploader("Sube un archivo PDF", type=["pdf"])
if uploaded_file:
    text = extract_text_from_pdf(uploaded_file)
    store_message = store_in_faiss(text, uploaded_file.name)
    st.write(store_message)
    
    # Generar y mostrar resumen
    summary = generate_summary(text)
    st.subheader("Resumen del Documento")
    st.write(summary)
    
    # Opción para descargar resumen
    download_summary()

# Entrada de usuario para preguntas y respuestas
query = st.text_input("Haz una pregunta basada en el contenido del documento:")
if query:
    answer = retrieve_and_answer(query)
    st.subheader("Respuesta:")
    st.write(answer)