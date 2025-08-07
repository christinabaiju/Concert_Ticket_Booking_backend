import mysql.connector as sq
con=sq.connect(host="localhost",user="root",password="123@123")
cur=con.cursor()
#cur.execute("create database CONCERT_BOOKING")
cur.execute("use CONCERT_BOOKING")
print("Welcome to CONCERT_BOOKING.com !!!")
Available_Choice= """
    1. Search for Concert details
    2. Book Tickets
    3. Exit
    """
while True:
    print(Available_Choice)
    choice=int(input("Enter the choice of function : "))
    #cur.execute("create table CONCERT_TICKETS(Show_No int(3) primary key,Artist varchar(40),Venue varchar(100),Genre varchar(50),Show_Date date, Timings varchar(30),Available_seats int(3))")
    #cur.execute("insert into CONCERT_TICKETS values(001,'Ariana Grande','LA','POP','2023-04-04','7PM',1200)")
    #cur.execute("insert into CONCERT_TICKETS values(002,'Tom Jackson','Nashville','COUNTRY','2023-09-18','5PM',500)")
    #cur.execute("insert into CONCERT_TICKETS values(003,'Blackpink','Delhi(NCR)','K-POP','2024-06-25','6PM',1100)")
    #cur.execute("insert into CONCERT_TICKETS values(004,'5SOS','Texas','ROCK','2024-01-23','3PM',800)")
    #cur.execute("insert into CONCERT_TICKETS values(005,'Xikers','Vegas','K-POP','2023-08-28','5PM',1000)")

    #cur.execute("create table SERIES_PRICE(Series varchar(10), Price float primary key)")
    #cur.execute("insert into SERIES_PRICE values('1st series','3500')")
    #cur.execute("insert into SERIES_PRICE values('2nd series','3000')")
    #cur.execute("insert into SERIES_PRICE values('3rd series','2500')")
    #cur.execute("insert into SERIES_PRICE values('4th series','2000')")
    #cur.execute("insert into SERIES_PRICE values('5th series','1500')")
    #cur.execute("select * from SERIES_PRICE")

    #cur.execute("create table DISCOUNT_COUPONS(Coupon_No int(1) primary key,Coupon_Name varchar(30), Discount Int(2)")
    #cur.execute("insert into DISCOUNT_COUPONS values(1,'cocod1','50')")
    #cur.execute("insert into DISCOUNT_COUPONS values(2,'cocod2','50')")
    #cur.execute("insert into DISCOUNT_COUPONS values(3,'cocod3','50')")
    #con.commit()
    
    if choice==1:
        print("""Select your sub-search option for concert details:
    a=Artist based search
    b=Age based search
    c=city based search
    d=Sort according to dates
    """)
        ch=input("Enter your sub-search option: ")
        
    if choice==2:
        print("""select your sub-search option for booking tickets
    e=search for seats
    f=price according to the series arrangement
    g=discount coupons
    """)
        ch=input("Enter your sub-search option: ")
        
    if choice==3:
        print("Exit")
        break
                     
    def Search_Artist():
        Available_Artists= ('Ariana Grande', 'Tom Jackson', 'Blackpink' , '5SOS', 'Xikers')
        print(Available_Artists)
        Artist_Name=input("enter Artist of your choice: ")
        cur.execute("select * from CONCERT_TICKETS where Artist=%a"%Artist_Name)
        Artistname=cur.fetchall()
        print("Artist_details=",Artistname)
    if ch.lower()=='a':
        Search_Artist()

    def SearchforSeats():
        Seats=int(input("enter the number of seats to book : "))
        x=("1:Ariana Grande","2:Tom Jackson","3:Blackpink","4:5SOS","5:Xikers")
        print("Show numbers Available : ",x)
        s=int(input("Enter Show no. of favourite artist : "))
        cur.execute("select Available_Seats from CONCERT_TICKETS where Show_No=%d"%s)
        T_S=cur.fetchone()
        print(T_S)
        seats_left=int(T_S[0])-Seats    
        query="update CONCERT_TICKETS set Available_Seats=%s where Show_No=%s"
        t=((seats_left-Seats),s)
        cur.execute(query,t)
        con.commit()
        if seats_left!=0:
            print("No.of seats left : ",seats_left)
        else:
            print("House full")
    if ch.lower()=='e':
            SearchforSeats()

    def Sort_Datewise():
        cur.execute("select * from CONCERT_TICKETS order by Show_Date")
        details=cur.fetchall()
        print("Details of concert datewise: ")
        for x in details:
            print(x)
    if ch.lower()=='d':
        Sort_Datewise()
    
    def Series_Price():
        series=("1st series","2nd series","3rd series","4th series","5th series")
        print(series)
        choose= input("choose the series you would like to book your seat in from above : ")
        cur.execute("select Price from SERIES_PRICE where series=%a"%choose)
        Price=cur.fetchall()
        for x in Price:
            print("PRICE=",x)
        Book_Seats=int(input("choose no. of seats to book: "))
        print("The Total cost of your booking is :",(Book_Seats * Price[0][0]))
    if ch.lower()=='f':
        Series_Price()

    def Search_City():
        Available_city= ("LA","Nashville","Delhi(NCR)","Texas","Vegas")
        print(Available_city)
        City=input("enter City of your choice: ")
        cur.execute("select * from CONCERT_TICKETS where Venue=%a"%City)
        Venue_City=cur.fetchall()
        print("Available Concert info=",Venue_City)
    if ch.lower()=='c':
        Search_City()
    

    def Age_Restriction():
        Age=int(input("enter your age please : "))
        if Age>=18:
            print("Available Concerts : 'Ariana Grande', 'Tom Jackson', 'Blackpink' , '5SOS', 'Xikers' ")
        elif Age<18:
            print("You are restricted to watch only :  'Tom Jackson', 'Blackpink', 'Xikers'  ")
        else:
            print("enter age : ")
    if ch.lower()=='b':
        Age_Restriction()
    

    def Discount_Coupons():
        Coupon =input("Do you have a discount coupon : ")
        if Coupon.upper()=='YES':
            Coupon_Starters=("Coupon Starters : **cod1,**cod2,**cod3")
            print(Coupon_Starters)
            Coupon_Name=input("enter your coupon_name: ")
            cur.execute("select * from DISCOUNT_COUPONS where Coupon_Name=%a"%Coupon_Name)
            CouponName=cur.fetchall()
            print("Coupon_Name=",CouponName)
            cur.execute("update SERIES_PRICE set Price= Price-Price*0.5")
            cur.execute("Select* from SERIES_PRICE")
            Discounted_Price= cur.fetchall()
            print("Discounted_Price = ", Discounted_Price)
        elif Coupon.upper()=='NO':
            Print("No Discounts Available Right Now !!! ")
        else:
            print("Enter a valid Answer : ")
    if ch.lower()=='g':
            Discount_Coupons()
        

    
    




            


        
        



    
    




