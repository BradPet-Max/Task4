def get_user_details():
    """ Request and output useer details. """ 
    name = input("Enter your name: ").capitalize()
    age = input("Enter your age: ")
    house_number = input("Enter your house number: ")
    street_name = input("Enter your street name: ") 

    print(f"{name}, aged {age}, lives at {house_number} {street_name}.")


get_user_details()
