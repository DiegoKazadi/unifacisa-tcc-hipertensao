# Auditoria e tratamento preliminar dos dados

## Objetivo desta etapa

Esta etapa identifica a estrutura, a completude e a distribuição das bases disponíveis. Os arquivos de `data/raw/` são imutáveis. Nenhuma imputação, normalização, remoção de observações ou codificação é aplicada automaticamente.

## Diagnóstico dos arquivos identificados

| Arquivo | Instâncias | Atributos | Observação |
|---|---:|---:|---|
| `cleveland/cleveland_doenca_cardiaca.arff` | 303 | 14 | Classe `Doenca_cardiaca`, valores positivo/negativo |
| `framingham/framingham_doenca_cardiaca.arff` | 356 | 16 | Inclui `prevalentHyp`; classe `doenca_cardiaca` |
| `framingham/framingham_heart_disease.csv` | 4.238 | 16 | Inclui `prevalentHyp` e `TenYearCHD`; sete colunas têm ausências |
| `other/dataset.arff` | 303 observações de dados após cabeçalho inconsistente | — | Arquivo mistura atributos de resultados WEKA e dados Cleveland; não usar como base de treinamento sem investigação |

No CSV Framingham, foram identificados valores ausentes em: `education` (105), `cigsPerDay` (29), `BPMeds` (53), `totChol` (50), `BMI` (19), `heartRate` (1) e `glucose` (388). A contagem de linhas não vazias é 4.238.

## Questão central: definição do alvo

Os arquivos Cleveland identificam explicitamente a classe como doença cardíaca. O ARFF Framingham de 356 instâncias também termina em `doenca_cardiaca`, embora contenha a variável `prevalentHyp`. O CSV Framingham maior contém `prevalentHyp` (hipertensão prevalente) e `TenYearCHD` (doença coronariana em dez anos).

Portanto:
- Cleveland não deve ser tratado como conjunto de hipertensão.
- `doenca_cardiaca` e `TenYearCHD` não são equivalentes a `prevalentHyp`.
- A presença de `prevalentHyp` como atributo no ARFF de 356 linhas não prova que ela tenha sido a classe usada no TCC.
- O CSV de 4.238 linhas pode servir a uma análise exploratória de hipertensão com `prevalentHyp` como alvo candidato, mas isso não demonstra que seja a base histórica usada no trabalho.

## Decisões de tratamento pendentes

Antes de gerar uma base final para modelagem, confirmar no TCC:
1. Qual arquivo/base foi efetivamente usado.
2. Qual atributo foi definido como classe.
3. Se houve seleção de atributos ou remoção de variáveis.
4. Como os valores ausentes foram tratados.
5. Se os atributos numéricos foram discretizados ou normalizados.
6. Como foram divididos treino/teste e/ou validação cruzada.

Depois da confirmação, o tratamento será implementado em etapas reproduzíveis, preservando uma cópia da base original e registrando cada transformação.

## Gerar os relatórios

Na raiz do projeto:

```bash
python src/preprocessing/audit_datasets.py
```

O script gera em `results/tables/`:
- `data_quality_summary.csv`: resumo por arquivo e hash SHA-256;
- `missing_values.csv`: quantidade e percentual de ausências por atributo;
- `class_distributions.csv`: distribuição dos atributos candidatos a classe;
- `data_quality_columns.json`: nomes dos atributos detectados.

O script usa apenas a biblioteca padrão do Python e não modifica dados brutos.
