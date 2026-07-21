import pandas as pd

def roll_no(ls,b,spl,num):
     a = str(b).zfill(2)
     roll = str(num).zfill(4)
     return ls+a+spl+roll

def section(spl,sem,b):
     q = str(b).zfill(2)
     p = str(sem)
     return p+spl+q

print("="*15,"KESP INSTITUTIONS LIMITED","="*15)
print("##Password : kesp123")
psw = input("Enter Password : ")
psw = psw.upper()

if psw == "KESP123":
    print("-"*15,"VALID","-"*15)
    year = input("Enter Year of the Batch :")
    er = len(year)
    if er!= 4:
         print("-" * 15, "INVALID", "-" * 15)
         quit()
    
    ls = year[2:]
    print(" Choose Number for Departement :\n 1 - CSE Departement \n 2 - COM Departement \n 3 - DES Departement \n 4 - ECE Departement")
    d = int(input("Enter Departement Number :"))
    match d:
            case 1:
               print("-"*15,"Department of CSE","-"*15)
               print(" Choose Number for Specialization :\n 1 - CORE \n 2 - AI&ML \n 3 - AI&DS \n 4 - CBS")
               s = int(input("Enter Specialization Number :"))
               match s:
                    case 1:
                         spl = "CRE"
                    case 2:
                         spl = "AML"
                    case 3:
                         spl = "ADS"
                    case 4:
                         spl = "CBS"
                    case _:
                         print("Invalid")
                         quit()
            case 2:
               print("-"*15,"Department of COM","-"*15)
               print(" Choose Number for Specialization :\n 1 - GENERAL \n 2 - CA ")
               s = int(input("Enter Specialization Number :"))
               match s:
                    case 1:
                         spl = "COM"
                    case 2:
                         spl = "CCA"
                    case _:
                         print("Invalid")
                         quit()
            case 3:
               print("-"*15,"Department of DES","-"*15)
               print(" Choose Number for Specialization :\n 1 - GENERAL \n 2 - ANIMATION  ")
               s = int(input("Enter Specialization Number :"))
               match s:
                    case 1:
                         spl = "DES"
                    case 2:
                         spl = "ANI"
                    case _:
                         print("Invalid")
                         quit()
            case 4:
               print("-"*15,"Department of ECE","-"*15)
               print(" Choose Number for Specialization :\n 1 - GENRAL ECE  ")
               s = int(input("Enter Specialization Number :"))
               match s:
                    case 1:
                         spl = "ECE"
                    case _:
                         print("Invalid")
                         quit()


               
            case _:
                        spl =""
                        print("No More Departements")
                        print("-"*15,"In-VALID","-"*15)
                        quit()
    if d in[1,2,3,4]:  
          fname = input("Enter Faculty Name :")
          sem = int(input("Enter Semester :") )           
          b = int(input("Enter Batch  Number :"))
          l = section(spl,sem,b)
          roll_list = []
          file_name = input("Enter Excel File Name :")
          print("Sorce from :",file_name)
          df = pd.read_excel(file_name)
          total = len(df)
          for i in range(1,total+1):
               roll = roll_no(ls,b,spl,i)
               roll_list.append(roll)
          df["Roll No"] = roll_list
          df["Faculty"] = fname
          
          df["Section"] = l
          df["Semester"] = sem
          df["Batch"] = b

          print(df)

          print("\nWant to Generate file name or Manual typing : ")
          m = input("\nType Y (or) N: ")
          m=m.upper()
          if m == "Y":
               outfile = l+" Students"
          else:
               outfile=input("Enter a Name for the Output File :")
               
          
          print(f"Saved Excel File Name : {outfile}.xlsx")
          df.to_excel(outfile+".xlsx", index=False)
          

          print("Excel File Created Successfully")
                            

else:
    print("-"*15,"In-VALID","-"*15)
