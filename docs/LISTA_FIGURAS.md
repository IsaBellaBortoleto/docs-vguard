# Lista de figuras e tabelas do relatório final do V-GUARD

## Contexto
O rascunho (`relatorio_final_versao nao finalizada.pdf`) tem as Figuras 8 a 12. As Figuras 8 e 9 ainda não têm imagem. As seções 2.3 (compartimentos) e 3/3.1 (ensaios) estão vazias. A conclusão cita resultados sem nenhuma figura ou tabela que os comprove: OBD intermitente no Voyage, cabo da OV5647 curto, troca pela webcam, envio após reconexão e mapa no painel.
Objetivo: completar a lista da equipe, dizer em que seção cada item entra e o que ele precisa mostrar.

Legenda: **[já existe]** = arquivo em `docs/diagramas/`; **[da equipe]** = item da lista original.

---

## Cap. 1 — Introdução
| # | Item | O que mostrar |
|---|---|---|
| 1 | Fig. 8 "O perigo de dirigir com sono" (está vazia) | Uma imagem com licença CC, ou um gráfico com os números do texto: 1,19 mi de mortes por ano (OMS), 44.529 no Brasil, cerca de 90% dos acidentes com fator humano e cerca de 1 em 10 com sono. O gráfico é mais fácil de defender, porque toda imagem precisa de fonte e licença. |
| 2 | Fig. 9 "Visão geral do V-GUARD" (está vazia) | Desenho simples: carro → caixa (Pi + ESP32 + câmera) → 4G/Wi-Fi → servidor → painel. Serve para o leitor leigo e não repete a Fig. 10. |

## Cap. 2.1 — Arquitetura
| # | Item | O que mostrar |
|---|---|---|
| 3 | Diagrama de blocos do hardware **[já existe: `statecharts/mermaid/versao2/05_hw_geral.png`]** | Diz quais placas se ligam a quais e por qual interface (CSI, USB-serial, CAN, I²C/SPI, UART do GNSS). Hoje o texto descreve isso, mas não há figura. Conferir se a versão já tem o GPS no A7670SA e o microSD no ESP32 da revisão de 10/11. |
| 4 | Esquemático simplificado **[já existe: `diagramas/esquematico/esquematico_simplificado.png`]** | Alimentação 12 V → LM2596 → Pi/ESP32, PWRKEY do modem. Pode ir no corpo ou num apêndice. |
| 5 | Diagrama de alimentação **[já existe: `06_hw_alimentacao.png`]** + **tabela de consumo** | Uma linha por componente com corrente e tensão, mais o total. A pendência "conta de consumo" ainda está aberta. |
| 6 | Sequência do envio de evento **[já existe: `diagramas/sincronizacao.pdf` / `gerenciamento_de_eventos.pdf`]** | O texto explica MQTT QoS 1 → PUT da foto → HTTP 200 e a fila no cartão. Um diagrama de sequência deixa isso claro para quem não conhece MQTT. |
| 7 | Tabela de mensagens | Tópico/rota, conteúdo, periodicidade e QoS (telemetria 1 s QoS 0, saúde 1 min, evento QoS 1, foto PUT). Resume três parágrafos do texto. |

## Cap. 2.2 — Visão computacional
| # | Item | O que mostrar |
|---|---|---|
| 8 | Quadro real com os pontos do MediaPipe desenhados | Uma foto de alguém da equipe na câmera do protótipo, com os pontos, o EAR, o MAR e o yaw/pitch na tela. A Fig. 12 hoje usa imagens de outros artigos; esta mostra o sistema da equipe funcionando. |
| 9 | Gráfico EAR/MAR × tempo | Um trecho gravado com um piscar, um olho fechado por alguns segundos e um bocejo. Linhas horizontais nos limiares (MAR 0,60) e área sombreada onde a condição durou mais que 1,5 s. É a figura que melhor explica o "limiar + duração". |
| 10 | Gráfico yaw/pitch × tempo | O mesmo para distração: uma olhada no retrovisor (curta, não dispara) e um desvio de mais de 2 s (dispara). Mostra por que existe o critério de duração. |
| 11 | Tabela de parâmetros do detector | Sinal, limiar, duração mínima, categoria e intervalo entre eventos (5 s; 5 min para "sem rosto"). Os valores estão espalhados pelo texto. |
| 12 | Statechart da visão **[já existe: `03_visao.png`]** | Para mostrar a calibração, a detecção e a ausência de rosto. |

## Cap. 2.3 — Compartimentos (seção vazia)
| # | Item | O que mostrar |
|---|---|---|
| 13 | Imagem do modelo 3D **[da equipe]** | Mostrar em vista explodida ou com cotas os compartimentos da Pi e do ESP32, a saída da câmera e a ventilação. |
| 14 | Foto das impressões 3D **[da equipe]** | Foto da peça vazia, ao lado de uma régua ou de um objeto conhecido para dar a escala. |
| 15 | Foto da placa universal **[da equipe]** | Duas fotos, frente e verso (soldas), com setas legendando cada módulo (MCP2515, ADXL345, conversor etc.). Sem legenda, quem não montou não reconhece as peças. |
| 16 | V-GUARD montado, fora do carro **[da equipe]** | Com a tampa aberta, para ver as placas nos compartimentos. |
| 17 | V-GUARD instalado no carro **[da equipe]** | Duas fotos: uma de longe (onde fica no painel ou para-brisa, de onde a câmera vê o motorista) e uma de perto (ligação na porta OBD). |

## Cap. 2.4 — Integração ESP32 ↔ Pi
| # | Item | O que mostrar |
|---|---|---|
| 18 | Exemplo de linha serial | Um quadro com 2 ou 3 linhas reais (tipo, sequência, marca temporal, checksum), com cada campo anotado. É curto e explica o protocolo melhor que o texto. |
| 19 | Statechart do firmware **[já existe: `versao3/02_firmware_esp32.png` e `02b_firmware_obd.png`]** | Conferir se ainda traz o aviso "OBD em programação" e removê-lo se o OBD já funciona. |

## Cap. 3 — Ensaios e resultados (seção vazia)
| # | Item | O que mostrar |
|---|---|---|
| 20 | Tabela das condições de ensaio | Para cada ensaio: câmera, iluminação, local (bancada ou carro), pessoa, duração e número de eventos provocados. Sem ela, os resultados não podem ser comparados. |
| 21 | Detecção facial por câmera **[da equipe]** | Tabela OV5647 × webcam com: % de quadros com rosto detectado, FPS na Pi, latência, acertos e falhas por tipo de evento (olho, bocejo, distração). Se possível, juntar um par de prints lado a lado com a mesma cena nas duas câmeras. |
| 22 | Detecção de dia × de noite **[da equipe]** | O mesmo formato da tabela anterior, com as linhas dia/noite × câmera. Acrescentar uma figura 2×2 com quadros reais (OV5647+IR à noite e webcam à noite). Essa figura justifica a frase da conclusão "a webcam não enxerga no escuro". |
| 23 | Matriz de confusão ou tabela de acertos | Eventos provocados × detectados (VP, FN, FP), por tipo. Diz se o detector funciona. Hoje a conclusão afirma isso sem números. |
| 24 | Desempenho da Pi (ensaio H02) | FPS e uso de CPU e temperatura × tempo. Mostra que a Pi 4B aguenta o processamento. |
| 25 | Corte de energia (ensaio H03) | Tabela com tentativas, registros perdidos e corrompidos. Comprova o objetivo "não perder registros". |
| 26 | Envio offline → online | Linha do tempo ou print do log: eventos gravados sem conexão e enviados ao reconectar, com HTTP 200. Comprova a segunda parte da conclusão. |
| 27 | Telemetria OBD no Voyage × outro carro | Gráfico de velocidade ou RPM × tempo dos dois carros: um contínuo, o outro com lacunas. Mostra a limitação citada na conclusão em vez de só descrevê-la. |
| 28 | Prints do painel | (a) lista de eventos, (b) detalhe de um evento com a foto e a janela de ±10 s de telemetria, (c) trajeto no mapa. O objetivo específico promete as três coisas, e hoje não há nenhuma figura do painel. |
| 29 | Tabela final de objetivos × resultado | Para cada objetivo específico: atingido, parcial ou não, e em qual ensaio ou figura está a prova. Fecha o relatório e serve de base para a conclusão. |

---

## Prioridade (se faltar tempo)
1. **Precisa de ensaio ou foto, e o texto depende disso:** 17, 21, 22, 23, 26, 28. A conclusão afirma coisas que hoje não têm prova.
2. **Preenchem as seções vazias:** 13–16 (seção 2.3) e 20 (seção 3).
3. **Já existem, é só inserir:** 3, 4, 6, 12, 19.
4. **Ajudam na leitura, mas são opcionais:** 1, 2, 7, 9, 10, 11, 18, 24, 25, 27, 29.

## Lembretes para a equipe
- Toda figura precisa de "Fonte:" (autoria própria ou citação + licença, como já foi feito na Fig. 12).
- Todas as fotos com pessoas devem mostrar só membros da equipe, que autorizam o uso.
- Numerar as figuras a partir de 1. O rascunho começa na Figura 8 porque herdou a numeração do modelo.
- Para os gráficos 9, 10 e 27 é preciso gravar os valores (CSV ou log) durante o ensaio. Combinar isso **antes** de ir para o carro.

## Verificação
Conferir que cada afirmação da conclusão aponta para uma figura ou tabela do Cap. 3. Conferir também que as seções 2.3 e 3.1 não ficam sem nenhuma figura.
