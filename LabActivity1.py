def check_borrowing(overdue_books, status):
    if overdue_books == "yes":
        return "Not allowed: overdue books"
    elif status == "suspended":
        return "Not allowed: suspended account"
    else:
        return "Borrowing allowed"

count_allowed = 0

while True:
    
    name = input("Enter name: ")
    if name.lower() == "exit":
        break

    overdue = input("Have overdue books? (yes/no): ").lower()
    status = input("Status (active/suspended): ").lower()
    how_many = int(input("How many books to borrow?: "))

    result = check_borrowing(overdue, status)
    print(name, "-", result)

    if result == "Borrowing allowed":
      
        if how_many == 0:
            print("You did not ask for any books.")
        elif how_many > 3:
            print("Warning: Max 3 books only. You can borrow 3.")
            count_allowed = count_allowed + 1
        else:
            print("You can borrow", how_many, "book(s).")
            count_allowed = count_allowed + 1

    print('======================')

print("\nTotal students allowed to borrow:", count_allowed)


# 6.
# "Case-sensitive kasi si Python, kaya para sa kanya magkaiba ang 'Yes' at 'yes'. 
# Ginagamitan natin ng .lower() para maging lowercase lahat ng input, para kahit pa-capital o small letters i-type ng user, gagana pa rin nang tama."

# 7.
# "Kasi ang priority rule ay bawal mag-borrow kapag may overdue, kahit ano pa ang status ng account.
# Kapag inuna natin i-check yung status, baka makalusot pa yung active student kahit may overdue pala siya."

# 8.
# "Valid input naman ang 0, ibig sabihin lang wala silang kukunin na libro. 
# Sasabihan lang sila ng program na wala silang hiningi, hindi mag-e-error ang code, at hindi rin sila madadagdag sa count ng nakahiram.