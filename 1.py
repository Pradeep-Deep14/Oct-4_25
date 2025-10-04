def python_knowledge_level(knowledge,projects,enthusiasm=0):
    if knowledge > 70 and (projects > 5 or enthusiasm >=8):
        return "You are a Python expert!"
    elif not knowledge > 50 or projects >=3:
        return "You are intermediate"
    else:
        return "Your are just getting started"
    
knowledge = 75
projects = 3
enthusiasm = 6

print(python_knowledge_level(knowledge,projects,enthusiasm))

#Output : You are intermediate