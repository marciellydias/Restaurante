import requests

print("escolha seu pedido:")
print("1 pizza")
print("2 hamburguer")
print("3 morango do amor")

cardapio=input("digite o numero do pedido:")

if cardapio =="1":
    pedido = {'comida':"pizza",
              'bebida': 'suco ',
              'mesa':'2'
              }
    

elif cardapio =="2":
    pedido = {'comida':"hamburguer",
              'bebida':'suco',
              'mesa':'3'

    }
elif cardapio =="3":
    pedido = {'prato': "morango do amor",
              'bebida': "suco",
              'mesa': '1'

    }
    

else:
    print("opçao invalida")       
       
requests.post('https://68c96307ceef5a150f64a2bc.mockapi.io/API/Restaurante',pedido)






