# Esboço do diagrama funcional do V-GUARD (no estilo do AirDrums)

## Contexto
O diagrama funcional segue o estilo da Figura 2 do AirDrums: ícones simples (pessoa, objetos), linhas cheias para as ligações físicas e, com linhas tracejadas, uma "lupa" que abre o interior de cada caixa. Ele deve ocupar a Fig. 9 do relatório ("Visão geral do V-GUARD"), que está vazia.
As conexões vêm de `docs/diagramas/statecharts/mermaid/versao2/05_hw_geral.mmd`, `06_hw_alimentacao.mmd` e `07_hw_aquisicao.mmd`, revisados em 10/11.

## Esboço (esquerda → direita, como no AirDrums)

```
                                   ┌─────────────────────┐
                                   │   Câmera OV5647     │   (ou webcam USB,
   👤 MOTORISTA  ◄── observa ───── │   + LEDs IR         │    se for o caso
                                   └──────────┬──────────┘    do vídeo final)
                                              │ CSI
                                              ▼
                     ┌──────────────────────────────────────────┐        ((( 4G / Wi-Fi )))      ☁ SERVIDOR        🖥 PAINEL WEB
   🚗 CARRO          │              CAIXA V-GUARD               │ ─────────────────────────► (API + banco) ───► (eventos, fotos,
   ├─ Tomada OBD-II ─┤ (cabo OBD)                               │                                                 mapa)
   └─ 12 V acendedor ┤ (cabo de força)                          │
                     └───────┬───────────────────────┬──────────┘
                             ┆ (tracejado: "abre")   ┆
              ┌──────────────┴────────────┐   ┌──────┴──────────────────────────────────┐
              │ COMPARTIMENTO ESP32       │   │ COMPARTIMENTO RASPBERRY PI              │
              │ ┌───────┐   ┌──────────┐  │   │ ┌──────────────┐   ┌──────────────────┐ │
              │ │ ESP32 │───│ ADXL345  │  │USB│ │ Raspberry Pi │───│ A7670SA 4G + GPS │ │
              │ │       │───│ microSD  │  │◄─►│ │ 4B + microSD │   │ (antenas 4G/GNSS)│ │
              │ │       │───│ Conv.nív.│  │   │ └──────────────┘   └──────────────────┘ │
              │ └───────┘   │ → MCP2515│  │   │ ┌─────────────────────────────────────┐ │
              │             └──────────┘  │   │ │ Alimentação: carregador USB + LM2596│ │
              └───────────────────────────┘   │ └─────────────────────────────────────┘ │
                                              └─────────────────────────────────────────┘
```

## Elementos e ligações para desenhar

**Fora da caixa (ícones)**
| Elemento | Ícone sugerido | Liga em | Tipo de linha |
|---|---|---|---|
| Motorista | silhueta de pessoa, igual à do AirDrums | Câmera | seta "observa", sem fio |
| Câmera OV5647 + LEDs IR | câmera pequena, presa no painel | Caixa (Pi) | linha cheia, "CSI" |
| Carro: tomada OBD-II | conector trapezoidal de 16 pinos | Caixa (módulo CAN) | linha cheia, "OBD-II / CAN" |
| Carro: 12 V do acendedor | plugue de acendedor | Caixa (alimentação) | linha cheia, "12 V" |
| Antenas 4G e GNSS | duas antenas pequenas | Caixa (A7670SA) | linha curta |
| Rede 4G / Wi-Fi | ondas de sinal (no lugar do alto-falante do AirDrums) | Servidor | linha tracejada ou raios |
| Servidor | nuvem | Painel | seta |
| Painel web | monitor ou notebook com um mapa | n/a | n/a |

**Dentro da caixa (lupa tracejada; dois compartimentos, como na seção 2.3)**
- **Compartimento do ESP32:** ESP32, ADXL345 (I²C), microSD (SPI) e módulo CAN MCP2515 + TJA1050.
- **Compartimento da Raspberry Pi:** Pi 4B com microSD, módulo A7670SA (4G e GPS, ligado à Pi por USB e pelo PWRKEY via transistor) e alimentação (carregador USB 54 W + LM2596).
- Entre os dois compartimentos: **um cabo USB** (dados + 5 V).

## Nível de detalhe
- Manter **só os nomes dos módulos** (ESP32, ADXL345, MCP2515…), como o AirDrums faz com ESP32/MPU6050/UDA1334A.
- **Não colocar pinos nem GPIOs.** Isso já está nos diagramas 05 a 07 e no esquemático. No diagrama funcional, eles poluem o desenho.
- Rótulos nas linhas, no máximo 1 ou 2 palavras: CSI, USB, OBD-II, 12 V, 4G/Wi-Fi.
- Legenda: "Figura 9 – Diagrama funcional do V-GUARD. Fonte: Autoria própria."

## Decisões a confirmar
- **Câmera:** desenhar a OV5647 (projeto) ou a webcam (usada no vídeo final)? O ideal é desenhar a que aparece nas fotos e no vídeo.
- **Microfone e alto-falante:** o V-GUARD não alerta o motorista, então não há ícone de saída de som.

## Próximo passo (depois de aprovado)
Salvar este esboço em `docs/diagramas/funcional_esboco.md`. Se quiser, também gerar um SVG em preto e branco no mesmo estilo, para editar no draw.io ou Figma.
