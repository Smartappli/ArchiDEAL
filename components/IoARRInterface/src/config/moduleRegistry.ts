import type { ModuleKey } from "../types";

export interface ModuleProbeConfig {
  id: string;
  label: string;
  baseUrl?: string;
  path: string;
  healthContract?:
    | {
        kind: "status";
        expectedService?: string;
        requiredDependencies?: string[];
        requireCheckedAt?: boolean;
      }
    | {
        kind: "component-summary";
      };
}

export interface ModuleRuntimeConfig {
  key: ModuleKey;
  apiBaseUrl: string;
  healthPath: string;
  docsPath: string;
  probes: ModuleProbeConfig[];
}

export const moduleRuntimeConfig: Record<ModuleKey, ModuleRuntimeConfig> = {
  ioarrhost: {
    key: "ioarrhost",
    apiBaseUrl: import.meta.env.VITE_IOARRHOST_API_URL ?? "/ioarrhost",
    healthPath: "/api/gateway/health/",
    docsPath: "/docs/ioarrhost",
    probes: [
      {
        id: "gateway",
        label: "Gateway API",
        path: "/api/gateway/health/",
        healthContract: {
          kind: "status",
          expectedService: "gateway",
          requiredDependencies: ["database", "cache"],
        },
      },
    ],
  },
  ioarriot: {
    key: "ioarriot",
    apiBaseUrl: import.meta.env.VITE_IOARRIOT_API_URL ?? "/ioarriot",
    healthPath: "/healthz",
    docsPath: "/docs/ioarriot",
    probes: [
      {
        id: "management-console",
        label: "Management console",
        path: "/healthz",
        healthContract: {
          kind: "status",
          requireCheckedAt: true,
        },
      },
      {
        id: "platform-components",
        label: "Platform components",
        path: "/api/health",
        healthContract: {
          kind: "component-summary",
        },
      },
    ],
  },
  ioarrdata: {
    key: "ioarrdata",
    apiBaseUrl: import.meta.env.VITE_IOARRDATA_API_URL ?? "/ioarrdata/core",
    healthPath: "/health/ready/",
    docsPath: "/docs/ioarrdata",
    probes: [
      {
        id: "core",
        label: "Core layer",
        baseUrl: import.meta.env.VITE_IOARRDATA_CORE_API_URL ?? "/ioarrdata/core",
        path: "/health/ready/",
        healthContract: {
          kind: "status",
          expectedService: "core",
          requiredDependencies: ["database"],
        },
      },
      {
        id: "gps",
        label: "GPS layer",
        baseUrl: import.meta.env.VITE_IOARRDATA_GPS_API_URL ?? "/ioarrdata/gps",
        path: "/health/ready/",
        healthContract: {
          kind: "status",
          expectedService: "gps",
          requiredDependencies: ["database"],
        },
      },
      {
        id: "sensor",
        label: "Sensor layer",
        baseUrl: import.meta.env.VITE_IOARRDATA_SENSOR_API_URL ?? "/ioarrdata/sensor",
        path: "/health/ready/",
        healthContract: {
          kind: "status",
          expectedService: "sensor",
          requiredDependencies: ["database"],
        },
      },
    ],
  },
};
