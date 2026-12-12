texto = "Python3"
numero_decimal = 10.0

# --- Métodos de string (str) ---
print(texto.isalnum())  # True se tiver apenas letras e/ou números (sem espaços ou símbolos)
print(texto.isalpha())  # True se tiver apenas letras do alfabeto (sem números ou espaços)
print(texto.isascii())  # True se todos os caracteres forem da tabela ASCII padrão
print(texto.isdigit())  # True se todos os caracteres forem dígitos (inclui sobrescritos como "²")
print(texto.islower())  # True se todas as letras estiverem em minúsculas
print(texto.isnumeric())  # True se representar um valor numérico (inclui frações, algarismos romanos, etc.)
print(texto.isspace())  # True se contiver apenas espaços em branco (espaço, tab, quebra de linha)
print(texto.istitle())  # True se cada palavra começar com letra maiúscula (ex.: "Olá Mundo")
print(texto.isupper())  # True se todas as letras estiverem em maiúsculas

# --- Método de float ---
print(numero_decimal.is_integer())  # True se o float tiver valor inteiro (ex.: 5.0 -> True, 5.5 -> False)