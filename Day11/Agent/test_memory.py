from memory import (
       create_database,
       save_memory,
       search_semantic_memory
)

create_database()
print("DB got created")
save_memory("Hi, I am Ashish",
            "Hi Ashish, How are you? I hope you are doing good!")
print("Message got saved")
save_memory("What is Dependency Injection",
            "Dependency Injection is a design pattern that makes a class to not create its dependency and dependency is provided to it automatically")
print("Message got saved")
results = search_semantic_memory("What is my name")
for result in results:
       print(result)