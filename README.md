# Cifra de César

Programa de terminal em Python que criptografa e descriptografa textos com o número de casas e a direção que você escolher.

![Cifra de César rodando no terminal](cesar.png)

# Cifra de César

Programa de terminal em Python que criptografa e descriptografa textos usando a cifra de César.

## Como funciona

Cada letra é trocada por outra que está um número fixo de casas à frente ou atrás no alfabeto. Espaços, números e pontuação não mudam.

## Como rodar

É preciso ter o Python 3 instalado.

```
python cesar.py
```

## Exemplo

| Texto        | Casas | Direção | Resultado    |
| ------------ | ----- | ------- | ------------ |
| `Cesar, OK!` | 3     | Frente  | `Fhvdu, RN!` |
| `Fhvdu, RN!` | 3     | Trás    | `Cesar, OK!` |

## O que aprendi

- Converter letras em números com `ord()` e `chr()`
- Usar `%` para dar a volta no alfabeto
- Validar o que o usuário digita

## Limitação

Letras com acento e o "ç" não são criptografadas.
