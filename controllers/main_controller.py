"""Контролер за началната страница."""
from flask import Blueprint, render_template

from models import workshop

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    return render_template("index.html", days=workshop.days_to_christmas())


@main_bp.route("/report")
def report():
    return render_template("report.html", report=workshop.report())


@main_bp.route("/route")
def route():
    return render_template("route.html", stops=workshop.children_by_city())
