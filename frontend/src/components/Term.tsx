import type { ReactNode } from "react";

import { GLOSSARY } from "../lib/labels";

interface TermProps {
  /** Chave no GLOSSARY (ex.: "NORAD", "janela"). */
  term: keyof typeof GLOSSARY | string;
  /** Texto exibido; default = a própria chave. */
  children?: ReactNode;
}

/**
 * Termo técnico com explicação em hover/foco — torna o jargão acessível ao
 * público leigo sem poluir a interface. Tooltip CSS, acessível por teclado.
 */
export function Term({ term, children }: TermProps) {
  const definition = GLOSSARY[term];
  if (!definition) return <>{children ?? term}</>;
  return (
    <span className="term" tabIndex={0} role="note" aria-label={`${term}: ${definition}`}>
      {children ?? term}
      <span className="term__tip" role="tooltip">
        {definition}
      </span>
    </span>
  );
}
