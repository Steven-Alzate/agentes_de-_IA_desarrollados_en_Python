import requests
from bs4 import BeautifulSoup
import streamlit as st
from langchain_ollama import OllamaLLM

# Cargar Modelo de IA
llm = OllamaLLM(model="mistral")

# Función para Raspar Sitio Web
def scrape_website(url):
    try:
        st.write(f"Raspando sitio web: {url}")
        headers = {'User-Agent': 'Mozilla/5.0 '}
        response = requests.get(url, headers=headers)
        
        if response.status_code != 200:
            return f" Falló al obtener {url}"
            
        # Extraer contenido de texto
        soup = BeautifulSoup(response.text, 'html.parser')
        paragraphs = soup.find_all('p')
        text = " ".join([para.get_text() for para in paragraphs])
        
        return text[:2000]
    except Exception as e:
        return f" Error: {str(e)}"
    
    # Función para resumir contenido usando IA
def summarize_content(content):
        st.write("resumiendo contenido...")
        return llm.invoke(f"Resume el siguiente contenido en español:\n\n{content[:1000]}")
    
# Interfaz Web de Streamlit
st.title("Scraper Web Potenciado por IA")
st.write("Ingresa una URL de sitio web a continuación y obtén una versión resumida!")

#Entrada del Usuario
url = st.text_input("Ingresa URL del Sitio Web:")
if url:
    content = scrape_website(url)
    
    if "Falló" in content or "Error" in content:
        st.write(content)
    else:
        summary = summarize_content(content)
        st.subheader("Resumen del Sitio Web")
        st.write(summary)