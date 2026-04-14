# 📺 Chile TV Live Dash
### Interfaz de Visualización Optimizada para TV Abierta

Este proyecto es un **Wrapper Minimalista** diseñado para consumir las señales en vivo de los principales canales de televisión abierta en Chile. Utiliza técnicas de **Web Scraping** para extraer enlaces actualizados desde directorios públicos, eliminando toda la publicidad visual invasiva y ofreciendo una experiencia de usuario limpia y moderna.

---

## 🚀 Características
* **Zero Ads:** Limpieza total de banners, pop-ups y distracciones del sitio fuente.
* **Scraping Dinámico:** Extracción automática de logos y URLs directamente de la fuente.
* **Modo Cine:** Interfaz oscura (Dark Mode) optimizada para visualización prolongada.
* **Buscador Integrado:** Filtrado rápido de canales en tiempo real.
* **Despliegue con un Clic:** Incluye un lanzador automatizado (`.bat`) que gestiona el entorno virtual.

---

## 🛠️ Stack Tecnológico
* **Lenguaje:** Python 3.10+
* **Frontend:** [Streamlit](https://streamlit.io/)
* **Scraping:** [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) & Requests
* **Entorno:** Virtualenv (Venv) para aislamiento de dependencias.

---

## 📂 Estructura del Proyecto
```text
tv_chile_app/
├── app.py              # Interfaz de usuario y lógica de Streamlit
├── scraper.py          # Script de extracción de datos (Web Scraping)
├── Iniciar_TV.bat      # Lanzador automatizado para Windows
└── env/                # Entorno virtual (generado localmente)
```

---

## 🔧 Instalación y Configuración

### 1. Clonar o descargar el proyecto
Asegúrate de tener todos los scripts en la misma carpeta.

### 2. Crear el Entorno Virtual (Venv)
Abre una terminal en la carpeta del proyecto y ejecuta:
```bash
python -m venv env
```

### 3. Instalar Dependencias
Activa el entorno e instala las librerías necesarias:
```bash
# En Windows:
env\Scripts\activate
pip install streamlit requests beautifulsoup4
```

---

## 🖥️ Uso
Para iniciar la aplicación, simplemente haz doble clic en el archivo:
👉 **`Iniciar_TV.bat`**

El script se encargará de:
1.  Activar el entorno virtual automáticamente.
2.  Verificar que las librerías estén instaladas.
3.  Lanzar el servidor local.
4.  Abrir tu navegador en `http://localhost:8501`.

---

## 📝 Notas de Desarrollo
* **Limpieza de Nombres:** El script incluye un mapeo (`name_fixer`) para normalizar los nombres de los canales extraídos de las rutas de las imágenes.
* **Caché:** Se implementó `st.cache_data` con un TTL de 1 hora para optimizar el rendimiento y no saturar el servidor de origen con peticiones innecesarias.

---

## ⚖️ Disclaimer
Este proyecto fue desarrollado con fines **educativos y de uso personal**. La aplicación no almacena ni retransmite contenido de video; actúa únicamente como un puente hacia las señales oficiales de libre acceso proporcionadas por los respectivos canales en sus sitios web.

---
**Desarrollado por Nicolás AndrésCL** 🇨🇱