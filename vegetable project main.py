#vegetable project


veg=['tomato','ladysfinger','brinjal']
quantity=[10,15,18]
cost_price=[30,50,20]
selling_price=[40,50,30]
user_name=[]
mbl_no=[]
e_mail=[]
g_item_cart=[]
g_qty_cart=[]
g_price_cart=[]
cost=0
while True:

    value=input("1.Shop Opening\n2.Shop Closing\nEnter your choise : ")
    if value=='1':
        while True:
            selection=input("1.Owner\n2.Customer\n3.Back\nEnter the person view : ")
            #OWNER SIDE
            if selection=='1':
                print('--'*20)
                for i in range(0,len(veg)):
                    #print(veg[i],'--->',quantity[i],'kgs--->','CP=',cost_price[i],'--->','SP=',selling_price[i])
                    print('|',veg[i],'-->',quantity[i],'kgs-->','CP=',cost_price[i],'-->','SP=',selling_price[i],'|')
                    print('--'*20)
                print()
                while True:
                    print("1.Add item\n2.Remove item\n3.Update\n4.View Inventory\n5.View User Details\n6.Back\n")
                    select=input("Choose an option : ")
                    print()
                    if select=='1':
                        item1=input("Enter the item name : ")
                        if item1 not in veg:
                            quantity1=float(input("Enter the item quantity : "))
                            price=float(input("Enter the cost price : "))
                            price1=float(input("Enter the selling price : "))
                            veg.append(item1)
                            quantity.append(quantity1)
                            cost_price.append(price)
                            selling_price.append(price1)
                        else:
                            print("Item available in the inventory!!")
                    elif select=='2':
                        item1=input("Enter the item you want to remove : ")
                        if item1 in veg:
                            idx2=veg.index(item1)
                            veg.remove(item1)
                            quantity.remove(quantity[idx2])
                            selling_price.remove(selling_price[idx2])
                            cost_price.remove(cost_price[idx2])
                        else:
                            print("Item not exist : ")
                    elif select=='3':
                        item1=input("Enter the item name you want to update : ")
                        if item1 in veg:
                            idx2=veg.index(item1)
                            chos=input("1.Quantity\n2.Price\n3.Both\nWhat do you want to update : ")
                            if chos=='1':
                                qty2=float(input("Enter the new quantity : "))
                                quantity[idx2]=quantity[idx2]+qty2
                            elif chos=='2':
                                pri=float(input("Enter new Price : "))
                                selling_price[idx2]=pri
                            elif chos=='3':
                                qty2=float(input("Enter the new quantity : "))
                                quantity[idx2]=quantity[idx2]+qty2
                                pri=float(input("Enter new Price : "))
                                selling_price[idx2]=pri
                    elif select=='4':
                        print(veg,quantity,selling_price)
                    elif select=='5':
                        for x in range(0,len(mbl_no)):
                            print((user_name[x],'--->',mbl_no[x],'--->',e_mail[x]))
                        print()
                    elif select=='6':
                        break
                    else:
                        print("Choose the correct option!")
                    print()

            #CUSTOMER SIDE
            elif selection=='2':
                item_cart=[]
                qty_cart=[]
                price_cart=[]
                for i in range(0,len(veg)):
                    print(veg[i],'--->',quantity[i],'kgs--->','SP=',selling_price[i])
                print()
                while True:
                    option=input("1.Add cart\n2.Remove cart\n3.Modify cart\n4.View cart\n5.Billing\n6.Back\nEnter your choice : ")
                    if option=='1':
                        item=input("What do you want : ")
                        if item not in item_cart:
                            if item in veg:
                                qty=float(input("How many kgs you want : "))
                                idx=veg.index(item)
                                item_cost=0
                                if qty<=quantity[idx]:
                                    item_cart.append(item)
                                    qty_cart.append(qty)
                                    print("Required kgs are exist")
                                    item_cost=qty*selling_price[idx]
                                    cost+=item_cost
                                    price_cart.append(item_cost)
                                    quantity[idx]=quantity[idx]-qty
                                else:
                                    print("Out of stock")
                            else:
                                print(item,"is not available!")
                        else:
                            print("Item available in the cart!!")

                    elif option=='2':
                        item=input("Enter the item name you want to remove : ")
                        idx1=item_cart.index(item)
                        g_ind=veg.index(item)
                        item_cart.remove(item)
                        cost=cost-price_cart[idx1]
                        quantity[g_ind]=quantity[g_ind]+qty_cart[idx1]
                        qty_cart.remove(qty_cart[idx1])
                        price_cart.remove(price_cart[idx1])
    
                    elif option=='3':
                        item=input("Enter the item you want to modify : ")
                        if item in veg:
                            idx=item_cart.index(item)
                            g_idx=veg.index(item)
                            veg_idx=veg.index(item)
                            mod_qty=int(input("Modify the quantity including signs : "))
                            qty_cart[idx]=qty_cart[idx]+(mod_qty)
                            quantity[g_idx]=quantity[g_idx]-(mod_qty)
                            price_cart[idx]=qty_cart[idx]*selling_price[veg_idx]
                        else:
                            print("Enter the correct item name !")
                    elif option=='4':
                        for j in range(0,len(item_cart)):
                            print((item_cart[j],'--->',qty_cart[j],'--->',price_cart[j]))

                    elif option=='5':
                        while True:
                            if len(item_cart) > 0:
                                print(len(item_cart))
                                name=input("Enter your name : ")
                                user_name.append(name)
                                while True:
                                    m_no=input('Enter your mobile number : ')
                                    l='9876'
                                    if m_no[0] in l and len(m_no)==10 and m_no.isdigit()==True:
                                        mbl_no.append(m_no)
                                        break
                                    else:
                                        print("Enter valid number!!")
                                email=input("Enter your mail id : ")
                                e_mail.append(email)
                                sum=0
                                for k in price_cart:
                                    sum=sum+k

                                print('\n',name,'\n',m_no,'\n',email,'\n',"You have to pay : ",sum)
                                break
                            else:
                                print("Add item to cart!!")
                                break
                    elif option=='6':
                        break
                    else:
                        print("Choose the correct option!")
                g_item_cart.extend(item_cart)
                g_qty_cart.extend(qty_cart)
                g_price_cart.extend(price_cart)
            elif selection=='3':
                break
            else:
                print("Choose the correct option!")
                
    new_veg=veg
    new_qty=quantity
    new_sp=selling_price
    new_cp=cost_price
    if value=='2':
        while True:
            print()
            val=input("1.Remaining Quantity\n2.Profit item-wise\n3.Total Profit\n4.Exit\nEnter your choice : ")
            if val=='1':
                for x in range(0,len(new_veg)):
                    res=(new_veg[x],new_qty[x])
                    print(res)
            elif val=='2':
                T_profit=0
                for i in range(0,len(g_item_cart)):
                    user_sale = g_qty_cart[i]*new_sp[veg.index(g_item_cart[i])]
                    actually_sale = g_qty_cart[i]*new_cp[veg.index(g_item_cart[i])]
                    profit=user_sale-actually_sale
                    T_profit+=profit
                    print(g_item_cart[i],'--->',profit)
            elif val=='3':
                print(T_profit)
            elif val=='4':
                exit()
            else:
                 print("Choose the correct option!")
    else:
        print("Choose the correct option!")
