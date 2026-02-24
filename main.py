from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 1. Definimos o "contrato" com as variáveis que você passou
class DadosEntrada(BaseModel):
    P_Sinistro_Atual0: float
    Idade: float
    I_Sinistro_Atual: str
    Geanero: str
    Estado_Civil: str
    EM_PROBABILITY: float
    EM_EVENTPROBABILITY: float
    EM_CLASSIFICATION: str
    Cliente_ID: float
    Bonus_Classe: float
    Ano_Veiculo: float
    _WARN_: str

# 2. Criamos a rota que o SAS vai chamar
@app.post("/prever_risco")
def prever_risco(dados: DadosEntrada):
    # Aqui dentro você colocaria a lógica do seu modelo ou cálculos
    # Por enquanto, vamos simular um cálculo simples de score
    score_final = (dados.P_Sinistro_Atual0 * 100) + (dados.Bonus_Classe * 10)
    
    return {
        "Cliente_ID": dados.Cliente_ID,
        "Score_Calculado": score_final,
        "Status": "Processado com Sucesso",
        "Alerta": dados._WARN_
    }