# 🔐 Sistema de Login y Registro con Flask

Aplicación web desarrollada con Flask que implementa un sistema de autenticación de usuarios con registro, inicio de sesión y cierre de sesión.

El proyecto fue creado como práctica de backend y autenticación, siguiendo una estructura modular y escalable para futuros desarrollos.

---

## 🚀 Demo Online

👉 https://login-flask-v402.onrender.com/

### Usuario Demo

```bash
Email: demo@test.com
Password: 123456
```

📸 Capturas

## Login
![Login](/static/img/login1.png)

## Registro
![Registro](/static/img/registro.png)

✨ Características
Registro de usuarios
Inicio y cierre de sesión
Hashing seguro de contraseñas con Flask-Bcrypt
Validación de credenciales
Flash messages con Bootstrap
Templates reutilizables con Jinja2
Estructura modular con Flask
Interfaz responsive

🛠 Tecnologías utilizadas
Python
Flask
Flask-Login
Flask-Bcrypt
HTML5
CSS3
Bootstrap 5
Jinja2


📂 Estructura del proyecto
login-flask/
│
├── app/
│   ├── templates/
│   │   ├── base.html
│   │   ├── login.html
│   │   └── register.html
│   │
│   └── static/
│       └── style.css
│
├── requirements.txt
├── run.py
└── README.md


⚙️ Instalación local
1️⃣ Clonar repositorio
    git clone https://github.com/farofede01/login-flask.git
    cd login-flask
2️⃣ Crear entorno virtual
    python -m venv venv
3️⃣ Activar entorno virtual
    Windows
    venv\Scripts\activate
    Linux / Mac
    source venv/bin/activate
4️⃣ Instalar dependencias
    pip install -r requirements.txt
5️⃣ Ejecutar aplicación
    flask run


🧠 Aprendizajes

Durante este proyecto practiqué:

autenticación de usuarios
manejo de sesiones
hashing de contraseñas
estructura de aplicaciones Flask
uso de Bootstrap para UI
organización de templates

🛣 Roadmap
 Integrar base de datos SQLite/PostgreSQL
 Recuperación de contraseña
 Validaciones avanzadas
 Deploy en producción
 Mejoras visuales UI/UX

👨‍💻 Autor
Desarrollado por Federico Farola

GitHub: https://github.com/farofede01