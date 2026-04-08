# Sistema de Login y Registro con Flask

Este proyecto implementa un sistema básico de autenticación de usuarios utilizando **Flask**, con soporte para registro, inicio de sesión y cierre de sesión. Incluye plantillas en español y está pensado como base para proyectos más grandes.

---

## 🚀 Características
- Registro de nuevos usuarios con validación.
- Inicio de sesión con verificación de credenciales.
- Hashing de contraseñas para mayor seguridad.
- Flash messages con Bootstrap para retroalimentación visual.
- Plantillas en español (`login.html`, `register.html`, `base.html`).
- Estructura modular y fácil de extender.

---

## 📂 Estructura del proyecto

project/ │── app.py │── requirements.txt │── templates/ │   ├── base.html │   ├── login.html │   └── register.html │── static/ │   └── style.css



## ⚙️ Instalación
1. **Clonar el repositorio**:
   ```bash
   git clone https://github.com/farofede01/login-flask.git
   cd login-flask

2. **Crear entorno virtual e instalar dependencias**:
    python -m venv venv
    source venv/bin/activate   # Linux/Mac
    venv\Scripts\activate      # Windows
    pip install -r requirements.txt

3. **Ejecutar la aplicacion**:
    Flask run

🛠 **Roadmap-** 
- [ ] Integrar base de datos SQLite/PostgreSQL.
- [ ] Añadir recuperación de contraseña.
- [ ] Mejorar la interfaz con Bootstrap Icons.
- [ ] Implementar validaciones más robustas.
- [ ] Desplegar en un servicio como Render/Heroku.

📌 Estado: Este proyecto está en desarrollo. Se irá mejorando de manera incremental para mostrar evolución y buenas prácticas en Flask.


