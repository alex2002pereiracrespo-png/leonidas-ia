import streamlit as st
import os
import requests

# Configuración de la página web (se adapta a móviles automáticamente)
st.set_page_config(page_title="Detector AI - Detector de Phishing", page_icon="⚔️", layout="centered")

st.title("⚔️ Leonidas AI: Detector de Phishing")
st.write("Copia y pega cualquier mensaje, correo o SMS sospechoso para analizarlo con Inteligencia Artificial.")

# Campo de texto para el usuario
mensaje_usuario = st.text_area("Introduce el texto sospechoso aquí:", height=150, placeholder="Ej: URGENTE: Su cuenta ha sido bloqueada...")

if st.button("Analizar Mensaje 🔍", type="primary"):
    if not mensaje_usuario.strip():
        st.warning("⚠️ Por favor, introduce algún texto para analizar.")
    else:
        with st.spinner("Analizando con IA espartana..."):
            
            # Conexión con la API gratuita de Groq (Llama 3)
            # (Guardaremos la API KEY de forma segura en la plataforma en la nube)
            api_key = os.environ.get("GROQ_API_KEY","")
            
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            
            prompt_sistema = (
                "Eres un experto en ciberseguridad especializado en análisis de Phishing e Ingeniería Social. "
                "Tu tarea es analizar el mensaje que te proporcionará el usuario. "
                "Debes responder en ESPAÑOL y estructurar tu respuesta exactamente con estos tres puntos:\n"
                "1. VEREDICTO: (Seguro / Sospechoso / Phishing Seguro) y calcula un porcentaje de riesgo de fraude del 0% al 100%.\n"
                "2. SEÑALES DE ALERTA: (Puntos clave detectados).\n"
                "3. RECOMENDACIÓN: (Qué debe hacer el usuario)."
            )
            
            data = {
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "system", "content": prompt_sistema},
                    {"role": "user", "content": mensaje_usuario}
                ]
            }
            
            try:
                response = requests.post("https://api.groq.com/openai/v1/chat/completions", json=data, headers=headers)
                resultado = response.json()['choices'][0]['message']['content']
                
                # Mostrar el resultado de forma bonita en la web
                st.success("✅ ¡Análisis Completado!")
                st.markdown("### 📊 Reporte de Seguridad")
                st.info(resultado)
                
            except Exception as e:
                st.error(f"Hubo un error al procesar el análisis. Verifica la configuración de la API.")
