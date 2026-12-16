# Usar la consola del operador

[IoARR](README.md) · [Français](../fr/06-interface.md) · [English](../en/06-interface.md) · [Deutsch](../de/06-interface.md) · [Nederlands](../nl/06-interface.md) · **Español** · [Português](../pt/06-interface.md)

Abre la página de inicio del entorno A y elige un módulo en la barra lateral. Para que otra persona vea la misma pantalla, conserva la dirección del sitio y cambia la parte que sigue a `#` por la ruta que necesitas.

| Dirección local | Acción |
| --- | --- |
| `/#/modules/ioarriot/devices` | Busca el dispositivo por ID y compara la revisión. |
| `/#/modules/ioarrhost/deployments` | Compara la versión solicitada y el estado observado. |
| `/#/modules/ioarrdata/datasets` | Localiza el catálogo y comprueba el acceso de la cuenta. |

## Prueba con dos pestañas

1. Registra una estación ficticia en IoARRIoT. Abre la ficha en dos pestañas. Cambia y guarda el estado en la primera.

2. En la segunda pestaña cambia el nombre sin recargar. Si la revisión está obsoleta compara el conflicto con el tutorial de API. Recarga antes de confirmar la retirada de esa estación.

## Interpretar IoARRHost

Publicar metadatos de versión crea una referencia inmutable. El despliegue es una operación asíncrona aparte y necesita un entorno configurado. Espera al estado final y compara objetivo y resultado. Los registros son extractos acotados. Usa referencias lógicas a secretos y mantén los valores fuera del navegador.

[Registrar un dispositivo sin perder cambios](11-registry.md) · [Acceso, rutas y aislamiento](03-access.md)

---

← [Preparar una decisión de puesta en servicio](05-production.md) · [IoARR](README.md) · [Primera sesión local](10-start.md) →
