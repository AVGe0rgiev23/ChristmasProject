"""Контролер за началната страница."""
from flask import Blueprint, render_template

from models import workshop

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    return render_template("index.html", days=workshop.days_to_christmas())
