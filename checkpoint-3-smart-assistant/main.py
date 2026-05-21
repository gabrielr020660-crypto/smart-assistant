from src.chain import AssistantChain
from src.guardrails import GuardrailSystem

guard = GuardrailSystem()
chain = AssistantChain()

print("=== StudyMate AI ===")

while True:
    texto = input("\nVocê: ")

    if texto.lower() == "sair":
        break

    safe, motivo = guard.validar_input(texto)

    if not safe:
        print(f"\n[BLOCKED] {motivo}")
        continue

    resposta = chain.executar(texto)

    safe_out, motivo_out = guard.validar_output(str(resposta))

    if not safe_out:
        print(f"\n[OUTPUT BLOCKED] {motivo_out}")
        continue

    print("\nAssistente:")
    print(resposta)