#task1
# name = input("Enter your name: ")
# age = input("Enter your age: ")
# marks = input("Enter your marks: ")
# print("Minor") if int(age)< 18 else print("Adult")
# marks = int(marks)
# if marks>=90:
#     print("grade: A")
# elif marks>=75:
#     print("grade: B")
# elif marks>=50:
#     print("grade: C")
# else:
#     print("Fail")

#task2
# start = 1
# end =30

# while(start<=end ):
#     print("=> ",start)
#     start +=1

# i=1
# while(i<30):
#     i +=1
#     if i % 3:
#         continue
#     print(i)
  
# count=0
# for i in range(1, i+1):
#     if i % 3 == 0:
#         count +=1
# print("count:", count)


"""#Task3
text = input("Enter string: ")
num_characters = len(text)

vowels = "aeiouAEIOU"
num_vowels = sum(1 for char in text if char in vowels)

cleaned_text = text.replace(" ", "").lower()
is_palindrome = cleaned_text == cleaned_text[::-1]

print("Number of characters:", num_characters)
print("Number of vowels:", num_vowels)
print("Is palindrome:", is_palindrome)
"""

#task4

numbers = [12,8,3,24,64]

def get_largest(nums):
    return max(nums)

def get_sum(nums):
    return sum(nums)

largest = get_largest(numbers)
total = get_sum(numbers)

print("Largest number:", largest)
print("Sum of elements:", total)

#Task 5
#Task 6

