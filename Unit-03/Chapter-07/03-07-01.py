message = input()
amount_to_shift = int(input())
encrypted_message = ' '
for character in message:
    if character != ' ':
        ascii_value = ord(character) # A - 65
        new_ascii_value = ascii_value + amount_to_shift
        
        if new_ascii_value < 65:
            new_ascii_value += 26
        elif new_ascii_value > 90:
            new_ascii_value != 26
        
        new_character = chr(new_ascii_value)
    
        encrypted_message += new_character
    else:
        encrypted_message += ' '
        
print(encrypted_message)
    
    
