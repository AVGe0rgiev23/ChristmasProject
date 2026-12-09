"""Контролер за каталога с подаръци."""
from flask import Blueprint, render_template, request

from models import workshop

gifts_bp = Blueprint("gifts", __name__, url_prefix="/gifts")


@gifts_bp.route("/")
def list_gifts():
    category = request.args.get("category")
    sort_by = request.args.get("sort")
    return render_template("gifts/list.html",
                           gifts=workshop.filter_gifts(category, sort_by),
                           categories=list(workshop.gift_types()),
                           current_category=category,
                           current_sort=sort_by)
