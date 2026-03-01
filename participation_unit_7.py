"""
Participation Activity Unit 7
03/01/2026
7-4 Pizza Toppings
"""
active: bool = True

while active:

    user_input: str = input(f'What topping would you like to add?\n (Enter "quit" to finish.)\n')

    if user_input.lower() == 'quit':
        active = False

    elif not user_input.isalpha():
        print('Topping name can only contain letters!')
        continue
    else:
        print(f'Adding {user_input} to your pizza!')

print(f'Enjoy your pizza!')