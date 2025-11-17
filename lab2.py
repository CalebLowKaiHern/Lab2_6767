def main():
    print("ET0735 (DevOps for AIoT) - Lab 2 - Introduction to Python")
    display_main_menu()
    arraylist = get_user_input()

def find_min_max(numlist):
    print("find_min_max")

def display_main_menu():
    print("display_main_menu")
    print("Enter")

def get_user_input():
    arraylist = []
    print("get_user_input")
    inputstr = input()
    inputlist = inputstr.split(",")
    print(numlist)
    for eachnum in inputlist:
        inputlist.append(float(eachnum))
    print(arraylist)    
    return inputlist

if __name__ == "__main__":
    main()