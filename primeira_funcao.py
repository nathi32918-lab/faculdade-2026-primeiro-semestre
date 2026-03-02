def f(x):
    res = x ** 2 + 1
    return res

print(f(4))



def juros(preco, juros):
    res = preco * (1 + (juros / 100))
    return res
print(juros(10, 50))