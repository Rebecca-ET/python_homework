# Task 1: Hello
def greet(name):
  print ("Hello," + " " + name + "!")

greet("Hariti")


# Task 2: Greet with a Formatted String
def greet(name):
  name = "Hariti"
  print(f"Hello, {name}!") 

greet("Hariti")


# Task 3: Calculator
def calculate(x, y, operation="multiply"):
  try:
    match operation:
      case "multiply":
        print(x * y)
      case "divide":
        print(x / y)
      case "add":
        print(x + y)
      case "subtract":
        print(x - y)
      case "modulo":
        print(x % y)
      case "int_divide":
        print(x // y)
      case "power":
        print(x ** y)
  
  except ZeroDivisionError:
    print("You can't divide by 0!")

  except TypeError:
    print("You can't multiply those values!")
  
calculate("word", 2, "divide")


# Task 4: Data Type Conversion
def data_type_conversion(value,dataType):
  try:
    match dataType:
      case "int":
        print(int(value))
      case "float":
        print(float(value))
      case "str":
        print(str(value))
                
  except ValueError:
    print("You can't convert {value} into a {data_type}.")

data_type_conversion("13", "float")


# Task 5: Grading System, Using *args
def grade(*args):
  try:
    average = sum(args) / len(args)

    if average >= 90:
      print("A")
    elif average >= 80:
      print("B")
    elif average >= 70:
      print("C")
    elif average >= 60:
      print("D")
    else:
      print("F")
  except:
    print("Invalid data was provided")

grade(71, 69, 99)
    

# Task 6: Use a For Loop with a Range
def repeat(string, count):
  result = ""    # If you don't start with this, you will get UnboundLocalError. You need to start with an empty string.
  for i in range(count):
    result += string
    print(result)

repeat("food!", 4)


# Task 7: Student Scores, Using **kwargs
def student_scores(position, **kwargs):
  try: 
    if position == "best":
      best_student = max(kwargs, key=kwargs.get)
      print(best_student)
    elif position == "mean":
      average_score = sum(kwargs.values()) / len(kwargs)
      print(average_score)
    else:
      return "Invalid choice. Use 'best or 'mean'."
  except:
   print("Not enough information.")

student_scores("mean", ObesKenobes=95, MaceWindow=93, R2D2=100, YoDaBoss=100, PizzaTheHutt=85, LukeIAmYourFather=87, AniSimpkin=85, LeiaGend=94, QuiGoneRogue=88, HansomeSolo=89)
# Question 1: How can I make it so that more than one name pops up if two or more students tied for the top score?


# Task 8: Titleize, with String and List Operations
def titleize(text):
  little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]
  words = text.split()
  new_words = []
  for index, word in enumerate(words):
    # Always capitalize the first word or the last word
    if index == 0 or index == len(words) - 1:
      new_words.append(word.capitalize())
    # Middle words: Only capitalize if NOT one of the little words
    elif word.lower() in little_words:
      new_words.append(word.lower())
    else:
     new_words.append(word.capitalize())
  return " ".join(new_words)
  
print(titleize("the lord of the rings"))


# Task 9: Hangman, with more String Operations
def hangman(secret, guess):
  result = ""
  for char in secret:
    if char in guess:
      result += char
    else:
      result += "_"
  return result

print(hangman("onomatopoeia", "ab"))


# Task 10: Pig Latin, Another String Manipulation Exercise
def pig_latin(sentence):
  vowels = "aeiou"
  words = sentence.split()
  pig_latin_words = []
  for word in words:
    if word.startswith("qu"):
      # Move "qu" to the end and add "ay"
      pig_word = word[2:] + "quay"
    elif word[0] in vowels:
      # Starts with vowel
      pig_word = word + "ay"
    else:
      # Handle multiple consonants and special "qu" inside word
      i = 0
      while i < len(word) and word[i] not in vowels:
        # Check for "qu" consonant cluster
        if word[i:i+2] == "qu":
          i += 2
          break
        i += 1
      pig_word = word[i:] + word[:i] + "ay"
    pig_latin_words.append(pig_word)
  return " ".join(pig_latin_words)

english_sentence = "I want to sleep."
result = pig_latin(english_sentence.lower())
print(result)

# Question 2: Is it ok that I used print instead of return for tasks 1-7? 

# Question 3: Should I change the default indentation to 4 spaces? I set it at 2 for the previous intro course. 

# Question 4: Is there an extension like Prettier but for Python? 