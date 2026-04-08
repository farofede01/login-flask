# app/routes.py
from datetime import datetime
from urllib.parse import urlparse, urljoin

from flask import Blueprint, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required, current_user

from app import db, login_manager
from app.models import User

bp = Blueprint("main", __name__)

# Flask-Login user loader
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def is_safe_url(target):
    """Evita redirecciones abiertas validando el host del next."""
    host_url = urlparse(request.host_url)
    redirect_url = urlparse(urljoin(request.host_url, target))
    return redirect_url.scheme in ("http", "https") and host_url.netloc == redirect_url.netloc


@bp.route("/")
@bp.route("/home")
def home():
    return render_template("home.html")


@bp.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm", "")

        if not username or not password or not confirm:
            flash("Completar todos los campos", "danger")
            return render_template("registro.html")

        if len(username) < 3:
            flash("El usuario debe tener al menos 3 caracteres", "danger")
            return render_template("registro.html")

        if len(password) < 6:
            flash("La contraseña debe tener al menos 6 caracteres", "danger")
            return render_template("registro.html")

        if password != confirm:
            flash("Las contraseñas no coinciden", "danger")
            return render_template("registro.html")

        existing = User.query.filter_by(username=username).first()
        if existing:
            flash("El nombre de usuario ya está en uso", "warning")
            return render_template("registro.html")

        user = User(
            username=username,
            password_hash=generate_password_hash(password),
            created_at=datetime.utcnow()
        )
        db.session.add(user)
        db.session.commit()

        flash("Registro exitoso. Podés iniciar sesión.", "success")
        return redirect(url_for("main.login"))

    return render_template("registro.html")


@bp.route("/login", methods=["GET", "POST"])
def login():
    # next puede venir por POST (campo oculto) o por query string
    next_page = request.form.get("next") or request.args.get("next") or ""

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            flash("Completar todos los campos", "danger")
            return render_template("login.html", next=next_page)

        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user, remember=("remember" in request.form))
            flash(f"Bienvenido {user.username}", "success")

            # Validar next para evitar open redirects
            if next_page and is_safe_url(next_page):
                return redirect(next_page)
            return redirect(url_for("main.home"))

        flash("Usuario o contraseña incorrectos", "danger")
        return render_template("login.html", next=next_page)

    # GET
    return render_template("login.html", next=next_page)


@bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada", "info")
    return redirect(url_for("main.home"))


@bp.route("/perfil")
@login_required
def perfil():
    return render_template("perfil.html", user=current_user)