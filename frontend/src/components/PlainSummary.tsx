import { ArrowRight } from "lucide-react";

import type { ReentrySummary, RiskRegion } from "../api/types";
import { useNow } from "../hooks/useNow";
import { humanCountdown } from "../lib/format";
import { OBJECT_TYPE_LABEL } from "../lib/labels";
import { plainAction, plainRiskSentence, plainRiskWord, tierStyle } from "../lib/severity";

interface PlainSummaryProps {
  event: ReentrySummary;
  leadRisk: RiskRegion | undefined;
}

/**
 * Resumo em linguagem de leigo: o que está acontecendo, quão sério é e o que
 * fazer. Leitura primária para público não técnico (seguradoras, gestão).
 * O detalhe técnico (índice, janela exata, ação operacional) fica abaixo.
 */
export function PlainSummary({ event, leadRisk }: PlainSummaryProps) {
  const now = useNow(30000);
  const timing = humanCountdown(event.predicted_reentry_utc, now);
  const region = leadRisk?.label ?? leadRisk?.region ?? "";
  const tier = leadRisk ? tierStyle(leadRisk.score) : undefined;
  const object = OBJECT_TYPE_LABEL[event.type].toLowerCase();

  return (
    <div className="plain" data-tier={tier?.tier ?? "monitor"}>
      <span className="plain__chip">
        <i className="plain__dot" aria-hidden />
        {leadRisk ? plainRiskWord(leadRisk.score) : "Sem risco no momento"}
      </span>

      <p className="plain__lead">
        {timing.past
          ? `A queda do ${object} pode estar acontecendo agora.`
          : `Um ${object} deve cair ${timing.label}.`}{" "}
        {leadRisk ? plainRiskSentence(leadRisk.score, region) : null}
      </p>

      {leadRisk ? (
        <div className="plain__action">
          <ArrowRight size={15} strokeWidth={2} aria-hidden />
          <span>{plainAction(leadRisk.score)}</span>
        </div>
      ) : null}
    </div>
  );
}
