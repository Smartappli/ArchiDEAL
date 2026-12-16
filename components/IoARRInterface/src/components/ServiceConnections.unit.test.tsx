import { render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import type { ModuleRuntimeConfig } from "../config/moduleRegistry";
import { I18nProvider } from "../i18n/I18nProvider";
import type { IoARRModule, ModuleConnection, ModuleKey } from "../types";
import { ServiceConnections } from "./ServiceConnections";

const modules: IoARRModule[] = [
  {
    key: "ioarrhost",
    name: "IoARRHost",
    shortName: "Host",
    summary: "",
    owner: "Platform",
    accent: "#000",
    status: "protected",
    endpointLabel: "Gateway",
    capabilities: [],
    integrations: [],
    metrics: [],
  },
];

const runtime: ModuleRuntimeConfig = {
  key: "ioarrhost",
  apiBaseUrl: "/ioarrhost",
  healthPath: "/api/gateway/health/",
  docsPath: "/docs/ioarrhost",
  probes: [{ id: "gateway", label: "Gateway API", path: "/api/gateway/health/" }],
};

const runtimes = {
  ioarrhost: runtime,
  ioarriot: { ...runtime, key: "ioarriot" },
  ioarrdata: { ...runtime, key: "ioarrdata" },
} satisfies Record<ModuleKey, ModuleRuntimeConfig>;

describe("ServiceConnections", () => {
  it("shows protected probes without counting them as healthy", () => {
    const connection: ModuleConnection = {
      moduleKey: "ioarrhost",
      status: "protected",
      checkedAt: "2026-07-18T12:00:00.000Z",
      probes: [
        {
          id: "gateway",
          label: "Gateway API",
          url: "/ioarrhost/api/gateway/health/",
          status: "protected",
          httpStatus: 401,
          detail: "HTTP 401",
          checkedAt: "2026-07-18T12:00:00.000Z",
        },
      ],
    };

    render(
      <I18nProvider>
        <ServiceConnections
          activeKey="ioarrhost"
          connections={{ ioarrhost: connection }}
          isRefreshing={false}
          modules={modules}
          onRefresh={vi.fn()}
          onSelectModule={vi.fn()}
          runtimes={runtimes}
        />
      </I18nProvider>,
    );

    expect(screen.getByText(/0\/1 healthy probes/)).toBeInTheDocument();
    expect(screen.getAllByText("Access protected")).toHaveLength(2);
    expect(screen.queryByText("Online")).not.toBeInTheDocument();
  });
});
