# Clima CLI

> 🟢 Júnior — Previsão do tempo de 5 dias via Open-Meteo (sem API key)

## Diagrama

```mermaid
flowchart TD
    A([Usuário]) --> B[Inserir cidade]
    B --> C[GET Geocoding API]
    C --> D{Encontrou?}
    D -->|Não| E[Erro] --> A
    D -->|Sim| F[GET Open-Meteo Forecast]
    F --> G[Exibir clima atual]
    G --> H[Exibir previsão 5 dias]
```

## Tecnologias

- Python 3.11+
- requests
- Open-Meteo API (gratuita, sem key)

## Como usar

```bash
pip install -r requirements.txt
python main.py
```

## Estrutura

```
clima-cli-py/
├── main.py
└── requirements.txt
```
