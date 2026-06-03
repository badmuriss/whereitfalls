import type { Confidence, ObjectType } from "../api/types";

export const OBJECT_TYPE_LABEL: Record<ObjectType, string> = {
  payload: "Satélite",
  rocket_body: "Estágio de foguete",
  debris: "Detrito",
};

export const CONFIDENCE_LABEL: Record<Confidence, string> = {
  low: "Confiança baixa",
  medium: "Confiança média",
  high: "Confiança alta",
};

/** Confiança em linguagem de leigo (quão precisa é a previsão). */
export const CONFIDENCE_PLAIN: Record<Confidence, string> = {
  low: "Previsão ainda imprecisa",
  medium: "Previsão razoável",
  high: "Previsão confiável",
};

/** Glossário curto para tooltips — explica jargão em 1 frase para o público leigo. */
export const GLOSSARY: Record<string, string> = {
  NORAD: "Número de catálogo do objeto no registro oficial de objetos em órbita (EUA).",
  janela:
    "Intervalo de tempo em que a queda deve acontecer. Quanto menor, mais precisa a previsão.",
  corredor:
    "Faixa no solo sob a trajetória do objeto, onde os fragmentos têm mais chance de cair.",
  índice:
    "Nota de 0 a 100 que combina o quão perto a região está do corredor e quanta gente/estrutura há ali. Não é a probabilidade de ser atingido.",
  reentrada: "Quando o objeto volta à atmosfera e parte dele pode não queimar e atingir o solo.",
};
