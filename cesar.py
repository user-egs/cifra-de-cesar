import unicodedata
resultado = ""
banner = r"""

      _____        ______            ______         ____        _____
  ___|\    \   ___|\     \       ___|\     \   ____|\   \   ___|\    \
 /    /\    \ |     \     \     |    |\     \ /    /\    \ |    |\    \
|    |  |    ||     ,_____/|    |    |/____/||    |  |    ||    | |    |
|    |  |____||     \--'\_|/ ___|    \|   | ||    |__|    ||    |/____/
|    |   ____ |     /___/|  |    \    \___|/ |    .--.    ||    |\    \
|    |  |    ||     \____|\ |    |\     \    |    |  |    ||    | |    |
|\ ___\/    /||____ '     /||\ ___\|_____|   |____|  |____||____| |____|
| |   /____/ ||    /_____/ || |    |     |   |    |  |    ||    | |    |
 \|___|    | /|____|     | / \|____|_____|   |____|  |____||____| |____|
   \( |____|/   \( |_____|/     \(    )/       \(      )/    \(     )/
    '   )/       '    )/         '    '         '      '      '     '
        '             '
"""
print(banner)
print("Cifra de César para criptografar e descriptografar")

# Texto que vai ser criptografado
user_txt = input("Digite o texto que quer usar na cifra de César: ")
# Quantas casas ele vai pular!
while True:
    try:
        rot = int(input("Quantas casas quer pular? "))
        break
    except ValueError:
        print("Resposta inválida!")
# Ele vai perguntar para você qual é qual e a forma que voce quer criptografar, se e para frente ou para tras!
gir = input("Você quer que gire para \"Frente\" ou para \"Trás\"? ")
gir = unicodedata.normalize('NFD', gir.lower())
gir = ''.join(c for c in gir if unicodedata.category(c) != 'Mn')
while gir != "frente" and gir != "tras":
    print("Resposta inválida!")
    gir = input('Você quer que gire para "Frente" ou para "Trás"? ')
    gir = unicodedata.normalize('NFD', gir.lower())
    gir = ''.join(c for c in gir if unicodedata.category(c) != 'Mn')

# Vamos para o script de cesar!
if gir == 'tras':
# Para ele contar para "atras" temos que fazer o valor de rotacao ficar negativo
    rot = -rot
# Nos definimos a variavel {c} para percorrer pelo {user_txt}
for c in user_txt:
# Esse if é para que, se o usuario usar os caracteres , maiúsculos ele continua dessa forma
    if "A" <= c <= "Z":
# A variavel {p} vai trasforma o valor de {c} em um numero Unicode!. Agora comeca a cifra de cesar ja que conseguimos a posicao do alfabeto
        p = ord(c) - ord("A")
# Aqui e basico ele vai pegar a posicao do numero e somar com a rotacao que o usuario escolheu, depois da soma ele vai ter uma nova posicao no alfabeto, entao pegamos o resto da divisão pelo quantos caracteres tem no alfabeto para achar o novo caractere!
        nova = (p + rot) % 26
# Aqui ele vai transforma a posição no alfabeto pelo caractere
        letra = chr(nova + ord("A"))
# E esse caractere vai ser salvo na variavel {resultado}
        resultado += letra
# Esse elif é para que, se o usuario usar os caracteres ,minúsculos ele continua dessa forma
    elif "a" <= c <= "z":
        p = ord(c) - ord("a")
        nova = (p + rot) % 26
        letra = chr(nova + ord("a"))
        resultado += letra
    else:
        resultado += c

print(resultado)
