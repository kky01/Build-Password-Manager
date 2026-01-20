import pyperclip 
import os 

FILE_NAME = "passwords.txt" 

def save_password():
    website = input('Enter website : ')
    password = input('Enter Passwaord: ')

    with open(FILE_NAME, 'a') as f: 
        f.write(f"{website}<||>{password}\n") 
    

def get_password():
    website= input('Enter Website: ')
    with open(FILE_NAME,'r') as f: 
        for line in f: 
            if website in line: 
                password = line.strip().split("<||>")[1] 
                pyperclip.copy(password) 
                print(line) 
                break
        else: 
            print('Website not Found')


def main (): 

    while True: 
        print("1. Save Password") 
        print("2. Get Password")
        print("3. Exit") 

        choice = input("Choose an Option: ")

        if choice == '1': 
            save_password() 
        elif choice == '2': 
            get_password()
        elif choice == '3': 
            print("Goodbye Exiting..")
            break 
        else: 
            print("Invalid Choice. Please Try again Later.")

main()

    