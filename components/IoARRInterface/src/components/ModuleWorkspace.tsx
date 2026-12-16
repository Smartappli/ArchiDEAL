import { useI18n } from "../i18n/I18nProvider";
import type { MessageKey } from "../i18n/messages";
import type { IoARRModule, ModuleConnection, ModuleKey } from "../types";
import { ApplicationManagementPanel } from "./ApplicationManagementPanel";
import { DatasetAccessPanel } from "./DatasetAccessPanel";
import { DatasetManagementPanel } from "./DatasetManagementPanel";
import { DeviceManagementPanel } from "./DeviceManagementPanel";
import { ManagementAreaPanel } from "./ManagementAreaPanel";
import { RoutePublicationPanel } from "./RoutePublicationPanel";
import { RuntimeDeploymentPanel } from "./RuntimeDeploymentPanel";
import { ScientificManagementPanel } from "./ScientificManagementPanel";
import { StatusPill } from "./StatusPill";
import { UserManagementPanel } from "./UserManagementPanel";

interface WorkspaceArea {
  id: string;
  title: MessageKey;
  description: MessageKey;
}

interface WorkspaceCopy {
  title: MessageKey;
  summary: MessageKey;
  areas: WorkspaceArea[];
}

const workspaceCopy: Record<ModuleKey, WorkspaceCopy> = {
  ioarriot: {
    title: "workspace.ioarriot.title",
    summary: "workspace.ioarriot.summary",
    areas: [
      {
        id: "devices",
        title: "workspace.ioarriot.devices.title",
        description: "workspace.ioarriot.devices.description",
      },
      {
        id: "telemetry",
        title: "workspace.ioarriot.telemetry.title",
        description: "workspace.ioarriot.telemetry.description",
      },
      {
        id: "rules",
        title: "workspace.ioarriot.rules.title",
        description: "workspace.ioarriot.rules.description",
      },
    ],
  },
  ioarrhost: {
    title: "workspace.ioarrhost.title",
    summary: "workspace.ioarrhost.summary",
    areas: [
      {
        id: "deployments",
        title: "workspace.ioarrhost.deployments.title",
        description: "workspace.ioarrhost.deployments.description",
      },
      {
        id: "runtime",
        title: "workspace.ioarrhost.runtime.title",
        description: "workspace.ioarrhost.runtime.description",
      },
      {
        id: "apps",
        title: "workspace.ioarrhost.apps.title",
        description: "workspace.ioarrhost.apps.description",
      },
      {
        id: "domains",
        title: "workspace.ioarrhost.domains.title",
        description: "workspace.ioarrhost.domains.description",
      },
      {
        id: "users",
        title: "workspace.ioarrhost.users.title",
        description: "workspace.ioarrhost.users.description",
      },
    ],
  },
  ioarrdata: {
    title: "workspace.ioarrdata.title",
    summary: "workspace.ioarrdata.summary",
    areas: [
      {
        id: "datasets",
        title: "workspace.ioarrdata.datasets.title",
        description: "workspace.ioarrdata.datasets.description",
      },
      {
        id: "experiments",
        title: "workspace.ioarrdata.experiments.title",
        description: "workspace.ioarrdata.experiments.description",
      },
      {
        id: "sensors",
        title: "workspace.ioarrdata.sensors.title",
        description: "workspace.ioarrdata.sensors.description",
      },
      {
        id: "gps",
        title: "workspace.ioarrdata.gps.title",
        description: "workspace.ioarrdata.gps.description",
      },
      {
        id: "access",
        title: "workspace.ioarrdata.access.title",
        description: "workspace.ioarrdata.access.description",
      },
      {
        id: "governance",
        title: "workspace.ioarrdata.governance.title",
        description: "workspace.ioarrdata.governance.description",
      },
    ],
  },
};

export function getDefaultWorkspaceArea(moduleKey: ModuleKey): string {
  return workspaceCopy[moduleKey].areas[0].id;
}

export function isWorkspaceArea(moduleKey: ModuleKey, areaId: string): boolean {
  return workspaceCopy[moduleKey].areas.some((area) => area.id === areaId);
}

interface ModuleWorkspaceProps {
  activeAreaId: string;
  connection?: ModuleConnection;
  module: IoARRModule;
  onBackHome: () => void;
  onSelectArea: (areaId: string) => void;
}

export function ModuleWorkspace({
  activeAreaId,
  connection,
  module,
  onBackHome,
  onSelectArea,
}: ModuleWorkspaceProps) {
  const { t } = useI18n();
  const copy = workspaceCopy[module.key];
  const activeArea = copy.areas.find((area) => area.id === activeAreaId) ?? copy.areas[0];

  function renderActiveArea() {
    const sharedProps = {
      areaDescription: t(activeArea.description),
      areaTitle: t(activeArea.title),
      moduleName: module.name,
    };

    if (module.key === "ioarriot" && activeArea.id === "devices") {
      return <DeviceManagementPanel {...sharedProps} />;
    }
    if (module.key === "ioarrhost" && activeArea.id === "apps") {
      return <ApplicationManagementPanel {...sharedProps} mode="applications" />;
    }
    if (module.key === "ioarrhost" && activeArea.id === "deployments") {
      return <ApplicationManagementPanel {...sharedProps} mode="releases" />;
    }
    if (module.key === "ioarrhost" && activeArea.id === "runtime") {
      return <RuntimeDeploymentPanel {...sharedProps} />;
    }
    if (module.key === "ioarrhost" && activeArea.id === "domains") {
      return <RoutePublicationPanel {...sharedProps} />;
    }
    if (module.key === "ioarrhost" && activeArea.id === "users") {
      return <UserManagementPanel {...sharedProps} />;
    }
    if (module.key === "ioarrdata" && activeArea.id === "access") {
      return <DatasetAccessPanel {...sharedProps} />;
    }
    if (module.key === "ioarrdata" && activeArea.id === "datasets") {
      return <DatasetManagementPanel {...sharedProps} />;
    }
    if (
      module.key === "ioarrdata"
      && (activeArea.id === "experiments" || activeArea.id === "sensors" || activeArea.id === "gps")
    ) {
      return <ScientificManagementPanel {...sharedProps} key={activeArea.id} kind={activeArea.id} />;
    }
    return (
      <ManagementAreaPanel
        {...sharedProps}
        areaId={activeArea.id}
        moduleKey={module.key}
      />
    );
  }

  return (
    <section className="module-workspace" aria-labelledby="workspace-title">
      <div className="module-workspace__header">
        <button className="module-workspace__back" onClick={onBackHome} type="button">
          {t("workspace.backHome")}
        </button>
        <span className="section-kicker">{t("workspace.kicker")}</span>
        <div className="module-workspace__heading">
          <div>
            <h1 id="workspace-title">{t(copy.title)}</h1>
            <p>{t(copy.summary)}</p>
          </div>
          <StatusPill status={connection ? module.status : "pending"} />
        </div>
      </div>

      <div className="module-workspace__body">
        <nav aria-label={t("workspace.managedAreas", { module: module.name })} className="module-workspace__nav">
          {copy.areas.map((area, index) => (
            <button
              aria-label={t(area.title)}
              aria-current={area.id === activeArea.id ? "page" : undefined}
              className={area.id === activeArea.id ? "module-workspace__nav-item module-workspace__nav-item--active" : "module-workspace__nav-item"}
              data-area-id={area.id}
              key={area.id}
              onClick={() => onSelectArea(area.id)}
              type="button"
            >
              <span className="module-workspace__nav-index" aria-hidden="true">{index + 1}</span>
              <span>
                <strong>{t(area.title)}</strong>
                <small>{t(area.description)}</small>
              </span>
            </button>
          ))}
        </nav>

        {renderActiveArea()}
      </div>
    </section>
  );
}
