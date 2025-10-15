# Peça o valor que o usuário deseja sacar.
#  O sistema só deve permitir saques múltiplos de 10. 
# Caso contrário, exiba “Valor inválido para saque.” 
# Se o valor for válido, exiba “Saque autorizado.”

valor = int(input("Digite o valor que almeja sacar: "))
if valor % 10 == 0:
    print("Autorizado.")
else:
    print("Inválido para saque.")