# -*- coding: utf-8 -*-
"""
main.py

"""
import sys
from recyclingmachine import RecyclingMachine

def main():
    
    again = ''
    
    while(True):
        
        obj = RecyclingMachine()
        
        
        while(True):
            print()
            print("Balance : %.2f " % obj.totalAmtPaid)
            itmname = input("Please select a product (Can, Bottle,Paper,Plastic,Stop) : ")
            itmname = itmname.lower()
            
            if itmname == "stop":
                break
            else:
                obj.select_product(itmname)
                continue
        obj.print_receipt()
        
        while(True):
            again = input('(N)ext customer or (Q)uit :')
            again = again.upper()
            if again == 'N' :
                break
            elif again == 'Q':
                sys.exit()
            else:
                print('Wrong entry. enter N or Q only ')
                continue
main()



