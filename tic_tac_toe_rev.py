from random import randrange
lis = [[j for j in range(1,4)],[k for k in range(4,7)],[l for l in range(7, 10)]]
def display(lis):
    print("+-----" * 3, "+")
    for i in range(3):
        print("|     " * 3 , "|")
        for j in range(3):
            print(f"|  {lis[i][j]}  ", end="")
        print(" |")
        print("|     " * 3, "|")
        print("+-----" * 3 , "+")
def human_move(lis):
    while True:
        move = int(input("Enter Move: "))
        if move > 0 and move < 10:
            row = (move-1) // 3
            col = (move-1) % 3
            if lis[row][col] != "X" and lis[row][col] != "O":
                lis[row][col] = "X"
                return False
def free_space(lis):
    free = []
    for i in range(3):
        for j in range(3):
            if lis[i][j] != "X" and lis[i][j] != "O":
                free.append((i,j))
    return free

def com_move(lis):
    i = free_space(lis)
    position = randrange(len(i))
    row, col = i[position]
    lis[row][col] = "O"

def victory(lis):
    if lis[0][0] == lis[1][1] == lis[2][2]:
        if lis[0][0] == "X":
            print("Human Won")
            return
        if lis[0][0] == "O":
            print("Computer Won")
            return 
    if lis[0][2] == lis[1][1] == lis[2][0]:
        if lis[0][2] == "X":
            print("Human Won")
            return 
        if lis[0][2] == "O":
            print("Computer Won")
            return
    for i in range(3):
        if lis[0][i] == lis[1][i] == lis[2][i]:
            if lis[0][i] == "X":
                print("Human Won")
                return
            if lis[0][i] == "O":
                print("Computer Won")
                return
        if lis[i][0] == lis[i][1] == lis[i][2]:
            if lis[i][0] == "X":
                print("Human Won")
                return
            if lis[i][0] == "O":
                print("Computer Won")
                return
        return False
def main(lis):
    while True:
        display(lis)
        human_move(lis)
        if len(free_space(lis)) == 0:
            if victory(lis) == False:
                print("Draw")
                return False
        victory(lis)
        com_move(lis)
        if len(free_space(lis)) == 0:
            if victory(lis) == False:
                print("Draw")
                return False
        victory(lis)
main(lis)