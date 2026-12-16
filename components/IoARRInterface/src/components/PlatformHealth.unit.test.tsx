import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";
import { I18nProvider } from "../i18n/I18nProvider";
import type { IoARRModule, ModuleConnection } from "../types";
import { PlatformHealth } from "./PlatformHealth";

const modules: IoARRModule[] = [
  {
    key: "ioarrhost",
    name: "IoARRHost",
    shortName: "Host",
    summary: "",
    owner: "Platform",
    accent: "#000",
    status: "online",
    endpointLabel: "Gateway",
    capabilities: [],
    integrations: [],
    metrics: [],
  },
  {
    key: "ioarriot",
    name: "IoARRIoT",
    shortName: "IoT",
    summary: "",
    owner: "Platform",
    accent: "#000",
    status: "online",
    endpointLabel: "Telemetry",
    capabilities: [],
    integrations: [],
    metrics: [],
  },
];

const onlineConnection: ModuleConnection = {
  moduleKey: "ioarrhost",
  status: "online",
  checkedAt: "2026-07-18T12:00:00.000Z",
  probes: [],
};

function renderHealth(connections: Partial<Record<IoARRModule["key"], ModuleConnection>>, onRefresh = vi.fn()) {
  render(
    <I18nProvider>
      <PlatformHealth connections={connections} isRefreshing={false} modules={modules} onRefresh={onRefresh} />
    </I18nProvider>,
  );

  return onRefresh;
}

describe("PlatformHealth", () => {
  it("uses a pending state until every module has been checked", () => {
    renderHealth({ ioarrhost: onlineConnection });

    expect(screen.getByText("Connecting to module APIs…")).toBeInTheDocument();
    expect(screen.getByText("Checking")).toBeInTheDocument();
    expect(screen.getByText("1/2")).toBeInTheDocument();
  });

  it("reports a healthy platform and refreshes its live probes", async () => {
    const user = userEvent.setup();
    const onRefresh = renderHealth({ ioarrhost: onlineConnection, ioarriot: onlineConnection });

    expect(screen.getByRole("heading", { name: "All connected modules are operational." })).toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: "Refresh" }));

    expect(onRefresh).toHaveBeenCalledOnce();
  });

  it("does not count authentication-protected modules as operational", () => {
    const protectedConnection: ModuleConnection = {
      ...onlineConnection,
      status: "protected",
      probes: [
        {
          id: "gateway",
          label: "Gateway",
          url: "/gateway/health",
          status: "protected",
          httpStatus: 401,
          detail: "HTTP 401",
          checkedAt: onlineConnection.checkedAt,
        },
      ],
    };

    renderHealth({ ioarrhost: protectedConnection, ioarriot: protectedConnection });

    expect(
      screen.getByRole("heading", {
        name: "Health could not be validated: every module API requires authentication.",
      }),
    ).toBeInTheDocument();
    expect(screen.queryByText("All connected modules are operational.")).not.toBeInTheDocument();
    expect(screen.getByText("0/2")).toBeInTheDocument();
    expect(screen.getByText("Access protected")).toBeInTheDocument();
  });

  it("keeps rendering when an API returns an invalid check timestamp", () => {
    renderHealth({ ioarrhost: { ...onlineConnection, checkedAt: "not-a-date" } });

    expect(screen.getByText("First check in progress")).toBeInTheDocument();
  });
});
