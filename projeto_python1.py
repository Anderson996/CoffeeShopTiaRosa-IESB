#entrada de nome e CPF do usuário
name = input('Insira seu nome, por favor: ')
cpf = input('Insira seu cpf, por favor: ')

#mensagem de boas-vindas ao usuário(a)
print('\nSeja bem-vindo(a), {}!\n'.format(name))

#salvando informações do usuário em arquivo
users_archive = open('users.txt', 'a')
users_archive.write('{} | {}\n'.format(name, cpf))
users_archive.close()

#classe base para construir as opções do cardápio (com preço e detalhamento dos ingredientes) e impressão das informações quando requisitadas
class Food:
    def __init__(self, number_product,name_food, price, ingredients):
        self.number_product = number_product
        self.name_food = name_food
        self.price = price
        self.ingredients = ingredients

    def __str__(self):
        return f'{self.name_food} | Preço: {self.price:.2f} |Ingredientes: {self.ingredients}.'

#definição das opções do cardápio (instâncias)
    #sólidos
pao_de_queijo = Food(1, 'Pão de queijo', 2.50, 'Polvilho, queijo, ovos, leite, óleo, sal')
misto_quente = Food(2, 'Misto quente', 4.00, 'Pão de forma, queijo muçarela, presunto')

    #bebidas
cafe_expresso = Food(3,'Café expresso', 2.00, 'Grãos de café moídos e água quente')
cappuccino = Food(4,'Capuccino', 3.00,'Expresso, leite vaporizado, espuma de leite, cacau em pó')

#criação das variáveis para armazenar os preços dos produtos
price_pao_de_queijo = pao_de_queijo.price
price_misto_quente = misto_quente.price
price_cafe_expresso = cafe_expresso.price
price_cappuccino = cappuccino.price

#impressão das opções do cardápio
print('Temos as seguintes opções no nosso cardápio:\n\n'
      'Lanches:\n',
      '1: ', pao_de_queijo,'\n','2: ', misto_quente,'\n\n',
      'Bebidas:\n',
      '3: ', cafe_expresso,'\n','4: ',cappuccino,'\n')

#variável que recolherá escolhas do cliente e variável booleana para sair do aninhamento de laços de repetição quando o cliente não quiser mais esclher novos produtos
user_product_list = []
end_repetition = False

#laços de repetição aninhados para captar as escolhas de produto do cliente, onde ele deve escolher um produto de cada vez. Os laços operam com números inteiros tanto para a escolha dos produtos quanto para entender se o pedido já está finalizado ou não. Quando o cliente seleciona algo diferente de número inteiro o loop se repete.
while not end_repetition:
    print('Digite o número da opção que deseja escolher:')
    try:
        user_option = int(input())
        if user_option not in [1,2,3,4]:
            print('O número selecionado não corresponde a nenhuma opção disponível. Tente novamente. (1, 2, 3 ou 4).\n')
        elif user_option in [1,2,3,4]:
            user_product_list += [user_option]
            while True:
                print('Deseja selecionar mais algum produto? (1 para sim ou 2 para não)')
                try:
                    second_choice_validator = int(input())
                    if second_choice_validator not in [1, 2]:
                        print(
                            'O número selecionado não corresponde a nenhuma opção disponível. Tente novamente. (1 ou 2).\n')
                    elif second_choice_validator == 1:
                        break
                    elif second_choice_validator == 2:
                            print("Pedido concluído!")
                            end_repetition = True
                            break
                except ValueError:
                    print(
                        'O número selecionado não corresponde a nenhuma opção disponível. Tente novamente. (1 ou 2).\n')
        else:
            break
    except ValueError:
        print('O número selecionado não corresponde a nenhuma opção disponível. Tente novamente. (1, 2, 3 ou 4).\n')

#contagem de aparição de cada produto (pelo número) na variável que listou as escolhas do cliente
count_item_1 = user_product_list.count(1)
count_item_2 = user_product_list.count(2)
count_item_3 = user_product_list.count(3)
count_item_4 = user_product_list.count(4)

#multiplicação da quantidade de cada produto por seus respectivos preços
item_1_count_price_client = count_item_1*price_pao_de_queijo
item_2_count_price_client = count_item_2*price_misto_quente
item_3_count_price_client = count_item_3*price_cafe_expresso
item_4_count_price_client = count_item_4*price_cappuccino

#soma do preço total a ser pago pelo cliente por todos os produtos
total_price_client = item_1_count_price_client + item_2_count_price_client + item_3_count_price_client + item_4_count_price_client

#mensagem de retorno para o cliente com o valor total da compra e próximos passos para o pagamento e recebimento dos produtos
print('O valor total das suas compras foi: R${total_price_client:.2f}!'.format(total_price_client=total_price_client))
print('Neste momento nosso atendente realizará a cobrança do pagamento e entrega do seu pedido!')

#variável booleana para sair do aninhamento de laços de repetição quando o cliente confirmar o recebimento dos produtos
end_repetition_2 = False

#laçp de repetição para garantir a confirmação do recebimento dos produtos por parte do cliente e mensagem de retorno final. A confirmação deve ocorrer por meio do número inteiro 1.
while not end_repetition_2:
    print('Por favor, digite 1 para confirmar o recebimento do seu pedido!')
    receive_product_confirmation = int(input())
    try:
        if receive_product_confirmation == 1:
            print('Muito obrigado! Volte sempre!')
            end_repetition_2 = True
            break
        else:
            print("Entrada não reconhecida.")
    except ValueError:
        print("Entrada não reconhecida.")
#fim do programa