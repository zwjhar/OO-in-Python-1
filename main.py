from parcel import Parcel

def main():

    parcels = []

    while True:    
        print("Welcome to the parcel delivery network \n Please select an option from the below menu. \n 1. Add a new parcel. \n 2. View parcel information. \n 0. Exit this application.")
            
        answer = int(input("What option would you like to select? \n"))

        match answer:
            case 1:
                print("You are now going to add a new parcel. \n Please enter the following details when requested.")
                
                senders_name = input("What is your name? \n")
                recipient_name = input("What is the recipient's name? \n")
                weight = float(input("What is the weight of the parcel in grams? \n"))
                length = float(input("What is the length of the parcel in cm? \n"))
                width = float(input("What is the width of the parcel in cm? \n"))
                height = float(input("What is the height of the parcel in cm? \n"))
                
                newParcel = Parcel(senders_name, recipient_name, weight, length, width, height)

                parcels.append(newParcel)

                newParcel.pricing_structure()

            case 2:
                print("You are now going to view parcel information. \n ")
                i: Parcel

                for i in parcels:
                    i.display_record()
        
            case 0:
                exit()

            case _:
                print("Invalid option. Please select again.")
        
main()