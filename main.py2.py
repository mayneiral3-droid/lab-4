def draw_rectangle(rows,columns,ch):
    print(f"\n Прямоугольник {rows}*{columns}:")
    for i in range(rows):
        for j in range(columns):
            print(ch,end="")
            print()

def draw_right(rows,ch):
    print(f"\nПравый треугольник ({rows} строк:")
    for i in range(rows):
        for j in range(i+1):
            print(ch,end="")
            print()
def draw_frame(rows,columns,ch):
    print(f"\n Прямоугольник {rows}*{columns}:")
    for i in range(rows):
        for j in range(columns):
            if i== 0 or j == 0:
                print(ch,end="")
            else:
                print(ch,end="")
                print()



def main():
    n = int(input("Введите количество строк(n):"))
    m = int(input("Введите количество строк(m):"))
    symbol = int(input("Введите количество строк(symbol):"))
    if __name__ == "__main__":
        main()






