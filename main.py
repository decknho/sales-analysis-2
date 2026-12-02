import pandas as pd

pd.set_option('display.max_columns', None)

data = pd.read_csv("data/sales.csv")


# Tratamento de colunas categóricas
# Tratamento da coluna Categoria_Produto
data['Categoria_Produto'] = data['Categoria_Produto'].str.strip().str.capitalize()
data['Categoria_Produto'] = data['Categoria_Produto'].replace({
    'Acessorios': 'Acessórios',
    'Vestuario': 'Vestuário'
})

# Tratamento da coluna Canal_Venda
data['Canal_Venda'] = data['Canal_Venda'].str.strip().str.capitalize()

# Tratamento da coluna Forma_Pagamento
data['Forma_Pagamento'] = data['Forma_Pagamento'].str.strip().str.capitalize()

# Tratamento de colunas numéricas
data = data[data['Quantidade'] != 0].copy()
data = data[data['Desconto_Percentual'] < 1].copy()

data['Valor_Bruto'] = data['Quantidade'] * data['Preco_Unitario']
data['Valor_Desconto'] = data['Valor_Bruto'] * data['Desconto_Percentual']
data['Valor_Total'] = data['Valor_Bruto'] - data['Valor_Desconto']
data['Lucro'] = data['Valor_Total'] - data['Custo_Produto']
data['Margem_Lucro'] = data['Lucro'] / data['Valor_Total']

# Salvando o DataFrame tratado em um novo arquivo CSV
# data.to_csv("data/sales_cleaned.csv", index=False)