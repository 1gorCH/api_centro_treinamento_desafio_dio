from typing import Annotated

from pydantic import UUID4, Field
from workout_api.contrib.schemas import BaseSchema


class CentroTreinamentoIn(BaseSchema):
    nome: Annotated[str, Field(description='Nome do Centro de Treinamento', exemple='Corpo e Saúde', max_length=20)]
    endereco: Annotated[str, Field(description='Endereco do Centro de Treinaento', exemple='Rua X, QNN36', max_length=60)]
    proprietario: Annotated[str, Field(description='Proprietário do Centro de Treinamento', exemple='Marcos', max_length=30)]

class CentroTreinamentoAtleta(BaseSchema):
    nome: Annotated[str, Field(description='Nome do Centro de Treinamento', exemple='Corpo e Saúde', max_length=20)]

class CentroTreinamentoOut(CentroTreinamentoIn):
    id: Annotated[UUID4, Field(description='Identificador do Centro de Treinamento')]