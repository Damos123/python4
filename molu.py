# Receba um número inteiro positivo na entrada e imprima os 
# n primeiros números ímpares naturais. Para a saída, utilize a função print().

n = int(input("Digite um número inteiro positivo: "))

impares = [str(2 * i + 1) for i in range(n)]

print("\n".join(impares))