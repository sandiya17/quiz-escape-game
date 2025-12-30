from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = "secret-key"

# Questions pool (easy, medium, hard)
QUESTIONS = {
    "easy": [
        {"question": "I start with P and am a programming language", "answer": "python"},
        {"question": "I am a web browser by Google", "answer": "chrome"},
        {"question": "Capital of France", "answer": "paris"},
        {"question": "I am a fruit, red or green", "answer": "apple"},
        {"question": "I am the color of the sky on a clear day", "answer": "blue"},
        {"question": "I am the planet we live on", "answer": "earth"},
        {"question": "I have four legs and bark", "answer": "dog"},
        {"question": "I am the color of grass", "answer": "green"},
        {"question": "I am a season after winter", "answer": "spring"},
        {"question": "I am the largest mammal", "answer": "whale"},
        {"question": "I am used to write or draw", "answer": "pen"},
        {"question": "I am the main source of light in the day", "answer": "sun"},
        {"question": "I am frozen water", "answer": "ice"},
        {"question": "I am a day after Monday", "answer": "tuesday"},
        {"question": "I am used to call someone on the phone", "answer": "phone"},
        {"question": "I have keys but no locks", "answer": "piano"},
        {"question": "I am used to see in the dark", "answer": "lamp"},
        {"question": "I am an animal that hops", "answer": "frog"},
        {"question": "I am round and roll", "answer": "ball"},
        {"question": "I am a shape with three sides", "answer": "triangle"}
    ],
    "medium": [
        {"question": "I am the largest planet in the Solar System", "answer": "jupiter"},
        {"question": "I am the process of finding bugs in code", "answer": "debug"},
        {"question": "I am a markup language", "answer": "html"},
        {"question": "I am used to style HTML pages", "answer": "css"},
        {"question": "I am used to make web pages interactive", "answer": "javascript"},
        {"question": "I am a popular search engine", "answer": "google"},
        {"question": "I am the tallest mountain on Earth", "answer": "everest"},
        {"question": "I am a gas essential for breathing", "answer": "oxygen"},
        {"question": "I am the fastest land animal", "answer": "cheetah"},
        {"question": "I am the largest ocean", "answer": "pacific"},
        {"question": "I am a device to measure temperature", "answer": "thermometer"},
        {"question": "I am the smallest unit of life", "answer": "cell"},
        {"question": "I am a planet known as the red planet", "answer": "mars"},
        {"question": "I am a device to connect to the internet", "answer": "router"},
        {"question": "I am the chemical symbol for water", "answer": "h2o"},
        {"question": "I am a programming language used for iOS apps", "answer": "swift"},
        {"question": "I am a device used to store data", "answer": "harddisk"},
        {"question": "I am a branch of mathematics dealing with shapes", "answer": "geometry"},
        {"question": "I am a system used to locate places on Earth", "answer": "gps"},
        {"question": "I am the longest river in the world", "answer": "nile"}
    ],
    "hard": [
        {"question": "I am a Python web framework starting with F", "answer": "flask"},
        {"question": "I encrypt data using public key cryptography", "answer": "rsa"},
        {"question": "I am a sorting algorithm with divide and conquer", "answer": "quicksort"},
        {"question": "I am a database query language", "answer": "sql"},
        {"question": "I am a Python library for data science", "answer": "pandas"},
        {"question": "I am the smallest prime number", "answer": "two"},
        {"question": "I am a chemical element with symbol Fe", "answer": "iron"},
        {"question": "I am a celestial body orbiting a star", "answer": "planet"},
        {"question": "I am a graph algorithm to find shortest paths", "answer": "dijkstra"},
        {"question": "I am a Python framework for machine learning", "answer": "tensorflow"},
        {"question": "I am the art of hiding information in digital media", "answer": "steganography"},
        {"question": "I am a network protocol to securely browse the web", "answer": "https"},
        {"question": "I am a number that cannot be expressed as a fraction", "answer": "irrational"},
        {"question": "I am a system that converts source code to executable", "answer": "compiler"},
        {"question": "I am a cryptographic hash function by SHA", "answer": "sha256"},
        {"question": "I am a measure of central tendency in statistics", "answer": "median"},
        {"question": "I am the language primarily used for Android apps", "answer": "java"},
        {"question": "I am a type of neural network with feedback loops", "answer": "recurrent"},
        {"question": "I am a protocol for transferring files over the internet", "answer": "ftp"},
        {"question": "I am a Python data type to store key-value pairs", "answer": "dictionary"}
    ]
}

ATTEMPTS_PER_LEVEL = 6
TOTAL_LEVELS = 40

@app.route("/")
def home():
    return render_template("start.html")

@app.route("/start/<difficulty>")
def start(difficulty):
    session["difficulty"] = difficulty
    session["level"] = 0
    session["guessed_letters"] = []
    session["attempts_left"] = ATTEMPTS_PER_LEVEL

    # create levels randomly from the pool
    pool = QUESTIONS[difficulty]
    levels = []
    while len(levels) < TOTAL_LEVELS:
        levels.extend(random.sample(pool, len(pool)))
    session["questions"] = levels[:TOTAL_LEVELS]

    return redirect(url_for("game"))

def display_word(word, guessed):
    return " ".join([c if c in guessed else "_" for c in word])

@app.route("/game", methods=["GET", "POST"])
def game():
    if "level" not in session:
        return redirect(url_for("home"))

    level_index = session["level"]
    if level_index >= TOTAL_LEVELS:
        message = "🏆 You completed all levels! Congratulations!"
        session.clear()
        difficulty_image = f"{session.get('difficulty','easy')}1.jpg"
        return render_template("index.html", question="", word="", attempts=0, message=message, level=TOTAL_LEVELS, difficulty_image=difficulty_image)

    current = session["questions"][level_index]
    secret_word = current["answer"]
    guessed_letters = session.get("guessed_letters", [])
    attempts_left = session.get("attempts_left", ATTEMPTS_PER_LEVEL)
    message = ""

    if request.method == "POST":
        guess = request.form["guess"].lower()
        if len(guess) != 1 or not guess.isalpha():
            message = "Enter only one letter!"
        elif guess in guessed_letters:
            message = "You already guessed that letter!"
        else:
            guessed_letters.append(guess)
            if guess not in secret_word:
                attempts_left -= 1
                message = "Wrong guess!"
            else:
                message = "Correct guess!"

        session["guessed_letters"] = guessed_letters
        session["attempts_left"] = attempts_left

    word_display = display_word(secret_word, guessed_letters)

    # Use your current difficulty image names (easy1, medium1, hard1)
    difficulty = session.get("difficulty", "easy")  # 'easy', 'medium', or 'hard'
    difficulty_image = url_for('static', filename=f'difficulty/{difficulty}1.jpg')



    # check win or lose
    if "_" not in word_display:
        session["level"] += 1
        session["guessed_letters"] = []
        session["attempts_left"] = ATTEMPTS_PER_LEVEL
        message = f"🎉 Correct! Word was '{secret_word}'"
        return render_template("index.html",
                               question=current["question"],
                               word=word_display,
                               attempts=attempts_left,
                               message=message,
                               level=session["level"],
                               difficulty_image=difficulty_image)
    elif attempts_left <= 0:
        message = f"💀 Game Over! Word was '{secret_word}'"
        session.clear()

    return render_template("index.html",
                           question=current["question"],
                           word=word_display,
                           attempts=attempts_left,
                           message=message,
                           level=session["level"]+1,
                           difficulty_image=difficulty_image)

if __name__ == "__main__":
    app.run(debug=True)
