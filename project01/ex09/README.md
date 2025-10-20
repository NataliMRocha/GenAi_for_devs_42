# Exercícios Python - Lista de Implementações

Este repositório contém implementações de exercícios básicos de Python, abordando conceitos fundamentais da linguagem.

## Índice

- [Exercício 01 - Variáveis](#exercício-01---variáveis)
- [Exercício 02 - Valores Booleanos](#exercício-02---valores-booleanos)
- [Exercício 03 - Listas](#exercício-03---listas)
- [Exercício 04 - Dicionários](#exercício-04---dicionários)
- [Exercício 05 - Argumentos de Linha de Comando](#exercício-05---argumentos-de-linha-de-comando)
- [Exercício 06 - Minha Primeira Função](#exercício-06---minha-primeira-função)
- [Exercício 07 - Ambiente Virtual](#exercício-07---ambiente-virtual)
- [Exercício 08 - API Requests](#exercício-08---api-requests)

---

## Exercício 01 - Variáveis

**Pasta:** `ex01/`  
**Arquivo:** `name.py`  
**Bibliotecas autorizadas:** Biblioteca padrão

### Descrição

Implementação básica de variáveis em Python. O script demonstra:

1. Criação e inicialização de variáveis do tipo string
2. Atribuição de valores às variáveis `first_name` e `last_name`
3. Exibição dos valores na saída padrão usando a função `print()`

### Objetivo

- Definir uma variável `first_name` com o primeiro nome
- Definir uma variável `last_name` com o último nome
- Exibir ambas as variáveis no terminal, seguidas por quebra de linha

### Exemplo de uso

```bash
python3 ex01/name.py
```

### Saída esperada

```
Ford Prefect
```

---

## Exercício 02 - Valores Booleanos

**Pasta:** `ex02/`  
**Arquivo:** `boolean.py`  
**Bibliotecas autorizadas:** Biblioteca padrão

### Descrição

Implementação de operadores de comparação em Python. O script demonstra:

1. Utilização de duas variáveis numéricas (`a` e `b`)
2. Aplicação de operadores de comparação:
   - `==` (igualdade)
   - `>` (maior que)
   - `<` (menor que)
3. Exibição dos resultados booleanos das comparações

### Objetivo

- Criar duas variáveis `a` e `b` com valores numéricos
- Comparar se `a` é igual a `b`
- Comparar se `a` é maior que `b`
- Comparar se `a` é menor que `b`
- Exibir os resultados de cada comparação com mensagens descritivas

### Exemplo de uso

```bash
python3 ex02/boolean.py
```

### Saída esperada

```
É igual? False
É maior? True
É menor? False
```

---

## Exercício 03 - Listas

**Pasta:** `ex03/`  
**Arquivo:** `lists.py`  
**Bibliotecas autorizadas:** Biblioteca padrão

### Descrição

Implementação de iteração sobre listas em Python. O script demonstra:

1. Criação de uma lista com múltiplos elementos
2. Iteração sobre os elementos da lista usando loop `for`
3. Exibição de cada item da lista em uma linha separada

### Objetivo

- Criar uma lista `my_list` contendo vários itens
- Iterar sobre cada elemento da lista
- Imprimir cada item em uma linha separada

### Exemplo de uso

```bash
python3 ex03/lists.py
```

### Saída esperada

```
item1
item2
item3
item4
```

---

## Exercício 04 - Dicionários

**Pasta:** `ex04/`  
**Arquivo:** `dicts.py`  
**Bibliotecas autorizadas:** Biblioteca padrão

### Descrição

Implementação de iteração sobre dicionários em Python. O script demonstra:

1. Criação de um dicionário com pares chave-valor
2. Iteração sobre os itens do dicionário usando loop `for`
3. Exibição de cada par chave-valor em uma linha separada
4. Uso do método `.items()` para acessar chaves e valores simultaneamente

### Objetivo

- Criar um dicionário `my_dict` contendo pares chave-valor
- Iterar sobre cada item do dicionário
- Imprimir cada chave e seu valor correspondente, separados por espaço, em linhas separadas

### Exemplo de uso

```bash
python3 ex04/dicts.py
```

### Saída esperada

```
item1 1
item2 2
item3 3
item4 4
```

---

## Exercício 05 - Argumentos de Linha de Comando

**Pasta:** `ex05/`  
**Arquivo:** `arguments.py`  
**Bibliotecas autorizadas:** Biblioteca padrão

### Descrição

Implementação de captura e processamento de argumentos de linha de comando em Python. O script demonstra:

1. Importação do módulo `sys` da biblioteca padrão
2. Uso de `sys.argv` para acessar argumentos passados via linha de comando
3. Validação da existência de argumentos
4. Exibição do argumento fornecido pelo usuário

### Objetivo

- Receber uma string como argumento de linha de comando
- Verificar se um argumento foi fornecido (tratamento de caso sem argumentos)
- Imprimir o argumento na tela
- Utilizar `sys.argv` para acessar os argumentos

### Exemplo de uso

```bash
python3 ex05/arguments.py "42"
```

### Saída esperada

```
42
```

### Observações

- O programa deve tratar o caso em que nenhum argumento é fornecido
- `sys.argv[0]` contém o nome do script
- `sys.argv[1]` contém o primeiro argumento passado pelo usuário

---

## Exercício 06 - Minha Primeira Função

**Pasta:** `ex06/`  
**Arquivo:** `first_function.py`  
**Bibliotecas autorizadas:** Biblioteca padrão

### Descrição

Implementação de funções em Python com type hints e docstrings. O script demonstra:

1. Criação de uma função com type hints (`str` -> `None`)
2. Documentação da função usando docstring
3. Recebimento de parâmetro via argumento de linha de comando
4. Chamada da função com o argumento recebido
5. Tratamento de casos onde nenhum argumento é fornecido (valor padrão ou mensagem de erro)

### Objetivo

- Criar uma função `greeting(name: str) -> None`
- A função deve receber um nome e imprimir uma saudação
- Incluir docstring descritiva na função
- Chamar a função passando o primeiro argumento da linha de comando
- Tratar adequadamente o caso sem argumentos (valor padrão ou erro)

### Protótipo da Função

```python
def greeting(name: str) -> None:
    """
    receives a name and prints a greeting
    """
    # seu código aqui
```

### Exemplo de uso

```bash
python3 ex06/first_function.py 42
```

### Saída esperada

```
Hello 42
```

### Observações

- A função deve usar type hints para indicar o tipo do parâmetro e retorno
- O tratamento de casos sem argumentos pode ser feito com valor padrão (ex: "nobody") ou mensagem de erro

---

## Exercício 07 - Ambiente Virtual

**Pasta:** `ex07/`  
**Arquivo:** `greetings_from_the_farm.py`  
**Bibliotecas autorizadas:** Biblioteca padrão, cowsay

### Descrição

Implementação de ambiente virtual Python e uso de bibliotecas externas. O script demonstra:

1. Criação e ativação de um ambiente virtual Python
2. Instalação de pacotes externos usando `pip`
3. Importação e uso da biblioteca externa `cowsay`
4. Modificação da função `greeting` para utilizar `cowsay` ao invés de `print`
5. Gerenciamento de dependências de projeto

### Objetivo

- Criar e ativar um ambiente virtual Python
- Instalar a biblioteca `cowsay` usando pip
- Adaptar a função `greeting` do exercício anterior para usar `cowsay`
- Exibir saudações de forma divertida com ASCII art de uma vaca

### Configuração do Ambiente Virtual

```bash
# Criar o ambiente virtual
python3 -m venv virtual_env

# Ativar o ambiente virtual (Linux/Mac)
source virtual_env/bin/activate

# Ativar o ambiente virtual (Windows)
virtual_env\Scripts\activate.bat

# Instalar a biblioteca cowsay
(virtual_env) pip install cowsay
```

### Exemplo de uso

```bash
python3 ex07/greetings_from_the_farm.py Bob
```

### Saída esperada

```
  _____
| Hello Bob |
  =====
        \
         \
           ^__^
           (oo)\_______
           (__)\       )\/\
               ||----w |
               ||     ||
```

### Observações

- Ambientes virtuais isolam dependências entre projetos
- Evitam conflitos entre versões de bibliotecas
- A biblioteca `cowsay` fornece vários métodos para ASCII art (cow, tux, dragon, etc.)
- Lembre-se de ativar o ambiente virtual antes de executar o script

---

## Exercício 08 - API Requests

**Pasta:** `ex08/`  
**Arquivo:** `weather.py`  
**Bibliotecas autorizadas:** Biblioteca padrão, requests, httpx

### Descrição

Implementação de requisições HTTP para APIs externas. O script demonstra:

1. Uso da biblioteca `requests` para fazer requisições HTTP
2. Integração com APIs públicas (Open-Meteo)
3. Processamento de respostas JSON
4. Encadeamento de múltiplas requisições API:
   - Primeira requisição: obter latitude e longitude da cidade
   - Segunda requisição: obter temperatura com base nas coordenadas
5. Tratamento de erros em requisições HTTP
6. Formatação de saída com informações obtidas

### Objetivo

- Criar um programa que recebe o nome de uma cidade como argumento
- Fazer requisição ao endpoint de geocodificação para obter coordenadas
- Fazer requisição ao endpoint de previsão do tempo com as coordenadas
- Exibir a temperatura atual da cidade formatada adequadamente
- Tratar casos de erro (cidade não encontrada, erro de requisição, etc.)

### Endpoints Utilizados

**1. Geocoding API (obter coordenadas):**
```
https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1
```

**2. Weather Forecast API (obter temperatura):**
```
https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m
```

### Instalação de Dependências

```bash
# Ativar ambiente virtual (se necessário)
source virtual_env/bin/activate

# Instalar biblioteca requests
pip install requests
```

### Exemplo de uso

```bash
python3 ex08/weather.py "Glasgow"
```

### Saída esperada

```
Current temperature in Glasgow, United Kingdom is 17.6 °C
```

### Observações

- O programa deve validar se um argumento foi fornecido
- Tratamento de erros é importante (status code, resultados vazios)
- A API Open-Meteo é gratuita e não requer autenticação
- As respostas JSON devem ser parseadas adequadamente
- O programa deve extrair: nome da cidade, país e temperatura com unidade

---
