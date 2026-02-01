# 📦 Sistema de Conciliação de Estoque

Sistema automatizado para conciliação entre estoque sistêmico (ERP) e inventário físico, com geração de relatórios e cálculo de indicadores de acuracidade.

## 🎯 Sobre o Projeto

Este projeto foi desenvolvido para automatizar o processo de conciliação de estoques, identificando divergências entre o que está registrado no sistema e o que foi contado fisicamente. A solução processa dados de diferentes fontes, valida informações, identifica inconsistências e gera relatórios detalhados para análise.

### ✨ Funcionalidades Principais

- **Carregamento e Padronização de Dados**: Importa e normaliza dados de estoque sistêmico e inventário físico
- **Validação de Dados**: Valida informações críticas antes do processamento
- **Conciliação Automatizada**: Compara estoques e identifica divergências automaticamente
- **Classificação Inteligente**: Categoriza produtos em:
  - ✅ **OK**: Quantidades coincidem
  - ⚠️ **DIVERGÊNCIA**: Diferenças entre sistema e físico
  - 📝 **NÃO CADASTRADO**: Produto físico não existe no sistema
  - 🔍 **NÃO CONTADO**: Produto no sistema não foi contado fisicamente
- **Cálculo de Indicadores**: Gera métricas de acuracidade de estoque
- **Geração de Relatórios**: Exporta resultados em Excel com múltiplas visões

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+**
- **Pandas**: Manipulação e análise de dados
- **OpenPyXL**: Geração de relatórios em Excel
- **UV**: Gerenciamento de dependências (moderno e rápido)

## 📁 Estrutura do Projeto

```
projeto-2/
│
├── src/
│   ├── carregar_dados.py      # Carregamento e padronização de dados
│   ├── tratamento_dados.py    # Validação e limpeza de dados
│   ├── conciliacao.py         # Lógica de conciliação de estoques
│   ├── indicadores.py         # Cálculo de métricas de acuracidade
│   └── relatorios.py          # Geração de relatórios em Excel
│
├── data/
│   ├── bruto/                 # Dados de entrada (CSV)
│  
│
├── reports/                   # Relatórios gerados (Excel)
│
├── main.py                    # Script principal
├── pyproject.toml            # Configuração do projeto
└── README.md                 # Documentação
```

## 🚀 Como Usar

### Pré-requisitos

- Python 3.10 ou superior
- UV (gerenciador de pacotes) - [Instalação](https://github.com/astral-sh/uv)

### Instalação

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd projeto-2
```

2. Instale as dependências:
```bash
uv sync
```

### Execução

1. Prepare seus arquivos CSV na pasta `data/bruto/`:
   - `estoque_sistemico.csv`: Estoque registrado no sistema
   - `inventario_fisico.csv`: Inventário físico realizado

2. Execute o script principal:
```bash
uv run main.py
```

3. Os relatórios serão gerados automaticamente na pasta `reports/`:
   - `conciliacao_completa_YYYY-MM-DD.xlsx`: Base completa conciliada
   - `divergencias_YYYY-MM-DD.xlsx`: Apenas itens com divergências
   - `indicadores_acuracidade_YYYY-MM-DD.xlsx`: Métricas de acuracidade

## 📊 Formato dos Dados de Entrada

### Estoque Sistêmico (`estoque_sistemico.csv`)
```csv
codigo_produto,quantidade_sistema
PROD001,150
PROD002,200
```

### Inventário Físico (`inventario_fisico.csv`)
```csv
codigo_produto,quantidade_fisica
PROD001,145
PROD002,200
```

## 📈 Exemplo de Saída

O sistema gera três tipos de relatórios:

1. **Conciliação Completa**: Todos os produtos com suas quantidades e status
2. **Divergências**: Apenas produtos com problemas identificados
3. **Indicadores**: Métricas consolidadas de acuracidade

### Indicadores Calculados

- Total de SKUs
- SKUs OK (sem divergências)
- SKUs com divergências
- SKUs não cadastrados
- SKUs não contados
- **Acuracidade percentual** (principal métrica)

## 💡 Destaques Técnicos

- ✅ **Código modular**: Separação clara de responsabilidades
- ✅ **Tratamento de erros**: Validação robusta de dados
- ✅ **Documentação**: Funções bem documentadas
- ✅ **Padronização**: Normalização automática de dados
- ✅ **Relatórios automatizados**: Geração com timestamp para rastreabilidade

## 🔄 Fluxo de Processamento

```
Dados Brutos (CSV)
    ↓
Carregamento e Padronização
    ↓
Validação e Limpeza
    ↓
Conciliação de Estoques
    ↓
Cálculo de Indicadores
    ↓
Geração de Relatórios (Excel)
```

## 📝 Notas

- Os arquivos CSV devem estar na pasta `data/bruto/`
- Os relatórios são gerados com data de execução no nome do arquivo
- O sistema trata automaticamente valores nulos e duplicidades

## 👨‍💻 Autor

Desenvolvido como projeto para portfólio, demonstrando habilidades em:
- Análise de dados com Python
- Processamento ETL (Extract, Transform, Load)
- Geração de relatórios automatizados
- Boas práticas de programação Python

---


