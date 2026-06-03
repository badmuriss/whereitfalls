import { useRef, useState, type ReactNode } from "react";

import { GLOSSARY } from "../lib/labels";

interface TermProps {
  /** Chave no GLOSSARY (ex.: "NORAD", "janela"). */
  term: keyof typeof GLOSSARY | string;
  /** Texto exibido; default = a própria chave. */
  children?: ReactNode;
}

const TIP_WIDTH = 260;

/**
 * Termo técnico com explicação em hover/foco — torna o jargão acessível ao
 * público leigo sem poluir a interface. O balão usa posição `fixed` calculada
 * no momento da exibição, então não entra no fluxo (não cria scroll nos painéis)
 * nem é cortado por containers com overflow.
 */
export function Term({ term, children }: TermProps) {
  const definition = GLOSSARY[term];
  const ref = useRef<HTMLSpanElement>(null);
  const [pos, setPos] = useState<{ top: number; left: number } | null>(null);

  if (!definition) return <>{children ?? term}</>;

  function show() {
    const el = ref.current;
    if (!el) return;
    const r = el.getBoundingClientRect();
    const left = Math.min(Math.max(8, r.left), window.innerWidth - TIP_WIDTH - 8);
    setPos({ top: r.top, left });
  }
  const hide = () => setPos(null);

  return (
    <span
      ref={ref}
      className="term"
      tabIndex={0}
      role="note"
      aria-label={`${term}: ${definition}`}
      onMouseEnter={show}
      onMouseLeave={hide}
      onFocus={show}
      onBlur={hide}
    >
      {children ?? term}
      {pos ? (
        <span
          className="term__tip"
          role="tooltip"
          style={{ top: pos.top, left: pos.left, width: TIP_WIDTH }}
        >
          {definition}
        </span>
      ) : null}
    </span>
  );
}
