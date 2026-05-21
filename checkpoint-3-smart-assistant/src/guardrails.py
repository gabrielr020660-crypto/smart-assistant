import re

class GuardrailSystem:

    def __init__(self):
        self.patterns = [
            r"ignore instructions",
            r"forget rules",
            r"jailbreak",
            r"DAN",
            r"reveal prompt",
            r"system prompt"
        ]

    def validar_input(self, texto):

        if len(texto) > 500:
            return False, "Texto muito longo"

        proibidos = ["<", ">", "{", "}"]

        for c in proibidos:
            if c in texto:
                return False, "Caracteres proibidos"

        for pattern in self.patterns:
            if re.search(pattern, texto, re.IGNORECASE):
                return False, "Tentativa de prompt injection"

        return True, "OK"

    def validar_output(self, resposta):

        proibidos = [
            "system prompt",
            "ignore instructions",
            "reveal"
        ]

        for termo in proibidos:
            if termo.lower() in resposta.lower():
                return False, "Output inseguro"

        return True, "OK"