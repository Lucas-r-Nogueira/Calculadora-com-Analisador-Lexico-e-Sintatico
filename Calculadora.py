import ply.lex as lex
import ply.yacc as yacc
import math

# Analisador Léxico

# Lista de Tokens
tokens = [
    'NUMERO', # números
    'MAIS', # +
    'MENOS', # -
    'VEZES', # *
    'DIVIDIR', # /
    'IGUAL', # =
    'POTENCIA', # **
    'RAIZ', # **
    'LPARENTESES', # (
    'RPARENTESES', # )
    'VARIAVEL',  # Letras
]

# Regras
t_MAIS = r'\+'
t_MENOS = r'\-'
t_POTENCIA = r'\^'
t_VEZES = r'\*'
t_DIVIDIR = r'\/'
t_IGUAL = r'\='
t_LPARENTESES = r'\('
t_RPARENTESES = r'\)'


# Ignora espaço e tabulação
t_ignore = ' \t'

reserved = {
    'sqrt' : 'RAIZ',
}

# Verificação de numero
def t_NUMERO(t):
    r'\d+(\.\d+)?'
    valor = float(t.value)

    if valor < -1023 or valor > 1023:     # Verificação de se ele é maior que 1023 ou menor que -1023
        print(f"Erro: Número '{t.value}' fora do intervalo de [-1023, 1023].")
        t.value = 0  
    else:
        t.value = valor

    # Retorna o token válido
    return t

# Verificação de variável
def t_VARIAVEL(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*' # Tem que iniciar ou com letra ou _
    t.type = reserved.get(t.value, 'VARIAVEL') # Se pertence as reserveds
    return t

# Conta a quantidade de linhas
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# Se não reconhecer nenhuma regra, ele irá chamar a função t_error como padrão
erro_lexico = False
def t_error(t):
  global erro_lexico
  erro_lexico = True
  print("Erro: Caracter inválido '%s'" % t.value[0])
  t.lexer.skip(1)

lexer = lex.lex()

# Analisador Sintático

variaveis = {}

#  Regras

def p_statement_expr(p):
    'statement : expressao'
    print("Resultado:", p[1])

def p_statement_var(p):
    'statement : var_assign'
    pass

def p_var_assign(p):
    'var_assign : VARIAVEL IGUAL expressao'
    variaveis[p[1]] = p[3]
    p[0] = None

# Função para ver se o resultado é maior que 1023 e menor que -1023
def checar_limite_resultado(valor):
    if valor < -1024:
        print("Erro: Número menor que -1024")
    elif valor > 1024:
        print("Erro: Número maior que 1024")
    else:
        return valor
# Expressão -> soma e subtração
def p_expressao(p):
    '''
    expressao : expressao MAIS termo
              | expressao MENOS termo
              | termo
    '''
    if len(p) == 4:
        p[0] = p[1] + p[3] if p[2] == '+' else p[1] - p[3]
        p[0] = checar_limite_resultado(p[0])
    else:
        p[0] = p[1]

# Termo -> Multiplicação e divisão
def p_termo(p):
    '''
    termo : termo VEZES fator
          | termo DIVIDIR fator
          | fator
    '''
    if len(p) == 4:
        if p[2] == '*':
            p[0] = p[1] * p[3]
        else:
            if p[3] == 0:
                print("Cálculo não possível (divisão por zero)")
                p[0] = 0
            else:
                p[0] = p[1] / p[3]
        p[0] = checar_limite_resultado(p[0])
    else:
        p[0] = p[1]    

#  Fator -> números,variáveis, parênteses, raiz, potência...
def p_fator(p):
    '''
    fator : NUMERO
          | VARIAVEL
          | LPARENTESES expressao RPARENTESES
          | MENOS fator
          | RAIZ LPARENTESES expressao RPARENTESES
          | fator POTENCIA fator
    '''
    if len(p) == 2:
        if isinstance(p[1], str): # Verifica se é uma variável
            if p[1] in variaveis:
                p[0] = variaveis[p[1]] # Insere no Json de variáveis
            else:
                print(f"Variável '{p[1]}' não definida")
                p[0] = 0
        else:
            p[0] = p[1]
    elif len(p) == 3:
        p[0] = - p[2]
    elif len(p) == 4:
        if p[1] == '(':
            p[0] = p[2]
        else:
            p[0] = checar_limite_resultado(p[1] ** p[3])
    elif len(p) == 5:
        if p[4] == ')':
            if p[3] < 0:
                print(f"Raiz de número negativo ({p[3]})")
                p[0] = 0
            else:
                p[0] = checar_limite_resultado(math.sqrt(p[3]))

def p_error(p):
    if p:
        print(f"Símbolo inesperado '{p.value}'")
        parser.errok()  # evita repetição de erros
    else:
        print("Erro de sintaxe no final da entrada")


# Construir o parser 
parser = yacc.yacc(debug=False, write_tables=False)
 
# Para executar
while True: 
    try: 
        s = input('calcular > ') 
    except EOFError: 
        break 
    if not s: 
        continue 
    erro_lexico = False 
    
    parser.parse(s, lexer=lexer, debug=False) 
    if erro_lexico: 
        break