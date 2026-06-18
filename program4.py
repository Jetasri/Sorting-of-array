def sort_array(arr, choice):
    match choice:
        case 1:
            return sorted(arr)  # Ascending
        case 2:
            return sorted(arr, reverse=True)  # Descending
        case _:
            return "Invalid choice"
arr = [34, 12, 5, 67, 89, 1, 23]

choice = int(input("Enter 1 for Ascending, 2 for Descending: "))
result = sort_array(arr, choice)
print("Result:", result)
