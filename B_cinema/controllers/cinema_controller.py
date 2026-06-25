from flask import Blueprint, render_template
from models import Sessao

cinema_bp = Blueprint("cinema", __name__)

@cinema_bp.route("/cinema")
def listar_sessoes():
    sessoes = Sessao.listar()
    return render_template(
        "cinema/lista.html",
        sessoes=sessoes
    )