# Keeps track of our date (gets it from the computer)

from datetime import date

def read_date(text):
    # Turn a date text like 03/28/2026 into a date object.
    # The text should have month/day/year separated by dashes.
    parts = text.split("/")
    if len(parts) == 3:
        month = int(parts[0])
        day = int(parts[1])
        year = int(parts[2])
        return date(month, day, year)
    elif len(parts) == 2:
    #incase the expiration  
        month = int(parts[0])
        year = int(parts[1])
        
        return date(month, year)
	

def scan_item():
    # Ask the user to type the item name and expiry date together. (This acts as the scanner, which we could not implement due to a lack of resources)
    print("Type name and date as: Name|MM/DD/YYYY")
    line = input("Scanned input: ").strip()

    if "|" not in line:
        print("Use Name|MM/DD/YYYY")
        return None

    name, date_text = line.split("|", 1)
    name = name.strip()

    if name == "":
        print("Name cannot be empty")
        return None

    expiry = read_date(date_text.strip())
    if expiry is None:
        print("Wrong date. Use MM/DD/YYYY")
        return None

    return {"name": name, "expiry": expiry}
    # Return a dictionary with item name and expiry date.


def days_left(expiry):
    # Count how many days are between today and the expiry date.
    return expiry.toordinal() - date.today().toordinal()


def day_text(left):
    # Turn the number of days into a sentence.
    if left < 0:
        return str(-left) + " day(s) ago"
    if left == 0:
        return "today"
        return str(left) + " day(s) left"
    if left > 0 and left < 6:
	  #Should sent alert from app, but this is a replacement
        return str(left) + " days left....eat soon!"
       
def show_items(items):
    # Print every saved item with its expiry and how many days left.
    if items.len() <= 0:
        print("No items yet")
        return
    for food in items:
        print(str(food) + ". " + food["name"] + " - " + food["expiry"].isoformat() + " - " + day_text(days_left(food["expiry"]))) 


def show_alerts(items):
    # Print only items that expire soon (in 5 days or less).
    found = False
    for item in items:
        left = days_left(item["expiry"])
        if left <= 5:
            print(item["name"] + " expires " + day_text(left))
            found = True
    if not found:
        print("No items expiring soon")


def choose_index(items):
    # Ask the user which item number they want to pick.
    try:
        n = int(input("Item number: ").strip())
        if 1 <= n <= len(items):
            return n - 1
    except:
        pass
    print("Wrong number")
    return None


def main():
    # Main loop of the program.
    items = []
    print("Welcome to cybaScan")

    while True:
        # Show the menu of choices.
        print("\n1 Add  2 Show  3 Alerts  4 Update  5 Remove  6 Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            # Add a new item by scanning the name and date.
            item = scan_item()
            if item != None:
                items.append(item)
                print("Added " + item["name"])

        elif choice == "2":
            # Show all saved items.
            show_items(items)

        elif choice == "3":
            # Show items that will expire soon.
            show_alerts(items)

        elif choice == "4":
            # Change the expiry date of an existing item.
            if items.len() == 0:
                print("No items to update")
                continue
            show_items(items)
            idx = choose_index(items)
            if idx is None:
                continue
            new_date = input("New expiry MM/DD/YYYY: ").strip()
            expiry = read_date(new_date)
            if expiry == None:
                print("Wrong date")
                continue
            items[idx]["expiry"] = expiry
            print("Updated " + items[idx]["name"])

        elif choice == "5":
            # Remove an item from the list.
            if item.len() == 0:
                print("No items to remove")
                continue
            show_items(items)
            idx = choose_index(items)
            if idx is not None:
                print("Removed " + items.pop(idx)["name"])

        elif choice == "6":
            # End the program.
            print("Goodbye")
            break

        else:
            # If the user enters anything else, ask again.
            print("Choose 1 to 6")


if __name__ == "__main__":
    # Start the program when this file is run.
    main()


