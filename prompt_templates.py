'''
for prompt engineering: systematic variation instead of guessing.
This file:
Takes one base prompt
Automatically generates structured variations
Prints them out
Can be imported into other files (like CLI tester)
Its the prompt experiment generator.
'''

'''
PART 1 — The Function
def create_variations(base_prompt):
What this does:
Defines a function named create_variations
It accepts one input argument: base_prompt
base_prompt is just a string (text)
'''

def create_variations(base_prompt):
    templates = [
        base_prompt,
        base_prompt + "\nExplain step by step.",
        base_prompt + "\nUse bullet points.",
        base_prompt + "\nExplain like I am a beginner.",
        base_prompt + "\nGive real-world examples."
    ]
    return templates

if __name__ == "__main__":
    prompt = input("Base prompt: ")
    variations = create_variations(prompt)

    print("\nGenerated Variations:\n")
    for i, v in enumerate(variations, 1):
        print(f"{i}. {v}\n")


'''
PART 2 — The Execution Block
if __name__ == "__main__":
This means:
Only run this block if you execute this file directly
Do NOT run if imported into another file
This makes the file reusable.
'''

'''
enumerate() function is a built-in tool that adds a counter to an iterable (like a list, tuple, or string) and returns it as an enumerate object, which produces tuples containing both the index and the value of each item during iteration. This simplifies loops by removing the need for manually managing a counter variable. 
'''

