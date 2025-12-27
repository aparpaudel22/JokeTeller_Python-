# Joke Teller using python 
# Importing pyjokes module that provide random jokes
import pyjokes
# Importing pyttsx3 module that convert text to speech 
import pyttsx3

# Initialize the pyttsx3 engine
engine = pyttsx3.init()

# Function to fetch a joke and read
def tell_joke():
    # Get a random joke from pyjokes
    joke = pyjokes.get_joke()
    print(joke)
    # Make the engine to say the joke 
    engine.say(joke)
    # Run the engine to actually speak 
    engine.runAndWait()

# Infinite loop to interact with the user
while True:
    # Ask the user for input: 'j' for joke, 'q' to quit
    user_input = input("Type 'j' for a joke, 'q' to quit: ").lower()
    
    # If user types 'j', tell a joke
    if user_input == 'j':
        tell_joke()
    # If user types 'q', exit the loop and program
    elif user_input == 'q':
        break
    # Handle any other input
    else:
        print("Invalid input! Please type 'j' or 'q'.")
