# Dados processados

Esta pasta receberá apenas bases derivadas dos arquivos em `../raw/`.

## Estado atual

Ainda não há uma base pronta para treinamento. A auditoria identificou conjuntos com alvos diferentes:
- Cleveland: classe de doença cardíaca;
- Framingham ARFF (356 linhas): classe `doenca_cardiaca` e atributo `prevalentHyp`;
- Framingham CSV (4.238 linhas): contém `prevalentHyp` e `TenYearCHD`.

Não criar um arquivo tratado para modelagem até confirmar no TCC a base e a variável-alvo. A etapa atual produz relatórios de qualidade, sem modificar as observações originais.
