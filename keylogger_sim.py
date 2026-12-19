"""
keylogger_sim.py
=================

PROJETO EDUCACIONAL — SIMULAÇÃO CONCEITUAL DE KEYLOGGER

O que este script FAZ:
    - Lê um "input de teste" que VOCÊ escreve numa variável Python (abaixo),
      simulando o que seria uma sequência de teclas digitadas.
    - Formata essa string como um log, com timestamp, no mesmo formato que
      um keylogger real usaria.
    - Grava esse log num arquivo .txt local, para fins de estudo.

O que este script NÃO FAZ (de propósito, por segurança):
    - NÃO instala nenhum hook de teclado no sistema operacional.
    - NÃO usa bibliotecas de captura real (pynput, keyboard, SetWindowsHookEx,
      /dev/input, etc.).
    - NÃO roda em background, não se esconde, não persiste entre reinicializações.
    - NÃO envia nada por e-mail ou rede.

Ou seja: isso NÃO é um keylogger funcional. É uma demonstração da etapa
"capturar -> formatar -> gravar" usando dados que você mesmo fornece,
para você entender a MECÂNICA sem produzir uma ferramenta capaz de espionar
outra pessoa.

Se seu objetivo é aprender como a captura REAL funciona, isso está descrito
em texto no README.md (seção "Como funciona um keylogger real"), que explica
o conceito sem fornecer código operacional.
"""

import datetime
import os

# ---------------------------------------------------------------------------
# "Input simulado": isso representa o que teria sido digitado.
# Em um keylogger real, isso viria de um hook de teclado do SO.
# Aqui, é só uma string que você escreve manualmente para teste.
# ---------------------------------------------------------------------------
SIMULATED_KEYSTROKES = [
    "usuario_teste digitou: ",
    "senha_de_exemplo_123",
    "\n",
    "isso eh so um texto de exemplo para o teste\n",
]

LOG_FILE = "simulated_keylog.txt"


def format_entry(text: str) -> str:
    """Formata uma 'captura' simulada com timestamp, como um keylogger real faria."""
    timestamp = datetime.datetime.now().isoformat(timespec="seconds")
    return f"[{timestamp}] {text}"


def write_log(entries, path: str) -> None:
    """Grava as entradas simuladas no arquivo de log local."""
    with open(path, "a", encoding="utf-8") as f:
        for entry in entries:
            f.write(format_entry(entry))
    print(f"[OK] Log simulado gravado em: {os.path.abspath(path)}")


def main():
    print("=== Demonstração de Keylogger Simulado (SEM captura real) ===")
    print("Usando dados de teste pré-definidos no próprio script.\n")
    write_log(SIMULATED_KEYSTROKES, LOG_FILE)
    print("\nAbra o arquivo gerado para ver o formato do log.")
    print("Nenhuma tecla real do seu teclado foi capturada por este script.")


if __name__ == "__main__":
    main()
