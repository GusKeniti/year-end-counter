# contar quantos dias faltam para acabar o ano

try:
    data = input('Informe a data desejada (dd/mm/aaaa): ')
    data = (data.split('/'))
    # cria uma lista separando dia, mês e ano

    dia = int(data[0])
    mes = int(data[1])
    ano = int(data[2])

    meses = (31, 29 if ano % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

    if mes < 1 or mes > 12:
        raise ValueError

    if dia > meses[mes - 1]:
        raise ValueError
    # validação de dia e mês

    resto_dias = meses[mes - 1] - dia
    # calcula o restante de dias até o final do mês

    for i in range(mes, len(meses)):
        resto_dias += meses[i]
    # loop for para somar os dias dos meses restantes
        
    print (f'Faltam {resto_dias} dias para acabar o ano de {ano}')

except ValueError:
    print ('Erro')
except TypeError:
    print ('Erro')