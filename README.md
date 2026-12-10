# Analisador e Validador de Dados Financeiros (CSV)

Script em Python desenvolvido para leitura, sanitização e análise de lançamentos financeiros a partir de arquivos `.csv`, separando registros válidos de inconsistências de preenchimento.

## 🎯 Objetivos Técnicos Demonstrados
- **Lógica de Validação:** Tratamento de campos vazios, conversão de tipos e validação de regras de negócio.
- **Tratamento de Exceções:** Uso de blocos `try/except` para evitar falhas por entradas mal formatadas.
- **Modularização:** Separação clara de responsabilidades entre leitura/validação, cálculo e exibição de relatório.
- **Zero Dependências Externas:** Implementado utilizando apenas a biblioteca padrão do Python (`csv` e `os`).

## ▶️ Como Executar

1. Clone o repositório:
```bash
git clone [https://github.com/Rodrigo-Valerio/analisador-financeiro-csv.git](https://github.com/Rodrigo-Valerio/analisador-financeiro-csv.git)
cd analisador-financeiro-csv
