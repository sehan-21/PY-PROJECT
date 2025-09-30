import random
class Dominos:
    menu={
        "veg":{'margerita':129,
               'cheese_n_corn':169,
               'peppi_paneer':260,
               'veg_loaded':210,
               'tomato_tangi':170},
        'non_veg':{'pepper_bbq':199,
                        'non_veg_loaded':169,
                        'chicken_sausage':200},
        'snacks':{'garlic_bread':120,
                       'zingy':59,
                       'chicken_cheese_balls':170},
        'desserts':{'choco_lava':100,
                           'mousse cake':169},
        'drinks':{'coke':90,
                      'pepsi':70,
                      'sprite':50}
        }
    def __init__(self,name,email,phno):
        self.name=name
        self.email=email
        self.phno=phno
        self.login_status=False#to validate login status
        self.cart={}#to store orders
        while True:
            if not self.login_status:
               print("---------------------------------Welcome to Dominos🍕--------------------------------------")
               print("LOGIN")
               ch=input("Do you want to login(y/n):").lower()
               if ch=='y':
                  self.login()
            if self.login_status:
                print("----------------------------------------------------------------------")
                print("User:",self.name)
                print("Enter 1:Order")
                print("Enter 2:Show cart")
                print("Enter 3:Logout")
                ch=int(input("Enter choice:"))
                if ch==1:
                    self.order()
                elif ch==2:
                    self.show_cart()
                elif ch==3:
                    self.logout()
                else:
                    print("Invalid choice")
                    
    @staticmethod
    def validate_otp(value):
        while True:
            print("-----------------------------------------------------------------------------------")
            og_otp=random.randint(1000,9999)
            print(f'An otp has be sent to {value}')
            print(f'Your dominos otp is:{og_otp}')
            otp=int(input("Enter OTP:"))
            if otp==og_otp:
                print("Login Successful✅")
                return True
            else:
                print("Incorrect otp entered")
    def login(self):
            print("Enter 1 for login with phone number:")
            print("Enter 2 for login with email:")
            ch=int(input("Enter your choice:"))
            if ch==1: 
               phno=int(input("Enter your phno number:"))
               if phno==self.phno:
                   state=self.validate_otp(phno)
                   self.login_status=state
               else:
                    print("invalid phno")
            elif ch==2:
                email=input("Enter your email:")
                if email==self.email:
                    state=self.validate_otp(email)
                    self.login_status=state
                else:
                    print("invalid email")
            else:
                print("Invalid choice")
    def order(self):
        print("------------------------------------Dominos Menu------------------------------------")
        for category in Dominos.menu:
            print(category)
        cat=input("Enter category:")
        if cat in Dominos.menu:
            d= Dominos.menu[cat]
            for item in d:
                print(item,':',d[item])
            item=input("Enter item:")
            if item in d:
                q=int(input("Enter Quantity:"))
                if item in self.cart:
                     self.cart[item]+=d[item]*q
                else:
                    self.cart[item]=d[item]*q               
                print(self.cart)
            else:
                print("Item not available")
        else:
            print(f'{cat} is not available')
            
    def show_cart(self):
        print("----------------------Dominos Cart-------------------------------")
        if self.cart!={}:
            totalbill=0
            for item in self.cart:
                print(item,':',self.cart[item])
                totalbill+=self.cart[item]
            print("Total Bill:Rs.",totalbill)
        else:
            print("Cart is empty!make an order")
        if self.cart!={}:
            ch=input("Do you want to place order(y/n):").lower()
            if ch=='y':
                print("Thank you for placing order the order")
                print("Your order on the way")
                self.cart={}
    def logout(self):
        ch=input("Do you want to logout(y/n):").lower()
        if ch=='y':
            self.login_status=False
            print("Logged out")
            
ob=Dominos('jeezz','jeezz@gmail.com',8880300300)

        
