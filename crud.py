from sqlalchemy.orm import Session
from models import Paciente, RetiradaMensal
from datetime import date


def criar_paciente(db: Session, nome: str, observacao: str = None):

    # cria o paciente
    paciente = Paciente(
        nome=nome,
        observacao=observacao
    )

    db.add(paciente)
    db.commit()
    db.refresh(paciente)

    hoje = date.today()

    # cria retiradas do mês atual até dezembro
    for mes in range(hoje.month, 13):

        retirada = RetiradaMensal(
            paciente_id=paciente.id,
            ano=hoje.year,
            mes=mes,
            data_prevista=None,
            data_retirada=None,
            ok=False
        )

        db.add(retirada)

    if hoje.year < 2027:
        for mes in range(1, 13):
            retirada = RetiradaMensal(
                paciente_id=paciente.id,
                ano=2027,
                mes=mes,
                data_prevista=None,
                data_retirada=None,
                ok=False
            )
            db.add(retirada)

    db.commit()

    return paciente

def listar_pacientes(db: Session):
    return db.query(Paciente).filter(Paciente.ativo == True).all()

def criar_retirada(db: Session, retirada: RetiradaMensal):
    db.add(retirada)
    db.commit()
    db.refresh(retirada)
    return retirada

def excluir_paciente(db, paciente_id: int):
    paciente = db.query(Paciente).filter(Paciente.id == paciente_id).first()

    if not paciente:
        return False

    db.query(RetiradaMensal).filter(
        RetiradaMensal.paciente_id == paciente_id
    ).delete()

    db.delete(paciente)
    db.commit()
    return True
