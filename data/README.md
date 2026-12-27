# Dados

- `raw/`: cópias dos arquivos recebidos; nunca editar nem sobrescrever.
- `processed/`: derivados de `raw/`, sempre com transformação documentada.
- `processed/README.md`: regras e estado do tratamento.

## Auditoria

Execute na raiz do repositório:

```bash
python src/preprocessing/audit_datasets.py
```

Os relatórios de estrutura, ausências, distribuição das classes e hashes são gravados em `results/tables/`.

## Regra de integridade

Não imputar, excluir, normalizar, discretizar ou codificar atributos antes de documentar a justificativa metodológica e confirmar a base e o alvo do experimento histórico.
