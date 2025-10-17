import random

all_numbers_table = [1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,25,50,75,100]
print(all_numbers_table)
random.shuffle(all_numbers_table)
print(all_numbers_table)
available_numbers_choice = []
last_result_found = 0
state = False





def number_choice_init ():
    global available_numbers_choice
    for n in range (0,6):
        available_numbers_choice.append(all_numbers_table[n])
    # print(available_numbers_choice)


def chose_random_number(f,g):
    """
    chose a random number between the 2 parameters given
    :param f: min number
    :param g: max number
    :return: a random number which will be to goal to reach
    """
    goal_number = random.randrange(f,g)
    return goal_number

def check_operator():
    global state
    state = False

    while state == False:
        operator_c = input('choisissez une opération à faire parmi: / * - + ')
        if operator_c == '/' or operator_c == '*' or operator_c == '-' or operator_c == '+':
            state = True
            print(operator_c)
            return operator_c
        else:
            return False



def chose_number_calculation():
    global state
    state = False

    while state == False:
        print(f'Nombres disponibles : {available_numbers_choice}')
        chosen_number = input('Choisissez un nombre dans cette liste pour éfféctuer un calcul : ')

        if chosen_number.isdigit():
            if int(chosen_number) in available_numbers_choice:
                chosen_number = int(chosen_number)
                state = True
                available_numbers_choice.remove(chosen_number)
            else:
                print('vous devez choisir un nombre dans la liste')
                print()
        else:
            print('vous devez choisir un nombre dans la liste')
            print()
    else:
        return chosen_number



def calculate_number(a,b,c):
    """
    this function does the math and return the result
    :param a: first number
    :param b: operator
    :param c: second number
    :return: returns the total and add it to the list
    """
    global last_result_found

    if b == '/': last_result_found = a / c
    elif b == '*': last_result_found = a * c
    elif b == '-' : last_result_found = a - c
    elif b == '+': last_result_found = a + c
    else : print('wrong operator !')

    available_numbers_choice.append(last_result_found)
    print(f'résultat du calcul : {last_result_found}')
    print('')
    return last_result_found


def compte_est_bon ():
    print()

    #this function chose the number to reach : random between 101 and 999
    game_goal_number = chose_random_number(101,999)
    print(game_goal_number)

    number_choice_init()

    while len(available_numbers_choice)>1 or last_result_found != game_goal_number :
        print(f'Nombre à trouver : {game_goal_number}')
        calculate_number(chose_number_calculation(),check_operator(),chose_number_calculation())




compte_est_bon()