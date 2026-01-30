# AI Agents Project

Este proyecto contiene varios agentes de IA desarrollados en Python, organizados por días. Cada día representa un agente diferente con funcionalidades específicas.

## Requisitos Previos

Antes de ejecutar cualquiera de los archivos, asegúrate de tener instaladas las siguientes dependencias:

1. **Python 3.8 o superior**
2. **Ollama**: Instala Ollama desde [ollama.ai](https://ollama.ai) y descarga el modelo `mistral` ejecutando:
   ```
   ollama pull mistral
   ```
3. **Dependencias de Python**: Instala las librerías necesarias ejecutando:
   ```
   pip install streamlit langchain langchain-ollama langchain-community langchain-huggingface langchain-core requests beautifulsoup4 speechrecognition pyttsx3 faiss-cpu numpy PyPDF2
   ```

## Cómo Ejecutar los Archivos

### Día 1: Agente de IA Básico con Interfaz Web
- **Archivo**: `day1/basic_ai_agent.py`
- **Descripción**: Un chatbot básico con memoria usando LangChain y una interfaz web con Streamlit.
- **Ejecución**:
  ```
  cd day1
  streamlit run basic_ai_agent.py
  ```
- Abre tu navegador en la URL proporcionada por Streamlit (generalmente http://localhost:8501).

### Día 2: Asistente de Voz de IA
Hay dos versiones:
- **Archivo**: `day2/ai_voice_assistant.py`
- **Descripción**: Un asistente de voz que escucha comandos y responde usando IA.
- **Ejecución**:
  ```
  cd day2
  python ai_voice_assistant.py
  ```
  Nota: Requiere un micrófono para entrada de voz.

- **Archivo**: `day2/ai_voice_assistant_ui.py`
- **Descripción**: Versión con interfaz web de Streamlit para el asistente de voz.
- **Ejecución**:
  ```
  cd day2
  streamlit run ai_voice_assistant_ui.py
  ```
- Abre tu navegador en la URL proporcionada por Streamlit.

### Día 3: Scraper Web Potenciado por IA
Hay dos versiones:
- **Archivo**: `day3/ai_web_scraper.py`
- **Descripción**: Un scraper web que extrae contenido de una URL y lo resume usando IA.
- **Ejecución**:
  ```
  cd day3
  streamlit run ai_web_scraper.py
  ```
- Abre tu navegador en la URL proporcionada por Streamlit.

- **Archivo**: `day3/ai_web_scraper_faiss.py`
- **Descripción**: Versión avanzada que incluye FAISS para búsqueda vectorial en el contenido scrapeado.
- **Ejecución**:
  ```
  cd day3
  streamlit run ai_web_scraper_faiss.py
  ```
- Abre tu navegador en la URL proporcionada por Streamlit.

### Día 4: Lector de Documentos con IA
- **Archivo**: `day4/ai_document_reader.py`
- **Descripción**: Un lector de documentos PDF que usa IA y FAISS para responder preguntas sobre el contenido.
- **Ejecución**:
  ```
  cd day4
  streamlit run ai_document_reader.py
  ```
- Abre tu navegador en la URL proporcionada por Streamlit. Sube un archivo PDF para analizarlo.

## Notas Adicionales
- Asegúrate de que Ollama esté ejecutándose en segundo plano antes de ejecutar los scripts.
- Para los asistentes de voz, verifica que tu micrófono esté configurado correctamente.
- Si encuentras errores de dependencias, instala las librerías faltantes con `pip install <libreria>`.

¡Disfruta explorando los agentes de IA!</content>
<parameter name="filePath">d:\Desktop\AIagents\README.md