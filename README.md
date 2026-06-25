# Detector de Pucios

MVP en Streamlit para detectar, clasificar y canonizar pucios desde cámara o imagen subida.

## Ejecutar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy en Streamlit Community Cloud

1. Sube estos archivos a un repositorio de GitHub.
2. Entra a Streamlit Community Cloud.
3. Crea una app nueva apuntando a `app.py`.
4. Asegúrate de incluir `requirements.txt`.

La cámara usa `st.camera_input`, por lo que el navegador pedirá permiso para acceder a la cámara.
