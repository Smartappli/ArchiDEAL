# Use the operator console

[IoARR](README.md) · [Français](../fr/06-interface.md) · **English** · [Deutsch](../de/06-interface.md) · [Nederlands](../nl/06-interface.md) · [Español](../es/06-interface.md) · [Português](../pt/06-interface.md)

Open the home page in environment A and choose a module in the sidebar. To share the exact screen with a colleague, keep the same site address and replace the part after `#` with the route you need.

| Local address | Try this |
| --- | --- |
| `/#/modules/ioarriot/devices` | Find a device by ID and compare its revision. |
| `/#/modules/ioarrhost/deployments` | Compare requested version with observed state. |
| `/#/modules/ioarrdata/datasets` | Locate the catalogue and check account access. |

## Two-tab exercise

1. Register a test station in IoARRIoT. Open its record in two tabs. Change and save its status in the first tab.

2. In the second tab try changing the name without reloading. If the revision is stale, compare the conflict with the API tutorial. Reload before confirming retirement of this test station only.

## Interpret IoARRHost

Publishing version metadata creates an immutable reference. Deployment is a separate asynchronous operation that needs a configured runtime. Wait for the final state and compare desired and observed values. Logs are bounded snapshots. Configuration accepts logical secret references. Keep secret values out of the browser.

[Register a device without losing an edit](11-registry.md) · [Access, routes and isolation](03-access.md)

---

← [Prepare a release decision](05-production.md) · [IoARR](README.md) · [First local session](10-start.md) →
