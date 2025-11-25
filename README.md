
# 🧮 Calculadora com PLY – Lexer & Parser em Python

## 📌 Sobre o Projeto

Esta é uma **calculadora completa via linha de comando**, desenvolvida utilizando **PLY (Python Lex-Yacc)** — uma implementação em Python das tradicionais ferramentas **lex** e **yacc** utilizadas na construção de compiladores.

O projeto demonstra conceitos reais de análise **léxica**, **sintática** e **interpretação** de expressões matemáticas, permitindo criar um mini-interpretador totalmente funcional.

----------

## ✨ Funcionalidades

-   ✔️ Suporte às operações: `+`, `-`, `*`, `/`, `^`
    
-   ✔️ Função `sqrt()` para cálculo de raiz
    
-   ✔️ Uso de variáveis com atribuição
    
-   ✔️ Suporte a parênteses
    
-   ✔️ Detecção de erros:
    
    -    Caracter inválido
        
    -   Divisão por zero
        
    -   Variável não definida
        
    -   Raiz de número negativo
        
    -   Limites numéricos (-1024 a 1024)
        
-   ✔️ Avaliação em tempo real
    
-   ✔️ Loop interativo estilo terminal
    

----------

## 🧠 Conceitos Envolvidos

### 🔹 **1. Análise Léxica (Lexer)**

Responsável por transformar o texto digitado em **tokens** usando expressões regulares.  
Exemplos:

-   `NUMERO`
    
-   `VARIAVEL`
    
-   `MAIS`, `MENOS`, `DIVIDIR`, `VEZES`
    
-   `POTENCIA`
    
-   `RAIZ`
    

Também realiza validações como:

-   limite numérico
    
-   caracteres inválidos
    

----------

### 🔹 **2. Análise Sintática (Parser)**

Define a gramática da linguagem da calculadora, incluindo:

-   Precedência de operações
    
-   Regras para expressões, termos e fatores
    
-   Atribuições de variáveis
    
-   Execução das operações durante o parsing
    

----------

### 🔹 **3. Execução / Interpretação**

Após analisar a expressão, o parser **calcula o valor final** respeitando:

-   ordem das operações
    
-   regras definidas
    
-   limites de valores
    

Exemplo real:

`calcular > x = 10 calcular > sqrt(x * 9)`
`Resultado: 9.4868...` 

----------

## 🚀 Como Executar

### **1. Instale dependências**

`pip install ply` 

### **2. Execute o arquivo**

`python calculadora.py` 

### **3. Use a calculadora interativa**

`calcular > x = 25 calcular > sqrt(x) + 5` 
`Resultado: 10` 

----------

## 💡 Exemplos de Uso

`calcular > 3 + 4 * 2` 
`Resultado: 11` 

`calcular > y = (4 - 6) ^  5 `
`Resultado: -32` 

`calcular > sqrt(16)`
`Resultado: 4` 

`calcular > z = y * 2 `
`Resultado: -64` 


## 🛠 Tecnologias Utilizadas

-   **Python 3**
    
-   **PLY (Lex & Yacc)**
    
-   Expressões regulares
    
-   Estrutura de interpretador simples
    
-   CLI
