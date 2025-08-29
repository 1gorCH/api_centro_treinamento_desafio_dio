from typing import Annotated, Optional
from pydantic import BaseModel, Field, PositiveFloat

from workout_api.categorias.schemas import CategoriaIn
from workout_api.centro_treinamento.schemas import CentroTreinamentoAtleta
from workout_api.contrib.schemas import BaseSchema, OutMixin

class Atleta(BaseSchema):
    nome: Annotated[str, Field(description='Nome do atleta', exemple='Joao', max_length=100)]
    cpf: Annotated[str, Field(description='CPF do atleta', exemple='78955706535', max_length=11)]
    idade: Annotated[int, Field(description='Idade do atleta', exemple=20)]
    peso: Annotated[PositiveFloat, Field(description='Peso do atleta', exemple=75.5)]
    altura: Annotated[PositiveFloat, Field(description='Altura do atleta', exemple=1.80)]
    sexo: Annotated[str, Field(description='Sexo do atleta', exemple='M', max_length=1)]
    categoria: Annotated[CategoriaIn, Field(description='Categoria do atleta')]
    centro_treinamento : Annotated[CentroTreinamentoAtleta, Field(description='Centro de treinamento do atleta')]

class AtletaIn(Atleta):
    pass

class AtletaOut(Atleta, OutMixin):
    pass

class AtletaUpdate(BaseSchema):
    nome: Annotated[Optional[str], Field(None, description='Nome do atleta', exemple='Joao', max_length=100)]
    idade: Annotated[Optional[int], Field(None, description='Idade do atleta', exemple=20)]
    peso: Annotated[PositiveFloat, Field(None, description='Peso do atleta', exemple=75.5)]