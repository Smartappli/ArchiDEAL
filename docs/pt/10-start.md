# Primeira sessão local

[IoARR](README.md) · [Français](../fr/10-start.md) · [English](../en/10-start.md) · [Deutsch](../de/10-start.md) · [Nederlands](../nl/10-start.md) · [Español](../es/10-start.md) · **Português**

**A · 25 min** — No fim desta sessão, vai conseguir localizar uma medição pelo identificador. Inicie o Docker e trabalhe numa pasta privada. Na primeira execução, reserve algum tempo extra para descarregar as imagens.

## 1. Verifique as ferramentas

Utilize Bash, Python 3.12 ou posterior e Docker Compose v2 ou posterior. No Windows utilize um terminal Linux do WSL com acesso ao Docker. Os scripts de shell requerem finais de linha LF.

```bash
git --version
docker version
docker compose version
python --version
openssl version
make --version
```

Se já tiver o repositório, vá para a raiz e ignore a clonagem. Registe o identificador do commit.

```bash
git clone https://github.com/Smartappli/IoARR.git
cd IoARR
git rev-parse --short HEAD
```

Crie um ambiente virtual para o validador. Se necessário, utilize `python3` no primeiro comando.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install PyYAML
python -c 'import yaml; print(yaml.__version__)'
```

## 2. Inicie os serviços

`bootstrap` gera segredos com OpenSSL e recusa substituir o `.env`. Reveja qualquer ficheiro existente antes de o carregar no Bash. Mantenha-o fora do Git. Se a porta 8080 estiver ocupada, altere `IOARR_HTTP_PORT` antes de `make up`.

```bash
test -f .env || make bootstrap
make config
make validate
make up
make ps
```

## 3. Confirme o resultado

```bash
set -a
source .env
set +a
base="http://127.0.0.1:${IOARR_HTTP_PORT}"
python scripts/check-architecture.py --health-only
curl -fsS "$base/ioarriot/healthz"
```

Abra `http://127.0.0.1:8080/` com a porta escolhida. Recarregue com o painel Rede aberto. Os pedidos aos módulos devem manter a mesma origem. Ver a página ainda não prova que as medições chegam.

```bash
make smoke
```

Aguarde `IoARR end-to-end smoke test passed`. Guarde o identificador `ioarr-smoke-…`. Em caso de erro registe a primeira etapa que falhou e as últimas linhas do serviço afetado.

```bash
docker compose ps --all
docker compose logs --tail 60 apisix apisix-bootstrap
docker compose logs --tail 60 mqtt-kafka-bridge
```

Mantenha o ambiente ativo para as duas lições seguintes. No fim, este comando conserva os volumes.

```bash
make down
```

[Registar um dispositivo sem perder alterações](11-registry.md) · [Publicar uma posição e uma temperatura](12-events.md) · [Diagnóstico por sintoma](42-troubleshooting.md)

---

← [Utilizar a consola de operação](06-interface.md) · [IoARR](README.md) · [Registar um dispositivo sem perder alterações](11-registry.md) →
