# -*- coding: utf-8 -*-
"""
recyclingmachine.py

"""

from recyclableitem import RecyclableItem

class RecyclingMachine:
    
    itemList = []
    itemDepositList = []
    qtyDepositList = []
    itemPriceList = []
    
    totalAmtPaid = 0.0
    c = 0
    itmqty = 0
    itmname = ''
    cost = 0.0
    price = 0.0
    def __init__(self):
        self.itemList = []
        self.itemDepositList = []
        self.qtyDepositList = []
        self.itemPriceList = []
                
        self.itemList.append(RecyclableItem("i001","can",0.35,20))
        self.itemList.append(RecyclableItem("i002","bottle",0.60,15))
        self.itemList.append(RecyclableItem("i003","paper",0.05,10))
        self.itemList.append(RecyclableItem("i004","plastic",0.50,10))
        self.c = 0
        self.totalAmtPaid = 0.0
    
    def select_product(self,iname):
        
        flag = False
        
        for itm in self.itemList:
            if iname == itm.ItemName and itm.StockQuantity < 50:
                self.itmqty = int(input("how many %s do you have ? : " % iname))
                flag = True
                self.itmname = itm.ItemName
                self.price = itm.PriceRecycle
                self.cost = self.itmqty * itm.PriceRecycle
                self.totalAmtPaid = self.totalAmtPaid + self.cost
                self.c = self.c + self.itmqty
                self.itemDepositList.append(itm.ItemName)
                self.qtyDepositList.append(self.itmqty)
                self.itemPriceList.append(self.cost)
                self.accept_product()             
                break
            elif iname == itm.ItemName and itm.StockQuantity >= 50:
                print("Machine is full with %s. Cannot deposit more" % iname)
                flag = True
                break
        if flag == False:
            print("No such item - %s is acceptable !!!" % iname)
    
    def accept_product(self):
        print("Please place %d %s(s) into machine" % (self.itmqty,self.itmname))
        for i in range(self.itmqty):
            print("%s accepted" % self.itmname)
        
        print("You added %d %s(s) for $%.2f each. You now have $%.2f " % (self.itmqty,self.itmname,self.price,self.totalAmtPaid))
    
    def print_receipt(self):
        
        print()
        print("---------- FINAL RECEIPT ----------")
        print()
        
        for i in range(len(self.itemDepositList)):
            print("%d  %s(s) \t \t \t %.2f " % (self.qtyDepositList[i], self.itemDepositList[i], self.itemPriceList[i]))
        
        print()
        print()
        print("Number of items \t \t %d" % self.c)
        print("Amount paid     \t \t %.2f " % self.totalAmtPaid)
        print()
        print("Thank You for Recycling !!!")


        
        
        
        
    
    
    
                
                
        
        
