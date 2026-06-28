import argparse
import json

def SaveToFile(expenses):
    with open("expenses.json","w") as file:
        json.dump(expenses,file)

def LoadFileContents():
    try:
        with open("expenses.json","r") as file:
            expenses=json.load(file)
    except FileNotFoundError:
        expenses=[]
    return expenses

parser=argparse.ArgumentParser()
subparsers= parser.add_subparsers(dest="command")
add_parser=subparsers.add_parser("add")
add_parser.add_argument("--amount",type=float,required=True)
add_parser.add_argument("--category",
                        choices=[
                            "Food",
                            "Travels",
                            "Education",
                            "Bills"
                        ], required=True
                        )
add_parser.add_argument("--description",default="None")

subparsers.add_parser("view")

delete_parser=subparsers.add_parser("delete")
delete_parser.add_argument("--id",type=int,required=True)


args=parser.parse_args()

if args.command == "add":
    print("Amount:",args.amount)
    print("Category:",args.category)
    print("Description:",args.description)
    expenses=LoadFileContents()
    if args.description.strip() == "":
        print("Error: Description cannot be empty.")
        exit()

    if args.amount>0:
       expenses.append(
            {
              "Amount":args.amount,
              "Category":args.category,
              "Description":args.description
            }
        )
       SaveToFile(expenses)
    else:
        print("Invalid input.")


elif args.command == "view":
    data=LoadFileContents()
    if not data:
        print("No expenses found.")
    else:
        count=1
        for item in data:
            print(f"Expense #{count}")
            print("-"*20)
            print(f"Amount: {item['Amount']}")
            print(f"Category: {item['Category']}")
            print(f"Description: {item['Description']}")
            print()
            count+=1


elif args.command == "delete":
    data=LoadFileContents()
    total=len(data)
    if not data:
        print("No expenses found.")
    elif args.id>0 and args.id<= total:
        count=args.id
        count-=1
        del data[count]
        SaveToFile(data)
    else:
        print("Invalid id")

    