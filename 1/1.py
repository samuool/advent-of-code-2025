dial: int = 50
zero_count: int = 0
file_path: str = '1.txt'

with open(file_path, 'r') as file:
    content: str = file.read()
    rotations: list[str] = content.split('\n')[:-1]
    for i in range(len(rotations)):
        rotation: str = rotations[i]
        rotation_amount: int = int(rotation[1:])
        if(rotation[0] == 'L'):
            rotation_amount = rotation_amount * -1
        dial = (dial + rotation_amount) % 100
        if(dial == 0):
            zero_count += 1
print(zero_count)
