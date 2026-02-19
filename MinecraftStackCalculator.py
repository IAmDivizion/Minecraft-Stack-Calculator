def get_int(prompt, valid_options=None):
    while True:
        value = input(prompt).strip()
        if value.isdigit():
            value = int(value)
            if valid_options is None or value in valid_options:
                return value
        print("Invalid input. Please try again.")
while True:
    while (conversion_type := input("1. Items to stacks\n2. Stacks to items\n>")) not in ("1", "2"):
        print("Invalid input. Please try again.")

    if conversion_type == "1":
        stack_size = get_int("Stack size (16 or 64) > ", (16, 64))
        number_of_items = get_int("Number of items >")

        result_stack = number_of_items // stack_size
        result_extra = number_of_items % stack_size

        print(f"Full stacks: {result_stack}, Remaining items: {result_extra}")

    else:
        stack_size = get_int("Stack size (16 or 64) > ", (16, 64))
        number_of_stacks = get_int("Number of stacks >")
        extra_items = get_int("Extra items >")

        result_items = number_of_stacks * stack_size + extra_items
        print(f"Total items: {result_items}")

    if (again := input("Do you want to convert again? (y/n) > ").lower()) not in ("y", ""):
        print("Goodbye!")
        break