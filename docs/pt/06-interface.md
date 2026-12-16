# Utilizar a consola de operação

[ArchiDEAL](README.md) · [Français](../fr/06-interface.md) · [English](../en/06-interface.md) · [Deutsch](../de/06-interface.md) · [Nederlands](../nl/06-interface.md) · [Español](../es/06-interface.md) · **Português**

Após iniciar A, abra a página inicial e selecione um módulo na barra lateral. Altere apenas a parte após `#` para abrir diretamente uma área de trabalho.

| Endereço local | Ação |
| --- | --- |
| `/#/modules/dealiot/devices` | Procure o dispositivo pelo ID e compare a revisão. |
| `/#/modules/dealhost/deployments` | Compare a versão pedida com o estado observado. |
| `/#/modules/dealdata/datasets` | Localize o catálogo e verifique o acesso da conta. |

## Exercício com dois separadores

1. Registe uma estação fictícia no DEALIoT. Abra a ficha em dois separadores. Altere e guarde o estado no primeiro.

2. No segundo separador altere o nome sem recarregar. Se a revisão estiver desatualizada compare o conflito com o tutorial da API. Recarregue antes de confirmar a retirada desta estação.

## Interpretar o DEALHost

A publicação dos metadados cria uma referência imutável. A implementação é uma operação assíncrona distinta e requer um ambiente configurado. Aguarde o estado final e compare o objetivo com o resultado. Os registos são excertos limitados. Use referências lógicas a segredos e mantenha os valores fora do navegador.

[Registar um dispositivo sem perder alterações](11-registry.md) · [Acesso, rotas e isolamento](03-access.md)

---

← [Preparar uma decisão de entrada em serviço](05-production.md) · [ArchiDEAL](README.md) · [Primeira sessão local](10-start.md) →
