menu = {
          'pizza' : 15000,
          'mala xing gou' : 12000,
          'chae oo' : 10000,
          'dan pout' : 9000,
          'roasted duck' : 12000,
          'grilled fish' : 12000,
}
cart = []
total = 0
print('--------------------------')
for key, value in menu.items():
          print(f'{key:15}: {value:.2f}mmk.')
print('--------------------------')
          
while True:
          food = input('Select dish to pick(q to quit: )').lower()
          if food == 'q':
                    break
          elif menu.get(food) is not None:
                    cart.append(food)
          else:
                    print("Only select from the menu.")
                    
          
for food in cart:
          total += menu.get(food)
          print(food, end=' | ')
          
print()
print(f'Your total is {total}mmk.')