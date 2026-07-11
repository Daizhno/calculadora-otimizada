#calculadora completa 
somar = []
subtrair = []
multiplicar = []
dividir = []

def mostar_historico(lista,simbolo):
    if not lista:
        print('nenhuma operação realizada na desejada')
        return
    for item in lista:
        print('-' * 30)
        print(f"{item['1°']} {simbolo} {item['2°']} = {item['resultado']}")
        print('-' * 30)
def soma():
    numero1 = float(input('insira o numero: '))
    numero2 = float(input('insira o numero: '))
    resultado = numero1 + numero2
    somar.append({'1°': numero1 , '2°': numero2 ,'resultado':resultado })
    return resultado

def subtração():
    numero1 = float(input('insira o numero: '))
    numero2 = float(input('insira o numero: '))
    resultado = numero1 - numero2
    subtrair.append({'1°': numero1 , '2°': numero2 ,'resultado':resultado })
    return resultado

def multiplicaçao():
    numero1 = float(input('insira o numero: '))
    numero2 = float(input('insira o numero: '))
    resultado = numero1 * numero2
    multiplicar.append({'1°': numero1 , '2°': numero2 ,'resultado':resultado })

    if numero1 == 0 or numero2 == 0 :
        print(resultado , 'Qualquer numero multiplicado por 0 é sempre 0')

    return resultado

def divisão():
    numero1 = float(input('insira o numero: '))
    numero2 = float(input('insira o numero: '))
    if  numero2 == 0 :
        print('impossivel dividir por 0 ')
        return None
    resultado = numero1 / numero2
    dividir.append({'1°': numero1 , '2°': numero2 ,'resultado':resultado })
    return resultado

while True: 
    print("\n-----tabela da calculadora-----")
    print('1 -- soma +')
    print('2 -- subtração -')
    print('3 -- multiplicar x')
    print('4 -- dividir ÷')
    print('5 -- mostrar historico')
    
    opcao  = int(input('insira a opçao: '))
    if opcao not in [1,2,3,4,5]:
        print('OPÇÃO INVALIDA')
    if opcao == 1 :
        print(soma())
    if opcao == 2 :
        print(subtração())
    if opcao == 3 :
        print(multiplicaçao())
    if opcao == 4 :
        print(divisão())
    if opcao == 5 :
        print('insira o que deseja ver (soma,subtração,multiplicação ou divisão)')
        opcao_historico = input('')
        if opcao_historico in ['soma', 'somar']:
            print(mostar_historico(somar,'+'))
        elif opcao_historico in ['subtração', 'subtrair', 'subtracao']:
            print(mostar_historico(subtrair,'-'))
        elif opcao_historico in ['multiplicar', 'multiplicação', 'multiplicacao']:
            print(mostar_historico(multiplicar,'x'))
        elif opcao_historico in ['dividir', 'divisao', 'divisão']:
            print(mostar_historico(dividir,'÷'))
