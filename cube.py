def find_cube(num):
    cube = num ** 3
    return f"Number:{num}\nCube:{cube}"


if __name__ == "__main__":
    num = 5
    print(find_cube(num))