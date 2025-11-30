while True:
    # Get input from user
    text = input("Enter a string: ").lower()
    
    # Define what counts as vowels
    vowels = "aeiou"
    vowel_count = 0
    consonant_count = 0

    # Find the length of the string
    length = len(text)

    
    for i in range(len(text)):  
        char = text[i]
        
        
        if char.isalpha():
            # Check if it's a vowel
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    
    print(f"Vowels: {vowel_count}")
    print(f"Consonants: {consonant_count}")

    while True:
        status = input("Press 1 to continue or 0 to exit: ")
        if status == "1":
            break
        elif status == "0":
            print("Program ends")
            exit()
        else:
            print("Invalid input")