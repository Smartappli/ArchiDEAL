import type { CSSProperties } from "react";
import { useI18n } from "../i18n/I18nProvider";
import type { IoARRModule, ModuleKey } from "../types";
import { StatusPill } from "./StatusPill";

interface ModuleCardProps {
  module: IoARRModule;
  isActive: boolean;
  isPending: boolean;
  onSelect: (key: ModuleKey) => void;
  order: number;
}

export function ModuleCard({ module, isActive, isPending, onSelect, order }: ModuleCardProps) {
  const { t } = useI18n();

  return (
    <button
      aria-pressed={isActive}
      className={`module-card reveal ${isActive ? "module-card--active" : ""}`}
      onClick={() => onSelect(module.key)}
      style={{ "--accent": module.accent, "--order": order } as CSSProperties}
      type="button"
    >
      <span className="module-card__eyebrow">{module.endpointLabel}</span>
      <div className="module-card__head">
        <h3>{module.name}</h3>
        <StatusPill status={isPending ? "pending" : module.status} />
      </div>
      <p>{module.summary}</p>
      <div className="module-card__capabilities" aria-label={t("module.capabilitiesAria", { module: module.name })}>
        {module.capabilities.slice(0, 3).map((capability) => (
          <span key={capability}>{capability}</span>
        ))}
      </div>
      <span className="module-card__action" aria-hidden="true">
        {t("workspace.kicker")} <span>→</span>
      </span>
    </button>
  );
}
