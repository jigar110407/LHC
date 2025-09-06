import random

# -------------------------------
# 50 Python Questions
# -------------------------------
QUESTIONS = [
    {"question": "Which of the following is a valid Python data type?", "options": ["integer64", "number", "list", "character"], "answer": 2, "explanation": "Python has a built-in 'list' type; the others are not standard Python data types."},
    {"question": "In Python, lists are immutable.", "options": ["True", "False"], "answer": 1, "explanation": "Lists are mutable; tuples are immutable."},
    {"question": "What is the output of len({'a':1,'b':2,'c':3})?", "options": ["3", "6", "1", "Error"], "answer": 0, "explanation": "len(dict) returns the number of keys. There are 3 keys."},
    {"question": "Which keyword is used to handle exceptions in Python?", "options": ["catch", "except", "final", "rescue"], "answer": 1, "explanation": "Python uses try/except/finally; 'except' handles exceptions."},
    {"question": "Which method adds an element to the end of a list?", "options": ["append()", "add()", "push()", "insert()"], "answer": 0, "explanation": "list.append(x) adds x to the end of the list."},
    {"question": "Which of these is the correct file extension for Python files?", "options": [".py", ".pyt", ".pt", ".python"], "answer": 0, "explanation": "Python source files use the .py extension."},
    {"question": "What is the output of 2**3?", "options": ["6", "8", "9", "Error"], "answer": 1, "explanation": "The ** operator means exponentiation. 2**3 = 8."},
    {"question": "Which function is used to get the length of a list?", "options": ["size()", "length()", "len()", "count()"], "answer": 2, "explanation": "len() returns the number of items in an object."},
    {"question": "Which keyword is used to define a function in Python?", "options": ["function", "def", "define", "func"], "answer": 1, "explanation": "Python uses 'def' to define functions."},
    {"question": "Which operator is used for floor division in Python?", "options": ["/", "//", "%", "**"], "answer": 1, "explanation": "// is used for floor division (integer division)."},
    {"question": "What is the output of bool(0)?", "options": ["True", "False"], "answer": 1, "explanation": "0 is considered False in Python's boolean context."},
    {"question": "Which of the following is a Python tuple?", "options": ["[1,2,3]", "{1,2,3}", "(1,2,3)", "<1,2,3>"], "answer": 2, "explanation": "Tuples are defined using parentheses ( )."},
    {"question": "Which keyword is used to create a class in Python?", "options": ["object", "define", "class", "struct"], "answer": 2, "explanation": "Python uses the 'class' keyword to define classes."},
    {"question": "How do you start a comment in Python?", "options": ["//", "#", "/*", "--"], "answer": 1, "explanation": "Python comments start with #."},
    {"question": "What does the 'break' statement do in Python?", "options": ["Ends the program", "Exits the loop", "Skips current iteration", "None"], "answer": 1, "explanation": "'break' immediately exits the loop."},
    {"question": "What is the default value of 'end' in the print() function?", "options": ["\\n", "space", "None", "\\t"], "answer": 0, "explanation": "By default, print() ends with a newline (\\n)."},
    {"question": "What is the correct way to declare a variable in Python?", "options": ["int x = 10", "x = 10", "declare x = 10", "dim x = 10"], "answer": 1, "explanation": "Python variables are declared by simple assignment."},
    {"question": "Which of the following is NOT a Python keyword?", "options": ["lambda", "yield", "var", "with"], "answer": 2, "explanation": "'var' is not a Python keyword."},
    {"question": "Which built-in function returns the absolute value?", "options": ["abs()", "absolute()", "fabs()", "math.abs()"], "answer": 0, "explanation": "abs() returns the absolute value."},
    {"question": "What will 10 % 3 return?", "options": ["3", "1", "0", "10"], "answer": 1, "explanation": "% returns remainder. 10 % 3 = 1."},
    {"question": "What is the correct syntax to import a module?", "options": ["include module", "import module", "require module", "#import module"], "answer": 1, "explanation": "Use 'import module' to include modules."},
    {"question": "What will print(type(10)) display?", "options": ["<class 'int'>", "int", "number", "integer"], "answer": 0, "explanation": "type(10) returns <class 'int'>."},
    {"question": "Which of these is used to read input from user?", "options": ["scan()", "input()", "get()", "read()"], "answer": 1, "explanation": "input() reads user input as a string."},
    {"question": "What does None represent in Python?", "options": ["0", "False", "No value", "Empty string"], "answer": 2, "explanation": "None is a special value representing 'no value'."},
    {"question": "Which data type is returned by range() in Python 3?", "options": ["list", "tuple", "range object", "array"], "answer": 2, "explanation": "range() returns a range object in Python 3."},
    {"question": "Which is the correct syntax to open a file for writing?", "options": ["open('file.txt', 'r')", "open('file.txt')", "open('file.txt', 'w')", "write('file.txt')"], "answer": 2, "explanation": "Mode 'w' opens file for writing."},
    {"question": "What is the output of 3 * 'Hi'?", "options": ["HiHiHi", "Error", "Hi3", "3Hi"], "answer": 0, "explanation": "String * n repeats the string n times."},
    {"question": "Which keyword is used to create a generator in Python?", "options": ["yield", "return", "generate", "iterator"], "answer": 0, "explanation": "'yield' is used to create generators."},
    {"question": "Which function converts a string to an integer?", "options": ["str()", "int()", "float()", "eval()"], "answer": 1, "explanation": "int() converts a string to an integer."},
    {"question": "Which method removes the last element from a list?", "options": ["pop()", "remove()", "delete()", "clear()"], "answer": 0, "explanation": "pop() removes and returns the last element by default."},
    {"question": "What is the output of bool('False')?", "options": ["False", "True"], "answer": 1, "explanation": "Non-empty strings are True in Python."},
    {"question": "What will print(10//3) display?", "options": ["3.33", "3", "4", "3.0"], "answer": 1, "explanation": "// is floor division. 10//3 = 3."},
    {"question": "Which statement is used to skip an iteration in a loop?", "options": ["pass", "break", "skip", "continue"], "answer": 3, "explanation": "'continue' skips the current iteration."},
    {"question": "Which of the following is a mutable data type?", "options": ["tuple", "string", "list", "frozenset"], "answer": 2, "explanation": "Lists are mutable; tuples, strings, and frozensets are immutable."},
    {"question": "Which function returns the largest value?", "options": ["max()", "biggest()", "largest()", "high()"], "answer": 0, "explanation": "max() returns the largest value in an iterable."},
    {"question": "What is the output of 2 == 2.0?", "options": ["True", "False"], "answer": 0, "explanation": "2 and 2.0 are considered equal in Python."},
    {"question": "Which of these creates an empty set?", "options": ["{}", "set()", "[]", "()"], "answer": 1, "explanation": "set() creates an empty set; {} creates an empty dict."},
    {"question": "What is the output of type([])?", "options": ["list", "<class 'list'>", "array", "sequence"], "answer": 1, "explanation": "type([]) returns <class 'list'>."},
    {"question": "Which method is used to convert a string to lowercase?", "options": ["tolower()", "lowercase()", "lower()", "downcase()"], "answer": 2, "explanation": "lower() converts a string to lowercase."},
    {"question": "Which operator is used for logical AND?", "options": ["&", "and", "&&", "All of the above"], "answer": 1, "explanation": "Python uses 'and' for logical AND."},
    {"question": "Which exception is raised for division by zero?", "options": ["ZeroError", "ArithmeticError", "ZeroDivisionError", "MathError"], "answer": 2, "explanation": "ZeroDivisionError is raised when dividing by zero."},
    {"question": "What is the output of 5 != 5?", "options": ["True", "False"], "answer": 1, "explanation": "5 is equal to 5, so != returns False."},
    {"question": "Which module is used for random numbers?", "options": ["random", "math", "statistics", "numbers"], "answer": 0, "explanation": "The 'random' module provides random number functions."},
    {"question": "Which of the following is not a core data type?", "options": ["dictionary", "class", "tuple", "list"], "answer": 1, "explanation": "Class is a user-defined type, not a core data type."},
    {"question": "What will print(3 > 2 and 2 > 1) output?", "options": ["True", "False"], "answer": 0, "explanation": "Both conditions are True, so result is True."},
    {"question": "What is the keyword to define an anonymous function?", "options": ["lambda", "anon", "func", "def"], "answer": 0, "explanation": "lambda defines anonymous functions."},
    {"question": "Which function returns the sum of elements?", "options": ["sum()", "add()", "total()", "combine()"], "answer": 0, "explanation": "sum() returns the sum of elements in an iterable."},
    {"question": "What is the default base for int() conversion?", "options": ["2", "8", "10", "16"], "answer": 2, "explanation": "Default base for int() is 10 (decimal)."},
    {"question": "Which method is used to add multiple elements to a list?", "options": ["append()", "extend()", "insert()", "addAll()"], "answer": 1, "explanation": "extend() adds multiple elements to a list."},
    {"question": "Which function gives the memory address of an object?", "options": ["addr()", "mem()", "id()", "address()"], "answer": 2, "explanation": "id() returns the memory address of an object."}
]

# -------------------------------
# Quiz Functions
# -------------------------------
def show_question(q, index):
    print(f"\nQuestion {index + 1}: {q['question']}")
    for i, option in enumerate(q["options"], start=1):
        print(f"  {i}. {option}")

def get_user_choice(num_options):
    while True:
        try:
            choice = int(input(f"Enter your choice (1-{num_options}): "))
            if 1 <= choice <= num_options:
                return choice - 1
            else:
                print(f"Invalid input. Enter a number between 1 and {num_options}.")
        except ValueError:
            print("Invalid input. Enter a number.")

def main():
    print("=== Python Quiz (50 Questions) ===")
    print("You will get instant feedback and a review at the end.\n")
    
    random.shuffle(QUESTIONS)  # shuffle questions
    
    score = 0
    responses = []
    
    for idx, q in enumerate(QUESTIONS):
        show_question(q, idx)
        choice = get_user_choice(len(q["options"]))
        responses.append(choice)
        
        if choice == q["answer"]:
            print("\n✅ Correct!")
            score += 1
        else:
            print("\n❌ Incorrect.")
        
        print(f"Explanation: {q['explanation']}")
        print("-" * 40)
    
    print("\n=== Quiz Completed! ===")
    print(f"Your Score: {score} / {len(QUESTIONS)}")
    
    print("\n=== Review of Your Answers ===")
    for idx, q in enumerate(QUESTIONS):
        user_ans = q["options"][responses[idx]]
        correct_ans = q["options"][q["answer"]]
        result = "Correct" if responses[idx] == q["answer"] else "Incorrect"
        print(f"\nQ{idx + 1}: {q['question']}")
        print(f"Your Answer: {user_ans}")
        print(f"Correct Answer: {correct_ans}")
        print(f"Result: {result}")
        print(f"Explanation: {q['explanation']}")
    
    print("\nThank you for playing!")

if __name__ == "__main__":
    main()
