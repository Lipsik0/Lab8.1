input_string = input("Введіть рядок слів: ")

words = input_string.split()

if not words:
    print("Рядок порожній.")
else:

    shortest_word = words[0]

    for word in words:
        if len(word) < len(shortest_word):
            shortest_word = word
            
    is_palindrome = (shortest_word == shortest_word[::-1])

    if is_palindrome:
        print(f"Найкоротше слово '{shortest_word}' є паліндромом.")
    else:
        print(f"Найкоротше слово '{shortest_word}' не є паліндромом.")