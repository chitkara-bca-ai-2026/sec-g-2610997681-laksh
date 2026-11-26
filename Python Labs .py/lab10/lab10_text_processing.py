print("======================================")
print("         TEXT PROCESSING TOOL         ")
print("======================================")
sentence = input("Enter a sentence: ")

print("\n--- Processing Results ---")
pos = int(input("Enter position for indexing: "))
print(f"Character at position {pos} : '{sentence[pos]}'")

start_idx = int(input("Enter start index for slicing : "))
end_idx = int(input("Enter end index for slicing   : "))
print(f"Sliced string [{start_idx}:{end_idx}]        : '{sentence[start_idx:end_idx]}'")

print(f"Uppercase                   : {sentence.upper()}")
print(f"Lowercase                   : {sentence.lower()}")

word_to_replace = input("Enter word to replace       : ")
replacement_word = input("Enter replacement word      : ")
print(f"After replace               : {sentence.replace(word_to_replace, replacement_word)}")
print(f"Length of sentence          : {len(sentence)}")

print("\n======================================")
print("Analysis Complete!")
print("======================================")