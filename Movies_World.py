import matplotlib.pyplot as plt
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "Movie details.csv")

def Main_Menu():
    print('\n')
    print(85*'*')
    print('\t\t\t\t**********  MOVIE_WORLD.Com  **********')
    print(85*"*")
    print('*** Read CSV ***')
    print('1. Read Complete MOVIE CSV File...')
    print('2. Reading Complete CSV File Without Index...')
    print('3. Reading CSV File With Customize Index Name ...')
    print(85*"*")
    print(70*'=')
    print('*** Display Data ***')
    print('4. Production wise Movies Name...')
    print('5. Lead Actor Wise Movie Name...')    
    print('6. Genre Wise Movies Name...')
    print('7. Rating Wise Movies Name...')
    print('8. Verdict Wise Movies Name...')
    print('9. Year Wise Movies Name...')
    print(70*'=')
    print('*** Data Visualization ***')
    print('10. Production wise Movies Analysis-Bar Graph...')
    print("11. Genre wise Movies Analysis--- Line Chart")
    print("12. Rating wise Movies Analysis-Histogram")
    print(70*'=')
    print('*** Data Manipulation In The Records Of CSV File ***')
    print('13. Inserting A New Record...')
    print('14. Updating A Record...')
    print('15. Deleting A Record...')   
    print('16. Exit...')
    print(70*'*')

def readCSV():
    print('Reading Data From CSV File...')
    df = pd.read_csv(CSV_FILE)
    print(df)



def noIndex():
    print('Reading Data From CSV File Without Index Value...')
    df=pd.read_csv(CSV_FILE,index_col=0)
    print()
    print(df)

   
def assign_index():
    print('Reading Data From CSV File Without Index Value...')
    df=pd.read_csv(CSV_FILE,index_col='SN')
    print()
    print(df)


    
def display_Production_Movie():
    df=pd.read_csv(CSV_FILE)
    y=input("Enter production name:")
    print(y)
    count=0
    print(85*'=')
    print(y,"production has made following movies:-")
    print(85*'=')
    for i in range(len(df)):
        if df.loc[i,'Production']==y:
            count=count+1
            #print(df.loc[i, "Movie"],df.loc[i, "Production"])
            print("                  ",df.loc[i, "Movie"])
    print(85*'=')
    if count>0:
        print(y,"has made total",count,"Movies")
    else:
        print(y,"has not made any movies")
        
    print(85*'*')  
  

def leadActor_Movie():
    df=pd.read_csv(CSV_FILE)
    b=input("Enter Lead Actor Name:")
    count=0
    print(85*'*')
    print(b," has done work in following movies:-")
    print(85*'*')
    for i in range(len(df)):
        if df.loc[i,'Lead_actor']==b:
            count=count+1#2+1
            #print(df.loc[i, "Movie"],df.loc[i, "Production"])
            print("                  ",df.loc[i, "Movie"])
            #print("                  ",df.loc[i, "Production"])
   
    print(85*'*')
    if count>0:
        print(b,"has worked in total",count,"Movies")
    else:
        print(b,"has not worked in any movies")
        
    print(85*'*')

def genre_Movie():
    df=pd.read_csv(CSV_FILE)
    p=input("Enter Genre:")
    #print(p)
    count=0
    print(85*'*')
    print("Following Movies are" ,p)
    print(85*'*')
    for i in range(len(df)):
        if df.loc[i,'Genre']==p:
            count=count+1
            #print(df.loc[i, "Movie"],df.loc[i, "Year_release"])
            print("                  ",df.loc[i, "Movie"])
            #print("                  ",df.loc[i, "Production"])
    print(85*'*')
    if count>0:
        print(count,"movies are according genre wise",p)
    else:
        print("No found any movie according",p,"this genre wise")
    print(85*'*')

def rating_Movie():
    df=pd.read_csv(CSV_FILE)
    r=float(input("Enter Rating(1-5):"))
    #print(r)
    count=0
    print(85*'*')
    print("Following are the Movies that have been rated",r)
    print(85*'*')
    for i in range(len(df)):
        if df.loc[i,'Rating']==r:
            count=count+1
            #print(df.loc[i, "Movie"],df.loc[i, "Year_release"])
            print("                  ",df.loc[i, "Movie"])
            #print("                  ",df.loc[i, "Production"])
        
    print(85*'*')
    if count>0:
        print(count,"movies have been rated",r)
    else:
        print("No Data found")
    print(85*'*')

def verdict_Movie():
    df=pd.read_csv(CSV_FILE)
    k=input("Enter Verdict:")
    #print(k)
    count=0
    print(85*'*')
    print("Following movies are",k)
    print(85*'*')
    for i in range(len(df)):
        if df.loc[i,'Verdict']==k:
            count=count+1
        #print(df.loc[i, "Movie"],df.loc[i, "Year_release"])
            print("                  ",df.loc[i, "Movie"])
        #print("                  ",df.loc[i, "Production"])
    print(85*'*')
    if count>0:
        print(count,"movies are",k)
    else:
        print("No Data found")
    #print(count,"movies are",k)
    print(85*'*')
    
def year_Movie():
    df=pd.read_csv(CSV_FILE)
    m=int(input("Enter Year:"))
    #print(m)
    count=0
    print(85*'*')
    print("Following are the Movies released in",m)
    print(85*'*')
    for i in range(len(df)):
        if df.loc[i,'Year_release']==m:
            count=count+1
            #print(df.loc[i, "Movie"],df.loc[i, "Year_release"])
            print("                  ",df.loc[i, "Movie"])
            #print("                  ",df.loc[i, "Production"])
    print(85*'*')
    if count>0:
        print(count,"movies have been released in",m)
    else:
        print("No Data found")
        
    print(85*'*')
def bargraph_productionwise():
    df=pd.read_csv(CSV_FILE,index_col='SN')
    #new = df.groupby(['Production','Movie']).size()
    new = df.groupby(['Production']).size()
    print("              ",new)
    new.plot(kind='bar',color='c')
    #plt.grid(True)
    plt.title("Production wise Movies Analysis")
    plt.ylabel(" Production wise total Movies from 2008 to 2023 ")
    plt.xlabel("Production Name")
    plt.savefig("Production.pdf", 
            bbox_inches ="tight", 
            pad_inches = 1, 
            transparent = False, 
            facecolor ="c", 
            edgecolor ='w', 
            orientation ='landscape')
    plt.show()
    
def linechart_genrewise():
    df=pd.read_csv(CSV_FILE,index_col='SN')
    #new = df.groupby(['Production','Movie']).size()
    new = df.groupby(['Genre']).size()
    print("**********************************")
    print("Genre wise total Movies")
    print("**********************************")
    print(new)
    new.plot(kind='line',color='y')
    #plt.grid(True)
    plt.title("Genre wise Movies Analysis")
    plt.ylabel(" Genre wise total Movies from 2008 to 2023 ")
    plt.xlabel("Genre Name")
    plt.savefig("Genre.pdf", 
            bbox_inches ="tight", 
            pad_inches = 1, 
            transparent = False, 
            facecolor ="y", 
            edgecolor ='w', 
            orientation ='landscape')
    plt.show()

def  histogram_ratingwise():
    df=pd.read_csv(CSV_FILE,index_col='SN')
    new = df.groupby(['Rating']).size()
    print("**********************************")
    print("Rating wise total Movies")
    print("**********************************")
    print(new)
    x=df['Rating']
    print(x)
    #plt.xlim(1,6)
    #plt.ylim(1,30)
    plt.hist(x,bins=5,edgecolor='m',linewidth=2,linestyle='-',fill=False,hatch='o')
    plt.title("Rating wise Movies Analysis")
    plt.ylabel(" Rating wise movies frequecies from 2008 to 2013 ")
    plt.xlabel(" Movies Rating")
    plt.savefig("Rating.pdf", 
            bbox_inches ="tight", 
            pad_inches = 1, 
            transparent = False, 
            facecolor ="c", 
            edgecolor ='m',
            orientation ='landscape')
    plt.show()
def insert_record():
    df=pd.read_csv(CSV_FILE,index_col='SN')
    #cust=pd.DataFrame(df)
    #print(cust)
    while True:
        s_no=int(input("Enter Serial Number"))
        prod=input("Enter Production Name")
        mov=input("Enter Movie Name")
        genre=input("Enter genre Name")
        rating=float(input("enter rating"))
        lead_actor=input("Enter lead actor Name")
        year_release=int(input("enter year release"))
        budget=float(input("enter budget"))
        verdict=input("Enter verdict Name")
        lst=[prod,mov,genre,rating,lead_actor,year_release,budget,verdict]
        df.loc[s_no]=lst
        df.to_csv(CSV_FILE)
        print()
        print(df)
        print()
        print("New Movie Details Added..")    
        ch=input("Do you want to enter more records?(y/n)")
        if ch=='n':
            break
        else:
            #call function here
            print("***")
            insert_record()
def  update_record():
    df=pd.read_csv(CSV_FILE,index_col='SN')
    #cust=pd.DataFrame(df)
    #print(cust)    
    while True:
        s_no=int(input("Enter Serial Number"))
        print("Current Production Name is:",df.loc[s_no,"Production"])
        df.loc[s_no,"Production"]=input("Enter New Production Name: ")
        
        print("Current Movie Name is:",df.loc[s_no,"Movie"])
        df.loc[s_no,"Movie"]=input("Enter New Movie Name: ")
        
        print("Current Genre Name is:",df.loc[s_no,"Genre"])
        df.loc[s_no,"Genre"]=input("Enter New Genre Name: ")

        print("Current Rating  is:",df.loc[s_no,"Rating"])
        df.loc[s_no,"Rating"]=input("Enter New Rating: ")

        print("Current Lead Actor  is:",df.loc[s_no,"Lead_actor"])
        df.loc[s_no,"Lead_actor"]=input("Enter New Lead_actor Name: ")

        print("Current Year release :",df.loc[s_no,"Year_release"])
        df.loc[s_no,"Year_release"]=input("Enter New Year_release: ")

        print("Current Budget :",df.loc[s_no,"Budget"])
        df.loc[s_no,"Budget"]=input("Enter New Budget: ")
        
        print("Current Verdict :",df.loc[s_no,"Verdict"])
        df.loc[s_no,"Verdict"]=input("Enter New Verdict: ")
       
        df.to_csv(CSV_FILE)
        print()
        print(df)
        print()
        print("Movie Details Updated......")  
        ch=input("Do you want to update more records?(y/n)")
        if ch=='n':
            break
        else:
            #call function here
            print("***")
            update_record()
            
def deleteRecord():
    df=pd.read_csv(CSV_FILE,index_col='SN')
    while True:
        #cust=pd.DataFrame(df)
        a = int(input("Enter S_NO : "))
        df.drop(a,inplace=True)
        df.to_csv(CSV_FILE)
        print()
        print(df)
        print()
        print("Movie Details Removed...")
        ch=input("Do you want to delete more records?(y/n)")
        if ch=='n':
            break
        else:
            #call function here
            print("***")
            deleteRecord()
  
    
while True:
    Main_Menu()
    ch = input('Enter Your Choice : ')
    if ch=='1':
        readCSV()
    elif ch=='2':
        noIndex()
    elif ch=='3':
        assign_index()
    elif ch=='4':
        display_Production_Movie()
    elif ch=='5':
        leadActor_Movie()
    elif ch=='6':
        genre_Movie()
    elif ch=='7':
        rating_Movie()
    elif ch=='8':
        verdict_Movie()
    elif ch=='9':
        year_Movie()        
    elif ch=='10':
        bargraph_productionwise()
    elif ch=='11':
        linechart_genrewise()
    elif ch=='12':
        histogram_ratingwise()
        
    elif ch=='13':
        insert_record()
    elif ch=='14':
         update_record()         
    elif ch=='15':
         deleteRecord()         
    elif ch=='16':
        print("THANK YOU FOR VISITING MOVIES_WORLD.COM")
        break
    else:
        print('\n*** Enter a Valid Choice ***')
    
