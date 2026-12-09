"""Контролер за каталога с подаръци."""
from flask import Blueprint, flash, redirect, render_template, request, url_for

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


@gifts_bp.route("/new", methods=["GET", "POST"])
def new_gift():
    if request.method == "POST":
        try:
            gift = workshop.add_gift(request.form.get("type"),
                                     request.form.get("name"),
                                     request.form.get("price"),
                                     request.form)
            flash(f"Подаръкът „{gift.name}“ е добавен!", "success")
            return redirect(url_for("gifts.list_gifts"))
        except ValueError as error:          # грешката идва от модела
            flash(str(error), "error")
    return render_template("gifts/new.html",
                           gift_types=workshop.gift_types(),
                           values=request.form)
