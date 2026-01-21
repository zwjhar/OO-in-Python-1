class Parcel:

    def __init__(self, senders_name, recipient_name, weight, length, width, height):
        self.senders_name = senders_name
        self.recipient_name = recipient_name
        self.weight = weight
        self.length = length
        self.width = width
        self.height = height
        self.parcel_cost = 0

    def display_record(self):
        print(f"Senders name is {self.senders_name}. \nRecipient name is {self.recipient_name}.\nWeight is {self.weight}. \nLength is {self.length}. \nWidth is {self.width}. \nHeight is {self.height}. \nCost is {self.parcel_cost}.")

    def pricing_structure(self):
        
        volume = (self.length * self.width * self.height)

        # Small parcel has a weight under 150g and a volume less than 25cm cubed and costs £3.75 to deliver

        if self.weight < 150 and volume < 25:
            self.parcel_cost = 3.75

        # Medium parcel has a weight between 150g and 500g, and a volume between 25cm cubed and less than 50cm cubed. Costs £5.25

        elif (self.weight > 25 and self.weight <= 50) and (volume > 25 and volume <= 50):
           self.parcel_cost = 5.25

        # Large parcel anythting that isn't small or meduium and costs £10
        else:
            self.parcel_cost = 10

        # A user can specify if they want the parcel tracked or not and adds £2 to parcel cost

        print(f"The cost of the parcel is £{self.parcel_cost}. \n")
        tracking = input("Would you like to add tracking for £2? Please specify Y/N.")
        if tracking == "Y":
            self.parcel_cost += 2
            print(f"The updated cost of your parcel is £{self.parcel_cost}. \n Thank you for posting your parcel with us.")
        
        else:
            print("Thank you for posting your parcel with us.")




        