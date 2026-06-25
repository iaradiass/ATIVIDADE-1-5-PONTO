from . import db
from .base import ModeloBase

class Sessao(ModeloBase):
    __tablename__ = "sessoes"

    filme_id = db.Column(
        db.Integer,
        db.ForeignKey("filmes.id"),
        nullable=False
    )

    sala_id = db.Column(
        db.Integer,
        db.ForeignKey("salas.id"),
        nullable=False
    )

    horario = db.Column(db.String(30), nullable=False)

    filme = db.relationship("Filme", back_populates="sessoes")
    sala = db.relationship("Sala", back_populates="sessoes")

    @classmethod
    def listar(cls):
        return cls.query.all()
