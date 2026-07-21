
import pandas as pd

def roll_no(ls, b, spl, num):
    a = str(b).zfill(2)
    roll = str(num).zfill(4)
    return ls + a + spl + roll

def section(spl, sem, b):
    q = str(b).zfill(2)
    p = str(sem)
    return p + spl + q


while True:
    try:
        print("=" * 15, "KESP INSTITUTIONS LIMITED", "=" * 15)
        print("##Password : kesp123")
        psw = input("Enter Password : ").upper()

        if psw != "KESP123":
            print("-" * 15, "INVALID", "-" * 15)
            continue

        print("-" * 15, "VALID", "-" * 15)

        year = input("Enter Year of the Batch : ")
        er = len(year)
        if er!= 4:
            print("-" * 15, "INVALID", "-" * 15)
            continue

        print("-" * 15, "VALID", "-" * 15)
        
        ls = year[2:]

        print("\nChoose Department:")
        print("1 - CSE Department")
        print("2 - COM Department")
        print("3 - DES Department")
        print("4 - ECE Department")

        d = int(input("Enter Department Number : "))

        match d:

            case 1:
                print("-" * 15, "Department of CSE", "-" * 15)
                print("""
1 - CORE
2 - AI&ML
3 - AI&DS
4 - CBS
""")
                s = int(input("Enter Specialization Number : "))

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
                        print("Invalid Specialization!")
                        continue

            case 2:
                print("-" * 15, "Department of COM", "-" * 15)
                print("""
1 - GENERAL
2 - CA
""")
                s = int(input("Enter Specialization Number : "))

                match s:
                    case 1:
                        spl = "COM"
                    case 2:
                        spl = "CCA"
                    case _:
                        print("Invalid Specialization!")
                        continue

            case 3:
                print("-" * 15, "Department of DES", "-" * 15)
                print("""
1 - GENERAL
2 - ANIMATION
""")
                s = int(input("Enter Specialization Number : "))

                match s:
                    case 1:
                        spl = "DES"
                    case 2:
                        spl = "ANI"
                    case _:
                        print("Invalid Specialization!")
                        continue

            case 4:
                print("-" * 15, "Department of ECE", "-" * 15)
                print("""
1 - GENERAL ECE
""")
                s = int(input("Enter Specialization Number : "))

                match s:
                    case 1:
                        spl = "ECE"
                    case _:
                        print("Invalid Specialization!")
                        continue

            case _:
                print("Invalid Department!")
                continue

        fname = input("Enter Faculty Name : ")
        sem = int(input("Enter Semester : "))
        b = int(input("Enter Batch Number : "))

        l = section(spl, sem, b)

        file_name = input("Enter Excel File Name : ")

        print("Source from :", file_name)

        df = pd.read_excel(file_name)

        total = len(df)

        roll_list = []

        for i in range(1, total + 1):
            roll = roll_no(ls, b, spl, i)
            roll_list.append(roll)

        df["Roll No"] = roll_list
        df["Faculty"] = fname
        df["Section"] = l
        df["Semester"] = sem
        df["Batch"] = b

        print(df)

        print("\nWant Generated File Name or Manual typing?")
        m = input("Type Y or N : ").upper()

        if m == "Y":
            outfile = l + " Students"
        else:
            outfile = input("Enter Output File Name : ")

        df.to_excel(outfile + ".xlsx", index=False)

        print(f"\nSaved Excel File Name : {outfile}.xlsx")
        print("Excel File Created Successfully!")

    except FileNotFoundError:
        print("Excel file not found!")

    except ValueError:
        print("Please enter valid numeric input!")

    except Exception as e:
        print("Error :", e)

    again = input("\nDo you want to generate another file? (y/n): ").lower()

    if again != "y":
        print("Thank You!")
        break
