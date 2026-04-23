import random
r = random.randint(1, 100)
low = 1
high = 100
print('Game Start')

while True:

    guess = input(f'終極密碼({low}~{high}：')
    guess = int(guess)
    if guess == r:
        print ('Bingo')
        break
    elif guess > r:
        high = guess
        print(f'NONO,介於{low}~{high}')
    else:
        low = guess
        print(f'NONO,介於{low}~{high}')