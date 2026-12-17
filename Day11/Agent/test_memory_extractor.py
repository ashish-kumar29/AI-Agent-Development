from memory_extractor import extract_memory

# memory = extract_memory("I am learning Python.","My current company expect me to learn this in 5 days otherwise i will be removed from the team")
# memory = extract_memory("What is current time","Currently it is 10 am")
memory = extract_memory("My password is XYZABC", "I never will need this password later")
print(memory)