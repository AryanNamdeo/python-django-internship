# Smart Menu Selector using match-case
def food_menu(choice):
    match choice:
        case "pizza":
            print("₹250")
        case "burger":
            print("₹150")
        case "coffee":
            print("₹100")
        case _:
            print("Item not available")


# Test the function
food_menu("pizza")
food_menu("burger")
food_menu("coffee")
food_menu("tea")