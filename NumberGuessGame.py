import random
def play_game():
    secret_number = random.randint(1,100)
    guess_count = 0
    while(1):
        guess_num = int(input('Guess number:'))
        guess_count += 1
        if guess_num < secret_number :
            print('Too small')
        elif guess_num > secret_number :
            print('Too large')
        else:
            print('Congratulations! You guessed the number.')
            print(f'You guessed the number in {guess_count} attempts.')
            break

play_game()
answer = input('Do you want to play again? (y/n)')
while(1):
    answer = input('Do you want to play again? (y/n)')
    if answer == 'y' or answer == 'Y':
        play_game()
    else:
        break


