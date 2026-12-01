phrase = "A bird in the hand..."

for c in phrase:
    if c == 'A' or c == 'a':
        print('X', end='')
    elif c == 'a':
        print('x', end='')
    else:
        print(c, end='')


# Don't delete this print statement!
print()
