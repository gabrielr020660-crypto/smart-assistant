from src.schemas import (
    ClassificacaoSchema,
    ProcessamentoSchema,
    RespostaSchema
)

class AssistantChain:

    def etapa1_classificar(self, texto):

        texto_lower = texto.lower()

        if "erro" in texto_lower or "problema" in texto_lower:
            tipo = "reclamacao"
        elif "parabéns" in texto_lower:
            tipo = "elogio"
        elif "sugestão" in texto_lower:
            tipo = "sugestao"
        else:
            tipo = "duvida"

        resultado = {
            "tipo": tipo,
            "urgencia": "media",
            "tema": "educacao"
        }

        return ClassificacaoSchema(**resultado)

    def etapa2_processar(self, classificacao, texto):

        if classificacao.tipo == "reclamacao":

            dados = {
                "dados_extraidos": {
                    "problema": texto
                },
                "analise": "Aluno relatou problema",
                "sentimento": "negativo"
            }

        elif classificacao.tipo == "duvida":

            dados = {
                "dados_extraidos": {
                    "duvida": texto
                },
                "analise": "Pergunta educacional",
                "sentimento": "neutro"
            }

        elif classificacao.tipo == "elogio":

            dados = {
                "dados_extraidos": {
                    "elogio": texto
                },
                "analise": "Feedback positivo",
                "sentimento": "positivo"
            }

        else:

            dados = {
                "dados_extraidos": {
                    "sugestao": texto
                },
                "analise": "Sugestão recebida",
                "sentimento": "neutro"
            }

        return ProcessamentoSchema(**dados)

    def etapa3_responder(self, processamento):

        resposta = {
            "resposta": "Sua solicitação foi processada com sucesso.",
            "confianca": "alta",
            "acao_sugerida": "Continuar estudos"
        }

        return RespostaSchema(**resposta)

    def executar(self, texto):

        etapa1 = self.etapa1_classificar(texto)
        etapa2 = self.etapa2_processar(etapa1, texto)
        etapa3 = self.etapa3_responder(etapa2)

        return etapa3.model_dump()