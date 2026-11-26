sentence = input("Enter a sentence: \n")

print("=======================================")
print("       DOCUMENT ANALYSIS REPORT        ")
print("=======================================")
print(f"Sentence: {sentence}")
print(f"Total characters: {len(sentence)}")

words = len(sentence.split())
vowels_count = 0
consonants_count = 0
digits_count = 0
spaces_count = 0
special_count = 0

vowels = "aeiouAEIOU"

for char in sentence:
    if char.isalpha():
        if char in vowels:
            vowels_count += 1
        else:
            consonants_count += 1
    elif char.isdigit():
        digits_count += 1
    elif char.isspace():
        spaces_count += 1
    else:
        special_count += 1

total_letters = vowels_count + consonants_count
vowel_percentage = (vowels_count / total_letters) * 100 if total_letters > 0 else 0

print("\n--- Character Breakdown ---")
print(f"{'Words:':<20} {words}")
print(f"{'Vowels:':<20} {vowels_count}")
print(f"{'Consonants:':<20} {consonants_count}")
print(f"{'Digits:':<20} {digits_count}")
print(f"{'Spaces:':<20} {spaces_count}")
print(f"{'Special characters:':<20} {special_count}")

print("\n--- Summary ---")
print(f"{'Total letters:':<20} {total_letters}")
print(f"{'Vowel percentage:':<20} {vowel_percentage:.1f}%")

print("\n=======================================")
print("Analysis Complete!")
print("=======================================")
