import random
r = random.randint(1, 100)
low = 1
high = 100
count = 0
print('Game Start')

while True:
    count += 1  #count = count + 1
    guess = input(f'終極密碼({low}~{high}：')
    guess = int(guess)
    if guess == r:
        print ('Bingo')
        print('你猜了', count, '次')
        break
    elif guess > r:
        high = guess
        print(f'NONO,介於{low}~{high}')
    else:
        low = guess
        print(f'NONO,介於{low}~{high}')
    print('你猜了', count, '次')