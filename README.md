# UNIFACISA — TCC Hipertensão

Reprodução experimental do trabalho **Aplicando Modelos de Aprendizagem de Máquina para Prever Hipertensão Arterial: Uma Análise Comparativa**, defendido em 07/12/2020, em Campina Grande — PB.

## Objetivos

- Organizar e auditar os arquivos originais.
- Identificar, a partir do TCC, a base de dados e o atributo-alvo efetivamente utilizados.
- Recuperar o ambiente WEKA/Java e os parâmetros dos experimentos históricos.
- Reproduzir os quatro classificadores citados no trabalho: Redes Bayesianas, LogitBoost, Multilayer Perceptron (MLP) e J48.
- Comparar os resultados reproduzidos com as métricas documentadas no TCC.

## Estrutura do projeto

- `data/raw/`: arquivos originais, preservados sem alteração.
- `data/processed/`: cópias e dados derivados, com transformações documentadas.
- `src/`: scripts de auditoria, preparação, modelos e avaliação.
- `notebooks/`: análise exploratória e experimentos interativos.
- `results/tables/`: inventários e métricas em tabelas.
- `results/figures/`: gráficos gerados durante a análise.
- `results/historical/`: resultados históricos transcritos do TCC.
- `docs/`: documentação metodológica e referência ao trabalho original.
- `tests/`: testes automatizados.

## Ambiente

Recomenda-se Python 3.10 ou superior. Na raiz do repositório, crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

As dependências específicas de modelagem serão fixadas depois da confirmação do ambiente histórico e da estratégia de reprodução.

## Auditoria inicial

Para gerar o inventário dos arquivos existentes em `data/raw/`:

```bash
python src/audit_inventory.py
```

O resultado será salvo em `results/tables/inventario_arquivos.csv`.

Há também um script de auditoria de conteúdo:

```bash
python src/audit_data.py
```

Esse script examina arquivos tabulares e ARFF e gera `results/tables/data_inventory.csv`.

## Preparação de dados

O script de preparação exige que o atributo-alvo seja informado explicitamente. Exemplo de uso, somente depois de confirmar a coluna correta no TCC:

```bash
python src/preprocessing/prepare_data.py --input data/raw/arquivo.csv --target NOME_EXATO_DA_CLASSE
```

O script inspeciona dimensões, colunas, distribuição da classe e valores ausentes. Não escolhe automaticamente a variável-alvo.

## Avaliação

O módulo `src/evaluation/evaluate_models.py` disponibiliza funções para calcular acurácia, precisão, recall/sensibilidade, F1 e matriz de confusão a partir de rótulos reais e preditos. Ele não treina modelos.

## Atenção metodológica

Os arquivos disponíveis precisam ser verificados antes de qualquer treinamento. Cleveland Heart Disease é uma base relacionada a doença cardíaca; no Framingham, `prevalentHyp` representa hipertensão prevalente, enquanto `TenYearCHD` representa doença coronariana em dez anos. Esses alvos não são intercambiáveis.

**Não interpretar resultados de classificação de doença cardíaca como previsão de hipertensão.** A variável-alvo, a base e o protocolo experimental devem ser confirmados no TCC original antes da implementação dos modelos.

## Estado atual

Etapa de estruturação, auditoria e análise exploratória. Os quatro modelos ainda não foram reproduzidos nesta versão do projeto. Os arquivos de implementação dos modelos permanecem pendentes de definição dos parâmetros históricos e da confirmação dos dados.

## Contexto acadêmico

UNIFACISA · Bacharelado em Sistemas de Informação · Defesa em 7 de dezembro de 2020 · Campina Grande, Paraíba, Brasil.

Uso acadêmico e experimental. Os modelos não constituem ferramentas clínicas validadas. As licenças e condições de redistribuição dos conjuntos de dados devem ser verificadas antes de sua publicação.
