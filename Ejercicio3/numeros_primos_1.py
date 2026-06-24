# ---bucle que recorra los numeros del 2 al 100
for num in range(2,101):
    primo = True
    # ---para dicho numero, hay alguno que sea su divisor
    for i in range(2, num):
        if num % i == 0:
            primo = False
    if primo:
        print(num)

