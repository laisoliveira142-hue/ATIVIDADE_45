# Controle de Temperatura de Servidores
# Leia 5 temperaturas e mostre a média delas.
# Use um laço para fazer as leituras e cálculos.
soma = 0
temperatura= []
for i in range(5):
    temperatura = float(input(f"Insira a temperatura {i+1}: "))
soma += temperatura
media = soma/ 5
print(f"A media das temperaturas é {media}")