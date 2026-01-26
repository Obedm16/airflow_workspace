def decorator_example(original_function):
    def wrapper():
        print("Do something before the original function is called.")
        original_function()
        print("Do something after the original function is called.")
    return wrapper




# original function definition
@decorator_example
def say_hello():
      print("Hello! (from original function)")
#Original Function call
say_hello()