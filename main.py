slam_book = {}

def add_entry():
    name = input("Enter friend's name: ").strip().title()
    if name in slam_book:
        print(f"Entry for {name} already exists. Use 'Update Entry' to modify.")
        return

    details = {}
    details['Nickname'] = input("Nickname: ")
    details['Favorite Color'] = input("Favorite Color: ")
    details['Hobbies'] = input("Hobbies (comma-separated): ").split(',')
    details['Ambition'] = input("Ambition: ")
    details['Message'] = input("Message for you: ")

    slam_book[name] = details
    print(f"Entry for {name} added successfully!")

def view_entry():
    name = input("Enter friend's name to view: ").strip().title()
    if name not in slam_book:
        print(f"No entry found for {name}.")
        return

    print(f"\n--- Details for {name} ---")
    for key, value in slam_book[name].items():
        if isinstance(value, list):
            print(f"{key}: {', '.join(value)}")
        else:
            print(f"{key}: {value}")
    print("------------------------")

def update_entry():
    name = input("Enter friend's name to update: ").strip().title()
    if name not in slam_book:
        print(f"No entry found for {name}.")
        return

    print(f"Updating entry for {name}. Leave blank to keep current value.")
    current_details = slam_book[name]

    nickname = input(f"Nickname ({current_details['Nickname']}): ")
    if nickname:
        current_details['Nickname'] = nickname

    fav_color = input(f"Favorite Color ({current_details['Favorite Color']}): ")
    if fav_color:
        current_details['Favorite Color'] = fav_color

    hobbies = input(f"Hobbies (comma-separated, current: {', '.join(current_details['Hobbies'])}): ")
    if hobbies:
        current_details['Hobbies'] = hobbies.split(',')

    ambition = input(f"Ambition ({current_details['Ambition']}): ")
    if ambition:
        current_details['Ambition'] = ambition

    message = input(f"Message for you ({current_details['Message']}): ")
    if message:
        current_details['Message'] = message

    print(f"Entry for {name} updated successfully!")
