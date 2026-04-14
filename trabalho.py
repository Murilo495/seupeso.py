
#Questão 1=
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

if nota1 == nota2 == nota3:
    print (" Todas as notas são iguais.")
elif nota1 == nota2 and nota1 > nota3:
    print (" As duas maiores notas são iguais.")
elif nota1 == nota3 and nota1 > nota2:
    print (" As duas maiores notas são iguais.")
elif nota2 == nota3 and nota2 > nota1: 
    print (" As duas maiores notas são iguais.")

#Questão 2=
saldo = float(input("Digite o saldo da conta: "))
saque = float(input("Digite o valor do saque: "))

if saque > 0:
   saldo =saldo - saque

   if saldo > 0:
       print ("positivo")
   elif saldo < 0:
       print ("negativo (Entrou no cheque especial)")
   else:
       print ("zero")
else:
   print ("Erro: O valor do saque deve ser maior que zero")

#Questão 3=
print (" Rede social do bem ")
perfil = input("Digite o perfil do usuário: ")
if perfil == "A":
    print ("Bem-vindo, admin! Você tem acesso total ao sistema.")
elif perfil == "M":
    print ("Bem-vindo, moderador! Você pode gerenciar conteúdo e usuários.")
elif perfil == "U":
    print ("Bem-vindo, usuário! Você pode acessar o conteúdo e interagir com outros usuários.")
else:
    print ("Perfil invalido")

