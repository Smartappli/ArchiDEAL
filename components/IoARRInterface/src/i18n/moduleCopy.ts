import type { IoARRModule, ModuleKey } from "../types";
import type { MessageKey, MessageParams } from "./messages";

type Translate = (key: MessageKey, params?: MessageParams) => string;

interface ModuleCopyKeys {
  summary: MessageKey;
  endpointLabel: MessageKey;
  capabilities: MessageKey[];
  integrations: MessageKey[];
}

const moduleCopyKeys: Record<ModuleKey, ModuleCopyKeys> = {
  ioarrhost: {
    summary: "moduleCopy.ioarrhost.summary",
    endpointLabel: "moduleCopy.ioarrhost.endpoint",
    capabilities: [
      "moduleCopy.ioarrhost.capabilityApplicationCatalog",
      "moduleCopy.ioarrhost.capabilityReleaseMetadata",
      "moduleCopy.ioarrhost.capabilityApisixRoutes",
      "moduleCopy.ioarrhost.capabilityHealthProbes",
    ],
    integrations: [
      "moduleCopy.ioarrhost.integrationApisix",
      "moduleCopy.ioarrhost.integrationValkey",
      "moduleCopy.ioarrhost.integrationNats",
      "moduleCopy.ioarrhost.integrationDjango",
    ],
  },
  ioarriot: {
    summary: "moduleCopy.ioarriot.summary",
    endpointLabel: "moduleCopy.ioarriot.endpoint",
    capabilities: [
      "moduleCopy.ioarriot.capabilityDeviceRegistry",
      "moduleCopy.ioarriot.capabilityTelemetry",
      "moduleCopy.ioarriot.capabilityRulesEngine",
      "moduleCopy.ioarriot.capabilityEdgeUpdates",
    ],
    integrations: [
      "moduleCopy.ioarriot.integrationMqtt",
      "moduleCopy.ioarriot.integrationNats",
      "moduleCopy.ioarriot.integrationEdgeAgents",
      "moduleCopy.ioarriot.integrationAlerting",
    ],
  },
  ioarrdata: {
    summary: "moduleCopy.ioarrdata.summary",
    endpointLabel: "moduleCopy.ioarrdata.endpoint",
    capabilities: [
      "moduleCopy.ioarrdata.capabilityPipelines",
      "moduleCopy.ioarrdata.capabilityCatalog",
      "moduleCopy.ioarrdata.capabilityLineage",
      "moduleCopy.ioarrdata.capabilityAccessPolicies",
    ],
    integrations: [
      "moduleCopy.ioarrdata.integrationObjectStorage",
      "moduleCopy.ioarrdata.integrationWarehouse",
      "moduleCopy.ioarrdata.integrationIam",
      "moduleCopy.ioarrdata.integrationAuditLogs",
    ],
  },
};

export function localizeModules(modules: IoARRModule[], t: Translate): IoARRModule[] {
  return modules.map((module) => {
    const copy = moduleCopyKeys[module.key];

    return {
      ...module,
      summary: t(copy.summary),
      endpointLabel: t(copy.endpointLabel),
      capabilities: copy.capabilities.map((key) => t(key)),
      integrations: copy.integrations.map((key) => t(key)),
    };
  });
}
