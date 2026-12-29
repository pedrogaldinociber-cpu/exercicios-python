
km = float(input("Quantos km o carro percorreu? "))
dias = int(input("Quantos dias alugado? "))

k = km * 0.15
d = dias * 60

valor_total = k + d

print("Valor total: R$ {:.2f}".format(valor_total))

