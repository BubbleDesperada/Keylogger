# Simulação Educacional de Keylogger (Python)

> ⚠️ **Aviso importante sobre este repositório**
> Este projeto **não contém um keylogger funcional**. Ele demonstra a *mecânica conceitual* de captura → formatação → gravação de dados usando **input de teste fornecido manualmente**, não captura real de teclado do sistema operacional. Isso foi uma decisão deliberada: um keylogger real é uma ferramenta de espionagem/malware mesmo quando construído "para fins educacionais", e publicá-lo funcional num repositório público representa risco real de uso indevido por terceiros. A seção abaixo explica o motivo técnico dessa escolha.

## Por que não existe aqui um keylogger "desativável"

Uma ideia comum é: "e se eu escrever o keylogger real, mas colocar uma trava (`if False`, uma flag, um comentário) que impede ele de rodar?"

Isso não funciona como proteção, por um motivo simples: **a captura de teclas é a própria funcionalidade maliciosa**, não um efeito colateral dela. Não existe uma parte "neutra" do código e uma parte "perigosa" separada por um `if`. Remover uma linha, trocar uma flag de `False` para `True`, ou comentar uma trava reativa o comportamento completo — ou seja, o artefato publicado já é, estruturalmente, um keylogger funcional com um interruptor. Isso é diferente de nunca ter escrito a parte perigosa.

Por isso, a abordagem deste repositório foi outra: **simular a etapa de formatação e gravação com dados de teste**, e **documentar em texto** (sem código operacional) como a etapa de captura real funciona.

## O que o script `keylogger_sim.py` faz

- Usa uma lista de strings **escritas manualmente no próprio código** (`SIMULATED_KEYSTROKES`), representando o que seriam teclas digitadas.
- Formata cada entrada com timestamp, no mesmo estilo que uma ferramenta real usaria.
- Grava o resultado em `simulated_keylog.txt`.

## O que ele deliberadamente NÃO faz

- Não usa `pynput`, `keyboard`, `pyHook`, `SetWindowsHookEx`, leitura de `/dev/input/event*`, nem nenhuma outra API de captura de teclado do SO.
- Não roda em background, não se oculta de gerenciadores de processo, não cria persistência (registro, cron, serviços).
- Não envia dados por e-mail, HTTP, ou qualquer canal de rede.

## Como funciona um keylogger real (explicação conceitual, sem código operacional)

Keyloggers reais geralmente se dividem em duas categorias:

**1. Keyloggers em nível de software (hooks de API)**
- No Windows, usam a API `SetWindowsHookEx` com o tipo `WH_KEYBOARD_LL`, que registra uma função de callback chamada pelo sistema a cada tecla pressionada, globalmente, antes mesmo de chegar à aplicação em foco.
- No Linux, podem ler diretamente de `/dev/input/eventX` (requer privilégios) ou usar bibliotecas como X11 `XGrabKeyboard`.
- No macOS, usam `CGEventTap` da Core Graphics framework.

**2. Keyloggers em nível de kernel/driver**
- Interceptam eventos antes mesmo da camada de hooks de usuário, exigindo driver assinado ou modo kernel — mais difíceis de detectar, mas também mais difíceis de implantar sem privilégios administrativos.

**Etapas comuns depois da captura:**
1. **Buffer** — as teclas capturadas ficam em memória por um tempo, para evitar escrita em disco a cada tecla (o que geraria I/O suspeito).
2. **Formatação** — adiciona-se contexto: janela ativa, timestamp, às vezes até captura de tela.
3. **Exfiltração** — envio periódico para um servidor remoto (e-mail, HTTP POST, DNS tunneling), para não depender de acesso físico à máquina.
4. **Ofuscação/persistência** — para sobreviver a reinicializações e dificultar remoção (entradas de registro, serviços disfarçados, nomes de processo enganosos).

## Como isso é detectado na prática

- **EDR/Antivírus comportamental**: monitoram chamadas suspeitas a `SetWindowsHookEx` com `WH_KEYBOARD_LL`, acesso direto a dispositivos de input, ou processos que leem continuamente buffers de teclado sem justificativa.
- **Análise de rede**: tráfego periódico e de baixo volume para destinos incomuns (típico de exfiltração lenta) é um indicador clássico.
- **Integridade de processos**: keyloggers costumam se disfarçar com nomes de processos legítimos (`svchost`, `explorer`) — soluções de EDR comparam hash e assinatura digital do binário contra o nome esperado.
- **Monitoramento de autostart**: entradas novas em chaves de registro de inicialização, tarefas agendadas ou serviços são sinais de persistência.
- **Ferramentas específicas**: Sysinternals `Autoruns` e `Process Monitor` (Windows), `rkhunter`/`chkrootkit` (Linux) ajudam a identificar hooks e persistência anômala.

## Medidas de prevenção e defesa

| Medida | Como ajuda |
|---|---|
| Antivírus/EDR atualizado | Detecta assinaturas conhecidas e comportamento de hook de teclado |
| Autenticação multifator (MFA) | Reduz o impacto de uma senha capturada, pois um segundo fator é necessário |
| Teclado virtual / autenticação biométrica em sistemas sensíveis | Evita captura via hook de teclado físico |
| Princípio do menor privilégio | Dificulta a instalação de hooks e drivers que exigem privilégios elevados |
| Firewall e monitoramento de saída (egress filtering) | Dificulta a exfiltração de dados capturados |
| Conscientização do usuário | Evita a instalação inicial via phishing/engenharia social, vetor mais comum |
| Sandboxing de aplicações não confiáveis | Impede que um executável desconhecido tenha acesso a APIs de input globais |
| Atualizações de SO e aplicativos | Fecha vulnerabilidades usadas para elevar privilégios e instalar hooks em nível de kernel |

## Mapeamento MITRE ATT&CK

- **T1056.001 — Input Capture: Keylogging**: técnica correspondente à captura de teclas descrita acima.
- **T1041 — Exfiltration Over C2 Channel**: corresponde à etapa de envio dos dados capturados.
- **T1547 — Boot or Logon Autostart Execution**: corresponde às técnicas de persistência mencionadas.

## Estrutura do repositório

```
keylogger-sim/
├── README.md                  # este arquivo
├── keylogger_sim.py           # script de demonstração (sem captura real)
├── simulated_keylog.txt       # exemplo de saída gerada pelo script
└── images/                    # capturas de tela (opcional)
```

## Reflexão final

O exercício mais importante aqui não foi escrever código de captura, mas entender **por que** certas APIs do sistema operacional são tão sensíveis que seu uso indevido é, por si só, a definição operacional de spyware — e por que a defesa contra isso depende menos de "detectar o código malicioso em si" e mais de monitorar comportamento (hooks globais, persistência, exfiltração lenta) e de reduzir a superfície de ataque (privilégios, MFA, conscientização).
