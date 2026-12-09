"""Контролер за децата: списък, детайли, ново дете, дела и писмо."""
from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models import workshop

children_bp = Blueprint("children", __name__, url_prefix="/children")


@children_bp.route("/")
def list_children():
    return render_template("children/list.html", children=workshop.children)


@children_bp.route("/new", methods=["GET", "POST"])
def new_child():
    if request.method == "POST":
        try:
            child = workshop.add_child(request.form.get("name"),
                                       request.form.get("age"),
                                       request.form.get("city"))
            flash(f"{child.name} е добавено в списъка!", "success")
            return redirect(url_for("children.list_children"))
        except ValueError as error:          # възрастта и името се проверяват в модела
            flash(str(error), "error")
    return render_template("children/new.html", values=request.form)


@children_bp.route("/<int:child_id>")
def detail(child_id):
    child = workshop.find_child(child_id)
    if child is None:
        abort(404)
    return render_template("children/detail.html", child=child)


@children_bp.route("/<int:child_id>/deed", methods=["POST"])
def deed(child_id):
    if workshop.find_child(child_id) is None:
        abort(404)
    try:
        child = workshop.record_deed(child_id, request.form.get("type"))
        flash(f"Записано! {child.name} има {child.behavior} точки.", "success")
    except ValueError as error:
        flash(str(error), "error")
    return redirect(url_for("children.detail", child_id=child_id))


@children_bp.route("/<int:child_id>/letter", methods=["GET", "POST"])
def letter(child_id):
    child = workshop.find_child(child_id)
    if child is None:
        abort(404)
    if request.method == "POST":
        try:
            workshop.write_letter(child_id, request.form.getlist("gifts"))
            flash("Писмото е изпратено до Дядо Коледа! 🎅", "success")
            return redirect(url_for("children.detail", child_id=child_id))
        except ValueError as error:
            flash(str(error), "error")       # старите желания остават непроменени
            return redirect(url_for("children.letter", child_id=child_id))
    return render_template("children/letter.html", child=child, gifts=workshop.gifts)
