


def run_dict_methods(name, my_dict):
    print(f"\n{'='*20} Processing {name} {'='*20}")
    print(f"Original Dictionary: {my_dict}")

    # 1. keys()
    print(f"\n1. keys(): {my_dict.keys()}")

    # 2. values()
    print(f"2. values(): {list(my_dict.values())}")

    # 3. items()
    print(f"3. items(): {list(my_dict.items())}")

    # 4. get()
    # Get the first key found to demonstrate
    first_key = list(my_dict.keys())[0]
    print(f"4. get('{first_key}'): {my_dict.get(first_key)}")
    print(f"   get('non_existent', 'default'): {my_dict.get('non_existent', 'default_value')}")

    # 5. setdefault()
    # Returns value if exists, else inserts and returns default
    val = my_dict.setdefault('new_key_default', 'default_set')
    print(f"5. setdefault('new_key_default', 'default_set'): {val}")
    print(f"   Dictionary after setdefault: {my_dict}")

    # 6. copy()
    new_dict = my_dict.copy()
    print(f"6. copy(): Created specific copy {new_dict}")

    # 7. update()
    my_dict.update({'updated_key': 'updated_value'})
    print(f"7. update({{'updated_key': 'updated_value'}}): {my_dict}")

    # 8. pop()
    # Remove the key we added with setdefault
    popped_val = my_dict.pop('new_key_default', None)
    print(f"8. pop('new_key_default'): {popped_val}")
    
    # 9. popitem()
    # Removes the last inserted item (which was 'updated_key')
    try:
        item = my_dict.popitem()
        print(f"9. popitem(): {item}")
    except KeyError:
        print("9. popitem(): Dictionary is empty")

    # 10. fromkeys()
    # Creates a new dictionary with keys from sequence and value set to value.
    # Note: This is a class method, but can be called on an instance. It returns a NEW dict.
    keys_list = ['a', 'b', 'c']
    from_keys_dict = dict.fromkeys(keys_list, 0) # Using dict class for clarity
    print(f"10. dict.fromkeys({keys_list}, 0): {from_keys_dict}")

    # 11. clear()
    my_dict.clear()
    print(f"11. clear(): {my_dict}")


# ==========================================
# Creating 10 Dictionaries with 4 Combinations
# Combinations:
# 1. Dict containing List of Dicts
# 2. Dict of Lists
# 3. Dict of Dicts
# 4. Dict of Dict of Lists
# ==========================================

# --- Combination 1: Dict containing List of Dicts ---
# Examples where the value is a list, and elements of that list are dictionaries.

dict_1 = {
    "employees": [
        {"id": 101, "name": "Alice", "role": "Dev"},
        {"id": 102, "name": "Bob", "role": "Tester"}
    ],
    "departments": [
        {"dept_id": "D1", "dept_name": "Engineering"},
        {"dept_id": "D2", "dept_name": "HR"}
    ]
}

dict_2 = {
    "products": [
        {"sku": "A123", "price": 10.5},
        {"sku": "B456", "price": 20.0}
    ],
    "discounts": [
        {"code": "SUMMER10", "amt": 10},
        {"code": "WELCOME5", "amt": 5}
    ]
}

dict_3 = {
    "school_classes": [
        {"class": "Math", "students": 30},
        {"class": "Science", "students": 25}
    ],
    "events": [
        {"event": "Sports Day", "date": "2023-01-01"}
    ]
}

# --- Combination 2: Dict of Lists ---
# Examples where values are simple lists.

dict_4 = {
    "lucky_numbers": [7, 14, 21, 28],
    "lottery_draws": [105, 202, 309]
}

dict_5 = {
    "temperatures_ny": [32, 33, 30, 31],
    "temperatures_la": [75, 78, 80, 79],
    "temperatures_chi": [20, 22, 19, 21]
}

dict_6 = {
    "todo_morning": ["Wake up", "Brush teeth", "Exercise"],
    "todo_evening": ["Read", "Sleep"]
}

# --- Combination 3: Dict of Dicts ---
# Examples where values are other dictionaries.

dict_7 = {
    "user_settings": {
        "theme": "dark",
        "notifications": "enabled"
    },
    "profile": {
        "username": "jdoe",
        "level": "admin"
    }
}

dict_8 = {
    "europe": {
        "germany": "berlin",
        "france": "paris"
    },
    "asia": {
        "japan": "tokyo",
        "india": "delhi"
    }
}

# --- Combination 4: Dict of Dict of Lists ---
# Examples where the value is a dictionary, and THAT dictionary contains lists.

dict_9 = {
    "project_a": {
        "tasks": ["design", "code", "test"],
        "milestones": ["alpha", "beta"]
    },
    "project_b": {
        "tasks": ["research", "report"],
        "milestones": ["draft", "final"]
    }
}

dict_10 = {
    "library_fiction": {
        "sci_fi": ["Dune", "Ender's Game"],
        "fantasy": ["Harry Potter", "Hobbit"]
    },
    "library_nonfiction": {
        "history": ["Sapiens", "Guns, Germs, and Steel"],
        "science": ["Cosmos", "Brief History of Time"]
    }
}

# Compile all dictionaries into a list to iterate
all_dicts = [dict_1, dict_2, dict_3, dict_4, dict_5, dict_6, dict_7, dict_8, dict_9, dict_10]
dict_names = [f"dict_{i}" for i in range(1, 11)]

# Execute methods on each
if __name__ == "__main__":
    print(f"Total Dictionaries Created: {len(all_dicts)}")
    for name, d in zip(dict_names, all_dicts):
        # We pass a deepcopy to the function so we default mess up the reference for any future use if needed,
        # but here we can just modify the object directly as per request.
        # However, since 'clear' is one of the methods, it will empty the dict.
        # Let's run it on the dict itself.
        run_dict_methods(name, d)
