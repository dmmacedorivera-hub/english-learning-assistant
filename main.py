# AI DEVELOPMENT LOG
#
# Copilot Prompt 1:
## Help me plan a beginner-friendly Python English Learning Assistant with vocabulary, verbs, grammar quizzes, mistake review, and saved learning progress before writing the code.
# Copilot Prompt 2:
## Create the complete first version of English Learning Assistant in main.py with vocabulary practice, regular and irregular verbs, grammar quizzes, scoring, input validation, and JSON data storage.
# Copilot Prompt 3:
## Improve the application by adding difficulty levels, percentage scores, grammar explanations, encouraging messages, and the option to practice incorrect answers again. Test the new features and preserve saved progress.
# Copilot Prompt 4:
## Create a professional README.md for my English Learning Assistant project, including its purpose, main features, technologies, running instructions, difficulty levels, and future improvements.
# Copilot Prompt 5:
## Create a .gitignore file to exclude saved learning progress, the virtual environment, Python cache files, and environment configuration without modifying existing files.
# One problem or bug I encountered:
## I encountered a syntax error when I added the AI Development Log to my Python file.
# How I fixed it:
## I added the comment symbol (#) and separated the development log from the original Python code.
# One change I made myself without Copilot:
## I manually added three new vocabulary words: achievement, knowledge, and confidence, with their Spanish translations.
# One feature of my project that I am most proud of:
# I am most proud of the feature that allows students to review their mistakes and practice incorrect answers again.
#
# PROGRAM EXPLANATION
#
# 1. What does your program do?
# My program helps students learn English by practicing
# vocabulary, regular and irregular verbs, and grammar.
# It also saves progress and allows students to review
# their incorrect answers.
#
# 2. Explain two important functions in your program.
# The vocabulary practice function helps students
# translate English words into Spanish and checks
# their answers.
# The progress-saving function stores learning
# results in a JSON file so students can continue
# learning in future sessions.
#
# 3. What was one problem you encountered?
# I encountered a syntax error when adding my AI
# Development Log. I fixed it by using comment
# symbols to separate the text from the Python code.
#
# 4. What did Copilot help you with the most?
# Copilot helped me organize the program and create
# its main features. For example, it helped me add
# difficulty levels and a system to review mistakes.
#
"""A beginner-friendly English practice application for the terminal."""

import json
import random
from pathlib import Path


DATA_FILE = Path(__file__).with_name("learning_data.json")
DIFFICULTY_LEVELS = ("Beginner", "Intermediate", "Advanced")


# English words and their Spanish translations.
VOCABULARY = [
 {"english": "achievement", "spanish": "logro"},
    {"english": "knowledge", "spanish": "conocimiento"},
    {"english": "confidence", "spanish": "confianza"},   
     {"english": "apple", "spanish": "manzana"},
    {"english": "book", "spanish": "libro"},
    {"english": "bread", "spanish": "pan"},
    {"english": "breakfast", "spanish": "desayuno"},
    {"english": "brother", "spanish": "hermano"},
    {"english": "city", "spanish": "ciudad"},
    {"english": "clean", "spanish": "limpio"},
    {"english": "clothes", "spanish": "ropa"},
    {"english": "cold", "spanish": "frío"},
    {"english": "car", "spanish": "coche"},
    {"english": "day", "spanish": "día"},
    {"english": "family", "spanish": "familia"},
    {"english": "food", "spanish": "comida"},
    {"english": "friend", "spanish": "amigo"},
    {"english": "good", "spanish": "bueno"},
    {"english": "happy", "spanish": "feliz"},
    {"english": "house", "spanish": "casa"},
    {"english": "job", "spanish": "trabajo"},
    {"english": "learn", "spanish": "aprender"},
    {"english": "morning", "spanish": "mañana"},
    {"english": "music", "spanish": "música"},
    {"english": "night", "spanish": "noche"},
    {"english": "school", "spanish": "escuela"},
    {"english": "small", "spanish": "pequeño"},
    {"english": "speak", "spanish": "hablar"},
    {"english": "student", "spanish": "estudiante"},
    {"english": "thank you", "spanish": "gracias"},
    {"english": "water", "spanish": "agua"},
    {"english": "week", "spanish": "semana"},
    {"english": "welcome", "spanish": "bienvenido"},
    {"english": "advice", "spanish": "consejo", "difficulty": "Intermediate"},
    {"english": "borrow", "spanish": "pedir prestado", "difficulty": "Intermediate"},
    {"english": "crowded", "spanish": "abarrotado", "difficulty": "Intermediate"},
    {"english": "enough", "spanish": "suficiente", "difficulty": "Intermediate"},
    {"english": "health", "spanish": "salud", "difficulty": "Intermediate"},
    {"english": "improve", "spanish": "mejorar", "difficulty": "Intermediate"},
    {"english": "journey", "spanish": "viaje", "difficulty": "Intermediate"},
    {"english": "usually", "spanish": "normalmente", "difficulty": "Intermediate"},
    {"english": "although", "spanish": "aunque", "difficulty": "Advanced"},
    {"english": "challenge", "spanish": "desafío", "difficulty": "Advanced"},
    {"english": "community", "spanish": "comunidad", "difficulty": "Advanced"},
    {"english": "development", "spanish": "desarrollo", "difficulty": "Advanced"},
    {"english": "environment", "spanish": "medio ambiente", "difficulty": "Advanced"},
    {"english": "opportunity", "spanish": "oportunidad", "difficulty": "Advanced"},
    {"english": "reliable", "spanish": "confiable", "difficulty": "Advanced"},
    {"english": "responsibility", "spanish": "responsabilidad", "difficulty": "Advanced"},
]


# Each verb includes its base form, past simple, and past participle.
REGULAR_VERBS = [
    {"base": "ask", "past": "asked", "participle": "asked"},
    {"base": "call", "past": "called", "participle": "called"},
    {"base": "clean", "past": "cleaned", "participle": "cleaned"},
    {"base": "cook", "past": "cooked", "participle": "cooked"},
    {"base": "dance", "past": "danced", "participle": "danced"},
    {"base": "help", "past": "helped", "participle": "helped"},
    {"base": "jump", "past": "jumped", "participle": "jumped"},
    {"base": "like", "past": "liked", "participle": "liked"},
    {"base": "listen", "past": "listened", "participle": "listened"},
    {"base": "live", "past": "lived", "participle": "lived"},
    {"base": "look", "past": "looked", "participle": "looked"},
    {"base": "need", "past": "needed", "participle": "needed"},
    {"base": "open", "past": "opened", "participle": "opened"},
    {"base": "paint", "past": "painted", "participle": "painted"},
    {"base": "play", "past": "played", "participle": "played"},
    {"base": "start", "past": "started", "participle": "started"},
    {"base": "talk", "past": "talked", "participle": "talked"},
    {"base": "visit", "past": "visited", "participle": "visited"},
    {"base": "wait", "past": "waited", "participle": "waited"},
    {"base": "work", "past": "worked", "participle": "worked"},
]


IRREGULAR_VERBS = [
    {"base": "be", "past": "was/were", "participle": "been"},
    {"base": "become", "past": "became", "participle": "become"},
    {"base": "begin", "past": "began", "participle": "begun"},
    {"base": "break", "past": "broke", "participle": "broken"},
    {"base": "buy", "past": "bought", "participle": "bought"},
    {"base": "come", "past": "came", "participle": "come"},
    {"base": "do", "past": "did", "participle": "done"},
    {"base": "drink", "past": "drank", "participle": "drunk"},
    {"base": "eat", "past": "ate", "participle": "eaten"},
    {"base": "find", "past": "found", "participle": "found"},
    {"base": "get", "past": "got", "participle": "got/gotten"},
    {"base": "give", "past": "gave", "participle": "given"},
    {"base": "go", "past": "went", "participle": "gone"},
    {"base": "have", "past": "had", "participle": "had"},
    {"base": "know", "past": "knew", "participle": "known"},
    {"base": "make", "past": "made", "participle": "made"},
    {"base": "see", "past": "saw", "participle": "seen"},
    {"base": "take", "past": "took", "participle": "taken"},
    {"base": "think", "past": "thought", "participle": "thought"},
    {"base": "write", "past": "wrote", "participle": "written"},
]


GRAMMAR_QUESTIONS = [
    {
        "question": "Choose the correct article: I have ___ orange.",
        "options": {"A": "a", "B": "an", "C": "the", "D": "some"},
        "answer": "B",
        "explanation": "Use 'an' before a vowel sound.",
    },
    {
        "question": "She ___ from Spain.",
        "options": {"A": "am", "B": "are", "C": "is", "D": "be"},
        "answer": "C",
        "explanation": "Use 'is' with he, she, or it.",
    },
    {
        "question": "They ___ football every Saturday.",
        "options": {"A": "plays", "B": "play", "C": "playing", "D": "played"},
        "answer": "B",
        "explanation": "Use the base verb with 'they' in the present simple.",
    },
    {
        "question": "He ___ like coffee.",
        "options": {"A": "don't", "B": "doesn't", "C": "isn't", "D": "aren't"},
        "answer": "B",
        "explanation": "Use 'doesn't' to make a present simple negative with 'he'.",
    },
    {
        "question": "___ you speak English?",
        "options": {"A": "Do", "B": "Does", "C": "Are", "D": "Is"},
        "answer": "A",
        "explanation": "Use 'do' to form a present simple question with 'you'.",
    },
    {
        "question": "Yesterday, we ___ a film.",
        "options": {"A": "watch", "B": "watches", "C": "watched", "D": "watching"},
        "answer": "C",
        "explanation": "Use the past simple for a finished action in the past.",
    },
    {
        "question": "There ___ two chairs in the room.",
        "options": {"A": "is", "B": "are", "C": "am", "D": "be"},
        "answer": "B",
        "explanation": "Use 'there are' with plural nouns.",
    },
    {
        "question": "This bag is ___ than that one.",
        "options": {"A": "heavy", "B": "heavier", "C": "heaviest", "D": "more heavy"},
        "answer": "B",
        "explanation": "Short adjectives often form the comparative with '-er'.",
    },
    {
        "question": "My birthday is ___ July.",
        "options": {"A": "at", "B": "on", "C": "in", "D": "to"},
        "answer": "C",
        "explanation": "Use 'in' with months.",
    },
    {
        "question": "We ___ dinner when the phone rang.",
        "options": {"A": "had", "B": "were having", "C": "have", "D": "are having"},
        "answer": "B",
        "explanation": "Use past continuous for an action in progress when another happened.",
    },
    {
        "question": "I have lived here ___ 2020.",
        "options": {"A": "for", "B": "since", "C": "during", "D": "from"},
        "answer": "B",
        "explanation": "Use 'since' with the starting point in time.",
    },
    {
        "question": "You ___ wear a seat belt in a car.",
        "options": {"A": "should to", "B": "should", "C": "are", "D": "have"},
        "answer": "B",
        "explanation": "Use a modal verb such as 'should' directly before the base verb.",
    },
    {
        "question": "If it rains tomorrow, we ___ at home.",
        "options": {"A": "stay", "B": "stayed", "C": "will stay", "D": "would stayed"},
        "answer": "C",
        "explanation": "The first conditional uses 'if' + present, then 'will' + verb.",
    },
    {
        "question": "There isn't ___ milk in the fridge.",
        "options": {"A": "many", "B": "a few", "C": "much", "D": "several"},
        "answer": "C",
        "explanation": "Use 'much' with uncountable nouns in negative sentences.",
    },
    {
        "question": "This is the ___ restaurant in town.",
        "options": {"A": "good", "B": "better", "C": "best", "D": "more good"},
        "answer": "C",
        "explanation": "The superlative form of 'good' is 'best'.",
    },
    {
        "question": "The letters ___ every morning.",
        "options": {"A": "deliver", "B": "are delivered", "C": "delivered", "D": "are delivering"},
        "answer": "B",
        "explanation": "Use the present simple passive: 'are' + past participle.",
    },
    {
        "question": "She asked me where I ___.",
        "options": {"A": "live", "B": "lived", "C": "do live", "D": "am live"},
        "answer": "B",
        "explanation": "Reported speech commonly shifts the present tense back to the past.",
    },
    {
        "question": "I enjoy ___ books in the evening.",
        "options": {"A": "read", "B": "to read", "C": "reading", "D": "reads"},
        "answer": "C",
        "explanation": "The verb 'enjoy' is followed by a gerund (verb + '-ing').",
    },
    {
        "question": "You are coming with us, ___?",
        "options": {"A": "are you", "B": "aren't you", "C": "do you", "D": "don't you"},
        "answer": "B",
        "explanation": "A positive statement takes a negative question tag.",
    },
    {
        "question": "We missed the bus, ___ we walked to school.",
        "options": {"A": "because", "B": "so", "C": "although", "D": "but"},
        "answer": "B",
        "explanation": "Use 'so' to introduce a result.",
    },
]


def assign_difficulty(items, beginner_end, intermediate_end):
    """Label an ordered question list with progressively harder levels."""
    for index, item in enumerate(items):
        if index < beginner_end:
            item["difficulty"] = "Beginner"
        elif index < intermediate_end:
            item["difficulty"] = "Intermediate"
        else:
            item["difficulty"] = "Advanced"


# These verb and grammar lists are arranged from simpler to more challenging.
for verb_list in (REGULAR_VERBS, IRREGULAR_VERBS):
    assign_difficulty(verb_list, 7, 14)

assign_difficulty(GRAMMAR_QUESTIONS, 7, 14)

for word in VOCABULARY:
    word.setdefault("difficulty", "Beginner")


def show_header(title):
    """Print a simple, consistent section heading."""
    border = "=" * 58
    print(f"\n{border}\n  {title}\n{border}")


def normalize_answer(answer):
    """Ignore capitalization and extra spaces when comparing answers."""
    return " ".join(answer.casefold().split())


def get_items_for_level(items, difficulty):
    """Return items at or below the learner's selected difficulty."""
    selected_level = DIFFICULTY_LEVELS.index(difficulty)
    return [
        item
        for item in items
        if "difficulty" not in item
        or DIFFICULTY_LEVELS.index(item["difficulty"]) <= selected_level
    ]


def new_progress():
    """Create an empty progress record for a new learner."""
    return {
        "scores": {},
        "incorrect_answers": [],
        "custom_vocabulary": [],
        "difficulty": "Beginner",
    }


def load_progress():
    """Load saved scores and added vocabulary, or start with empty progress."""
    try:
        with DATA_FILE.open("r", encoding="utf-8") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        return new_progress()
    except json.JSONDecodeError as error:
        print(f"Could not read saved data ({error}). Starting with new progress.")
        return new_progress()
    except OSError as error:
        print(f"Could not open saved data ({error}). Starting with new progress.")
        return new_progress()

    if not isinstance(data, dict):
        print("Saved data has an unexpected format. Starting with new progress.")
        return new_progress()

    progress = new_progress()
    scores = data.get("scores", {})
    mistakes = data.get("incorrect_answers", [])
    custom_vocabulary = data.get("custom_vocabulary", [])
    difficulty = data.get("difficulty", "Beginner")

    if isinstance(scores, dict):
        progress["scores"] = scores
    else:
        print("Saved scores have an unexpected format; scores will start over.")

    if isinstance(mistakes, list):
        progress["incorrect_answers"] = mistakes
    else:
        print("Saved review list has an unexpected format; it will start empty.")

    if isinstance(custom_vocabulary, list):
        progress["custom_vocabulary"] = [
            item
            for item in custom_vocabulary
            if isinstance(item, dict)
            and isinstance(item.get("english"), str)
            and isinstance(item.get("spanish"), str)
        ]
    else:
        print("Saved vocabulary has an unexpected format; it will start empty.")

    if difficulty in DIFFICULTY_LEVELS:
        progress["difficulty"] = difficulty

    return progress


def save_progress(progress):
    """Save scores, mistakes, and user-added vocabulary as JSON."""
    try:
        with DATA_FILE.open("w", encoding="utf-8") as data_file:
            json.dump(progress, data_file, ensure_ascii=False, indent=2)
    except OSError as error:
        print(f"Could not save your progress: {error}")


def get_menu_choice():
    """Ask for a valid menu number."""
    while True:
        choice = input("\nChoose an option (1-10): ").strip()
        if choice in ("1", "2", "3", "4", "5", "6", "7", "8", "9", "10"):
            return choice
        print("Please enter a number from 1 to 10.")


def choose_difficulty(progress):
    """Set and save the learner's preferred difficulty."""
    show_header("Choose your difficulty")
    for number, level in enumerate(DIFFICULTY_LEVELS, start=1):
        print(f"  {number}. {level}")
    print(f"\nCurrent level: {progress['difficulty']}")

    while True:
        choice = input("Select a level (1-3): ").strip()
        if choice in ("1", "2", "3"):
            progress["difficulty"] = DIFFICULTY_LEVELS[int(choice) - 1]
            save_progress(progress)
            print(f"Difficulty set to {progress['difficulty']}.")
            return
        print("Please enter 1, 2, or 3.")


def get_question_count(maximum):
    """Ask how many questions to practice, within the available number."""
    while True:
        answer = input(
            f"How many questions? Enter a number from 1 to {maximum} "
            "(or press Enter for 10): "
        ).strip()
        if answer == "":
            return min(10, maximum)
        if answer.isdigit() and 1 <= int(answer) <= maximum:
            return int(answer)
        print(f"Please enter a whole number from 1 to {maximum}.")


def record_answer(
    progress,
    category,
    is_correct,
    question,
    user_answer,
    correct_answer,
    accepted_answers=None,
    options=None,
    explanation=None,
    save_mistake=True,
):
    """Update a category score and save incorrect answers for later review."""
    category_score = progress["scores"].setdefault(
        category, {"correct": 0, "attempted": 0}
    )
    category_score["attempted"] += 1
    if is_correct:
        category_score["correct"] += 1
    elif save_mistake:
        mistake = {
            "category": category,
            "question": question,
            "your_answer": user_answer,
            "correct_answer": correct_answer,
        }
        if accepted_answers:
            mistake["accepted_answers"] = accepted_answers
        if options:
            mistake["options"] = options
        if explanation:
            mistake["explanation"] = explanation
        progress["incorrect_answers"].append(mistake)


def show_session_results(correct_count, question_count, activity):
    """Show the session score, percentage, and an encouraging message."""
    percentage = (correct_count / question_count) * 100
    print(f"\n{activity} score: {correct_count}/{question_count}")
    print(f"Correct answers: {percentage:.0f}%")
    if percentage >= 90:
        print("Excellent work! You have a strong understanding.")
    elif percentage >= 70:
        print("Great progress! Keep practicing to build confidence.")
    else:
        print("Every attempt helps you learn. Review the answers and try again!")


def get_answer(prompt):
    """Get non-empty text from the learner."""
    while True:
        answer = input(prompt).strip()
        if answer:
            return answer
        print("Your answer cannot be blank. Please try again.")


def practice_vocabulary(progress):
    """Practice English-to-Spanish vocabulary."""
    words = get_items_for_level(
        VOCABULARY + progress["custom_vocabulary"], progress["difficulty"]
    )
    show_header(f"Vocabulary practice - {progress['difficulty']}")
    count = get_question_count(len(words))
    selected_words = random.sample(words, count)
    correct_count = 0

    print("Translate each English word into Spanish.")
    for word in selected_words:
        answer = get_answer(f"\n{word['english']}: ")
        correct_answer = word["spanish"]
        is_correct = normalize_answer(answer) == normalize_answer(correct_answer)
        record_answer(
            progress,
            "Vocabulary",
            is_correct,
            f"Translate '{word['english']}' into Spanish.",
            answer,
            correct_answer,
            accepted_answers=[correct_answer],
        )
        if is_correct:
            print("Correct!")
            correct_count += 1
        else:
            print(f"Not quite. The answer is: {correct_answer}")

    show_session_results(correct_count, count, "Vocabulary")
    save_progress(progress)


def practice_verbs(progress, verbs, category):
    """Practice the past simple form of regular or irregular verbs."""
    available_verbs = get_items_for_level(verbs, progress["difficulty"])
    show_header(f"{category} practice - {progress['difficulty']}")
    count = get_question_count(len(available_verbs))
    selected_verbs = random.sample(available_verbs, count)
    correct_count = 0

    print("Write the past simple form of each verb.")
    for verb in selected_verbs:
        answer = get_answer(f"\n{verb['base']}: ")
        correct_answer = verb["past"]
        accepted_answers = [part.strip() for part in correct_answer.split("/")]
        is_correct = normalize_answer(answer) in [
            normalize_answer(part) for part in accepted_answers
        ]
        record_answer(
            progress,
            category,
            is_correct,
            f"Write the past simple form of '{verb['base']}'.",
            answer,
            correct_answer,
            accepted_answers=accepted_answers,
        )
        if is_correct:
            print("Correct!")
            correct_count += 1
        else:
            print(
                f"The past simple is '{verb['past']}'. "
                f"The past participle is '{verb['participle']}'."
            )

    show_session_results(correct_count, count, category)
    save_progress(progress)


def grammar_quiz(progress):
    """Give a multiple-choice grammar quiz."""
    questions = get_items_for_level(GRAMMAR_QUESTIONS, progress["difficulty"])
    show_header(f"Grammar quiz - {progress['difficulty']}")
    count = get_question_count(len(questions))
    selected_questions = random.sample(questions, count)
    correct_count = 0

    print("Choose A, B, C, or D.")
    for item in selected_questions:
        print(f"\n{item['question']}")
        for letter, option in item["options"].items():
            print(f"  {letter}. {option}")

        while True:
            answer = normalize_answer(input("Your answer: ")).upper()
            if answer in item["options"]:
                break
            print("Please enter A, B, C, or D.")

        correct_letter = item["answer"]
        correct_option = item["options"][correct_letter]
        is_correct = answer == correct_letter
        correct_answer = f"{correct_letter}. {correct_option}"
        record_answer(
            progress,
            "Grammar",
            is_correct,
            item["question"],
            f"{answer}. {item['options'][answer]}",
            correct_answer,
            accepted_answers=[
                correct_letter,
                correct_option,
                correct_answer,
            ],
            options=item["options"],
            explanation=item["explanation"],
        )
        if is_correct:
            print("Correct!")
            correct_count += 1
        else:
            print(f"Correct answer: {correct_letter}. {correct_option}")
            print(item["explanation"])

    show_session_results(correct_count, count, "Grammar")
    save_progress(progress)


def review_incorrect_answers(progress):
    """Display previous incorrect answers and the correct responses."""
    mistakes = progress["incorrect_answers"]
    if not mistakes:
        show_header("Answer review")
        print("No incorrect answers to review. Great work!")
        return

    show_header(f"Answer review - {len(mistakes)} to revisit")
    for number, mistake in enumerate(mistakes, start=1):
        print(f"\n{number}. [{mistake['category']}] {mistake['question']}")
        print(f"   Your answer: {mistake['your_answer']}")
        print(f"   Correct answer: {mistake['correct_answer']}")
        explanation = get_mistake_explanation(mistake)
        if explanation:
            print(f"   Explanation: {explanation}")


def get_mistake_explanation(mistake):
    """Return a saved or older-format grammar explanation when available."""
    explanation = mistake.get("explanation", "")
    if explanation:
        return explanation
    if mistake.get("category") == "Grammar":
        correct_answer = mistake.get("correct_answer", "")
        if "(" in correct_answer and correct_answer.endswith(")"):
            return correct_answer.split("(", 1)[1][:-1]
    return ""


def get_mistake_options(mistake):
    """Get choices for a grammar mistake, including older saved mistakes."""
    options = mistake.get("options")
    if isinstance(options, dict) and options:
        return options
    if mistake.get("category") == "Grammar":
        for item in GRAMMAR_QUESTIONS:
            if item["question"] == mistake.get("question"):
                return item["options"]
    return None


def get_accepted_mistake_answers(mistake):
    """Get acceptable answer forms and support the original saved-data format."""
    accepted_answers = mistake.get("accepted_answers")
    if isinstance(accepted_answers, list) and accepted_answers:
        return accepted_answers

    correct_answer = mistake.get("correct_answer", "").split("(", 1)[0].strip()
    if mistake.get("category") == "Grammar" and ". " in correct_answer:
        letter, option = correct_answer.split(". ", 1)
        return [letter, option, correct_answer]
    return [part.strip() for part in correct_answer.split("/")]


def practice_incorrect_answers(progress):
    """Retry saved mistakes and remove only the ones answered correctly."""
    mistakes = progress["incorrect_answers"]
    if not mistakes:
        show_header("Practice incorrect answers")
        print("There are no incorrect answers to practice right now.")
        return

    show_header("Practice incorrect answers")
    count = get_question_count(len(mistakes))
    selected_indexes = set(random.sample(range(len(mistakes)), count))
    remaining_mistakes = []
    correct_count = 0

    for index, mistake in enumerate(mistakes):
        if index not in selected_indexes:
            remaining_mistakes.append(mistake)
            continue

        print(f"\n{mistake['question']}")
        options = get_mistake_options(mistake)
        if options:
            for letter, option in options.items():
                print(f"  {letter}. {option}")
            valid_answers = set(options)
            valid_answers.update(options.values())
            while True:
                answer = get_answer("Your answer: ")
                if normalize_answer(answer).upper() in options or any(
                    normalize_answer(answer) == normalize_answer(option)
                    for option in valid_answers
                ):
                    break
                print("Choose a letter or type one of the answers shown.")
        else:
            answer = get_answer("Your answer: ")

        accepted_answers = get_accepted_mistake_answers(mistake)
        normalized_accepted = {
            normalize_answer(item) for item in accepted_answers
        }
        is_correct = normalize_answer(answer) in normalized_accepted
        correct_answer = mistake["correct_answer"].split("(", 1)[0].strip()

        record_answer(
            progress,
            "Incorrect-answer practice",
            is_correct,
            mistake["question"],
            answer,
            correct_answer,
            save_mistake=False,
        )
        if is_correct:
            print("Correct! This answer has been removed from your review list.")
            correct_count += 1
        else:
            print(f"Not quite. The correct answer is: {correct_answer}")
            explanation = get_mistake_explanation(mistake)
            if explanation:
                print(f"Explanation: {explanation}")
            mistake["your_answer"] = answer

            if options:
                mistake["options"] = options
            mistake["accepted_answers"] = accepted_answers
            if explanation:
                mistake["explanation"] = explanation
            remaining_mistakes.append(mistake)

    progress["incorrect_answers"] = remaining_mistakes
    show_session_results(correct_count, count, "Incorrect-answer practice")
    save_progress(progress)


def add_vocabulary(progress):
    """Add and save a new English-Spanish vocabulary pair."""
    english_word = get_answer("\nEnter a new English word or phrase: ")
    spanish_translation = get_answer("Enter its Spanish translation: ")
    english_word = " ".join(english_word.split())
    spanish_translation = " ".join(spanish_translation.split())

    existing_words = VOCABULARY + progress["custom_vocabulary"]
    if any(
        normalize_answer(word["english"]) == normalize_answer(english_word)
        for word in existing_words
    ):
        print("That English word is already in the vocabulary list.")
        return

    progress["custom_vocabulary"].append(
        {
            "english": english_word,
            "spanish": spanish_translation,
            "difficulty": progress["difficulty"],
        }
    )
    save_progress(progress)
    print(
        f"Added '{english_word}' - '{spanish_translation}' "
        f"to {progress['difficulty']} vocabulary."
    )


def show_progress(progress):
    """Display the learner's scores for each activity."""
    scores = progress["scores"]
    show_header(f"Your progress - {progress['difficulty']}")
    if not scores:
        print("No scores yet. Try a practice activity to get started!")
        return

    total_correct = 0
    total_attempted = 0
    print("\nYour progress:")
    for category, score in scores.items():
        correct = score.get("correct", 0)
        attempted = score.get("attempted", 0)
        total_correct += correct
        total_attempted += attempted
        percentage = (correct / attempted * 100) if attempted else 0
        print(f"  {category:<28} {correct}/{attempted} ({percentage:.0f}%)")

    overall_percentage = (
        total_correct / total_attempted * 100 if total_attempted else 0
    )
    print(f"\n  Overall: {total_correct}/{total_attempted} ({overall_percentage:.0f}%)")
    print(f"  Added vocabulary: {len(progress['custom_vocabulary'])}")
    print(f"  Answers to review: {len(progress['incorrect_answers'])}")


def main():
    """Load saved data and run the main menu."""
    progress = load_progress()
    show_header("ENGLISH LEARNING ASSISTANT")
    print(f"Welcome! Current difficulty: {progress['difficulty']}")

    while True:
        show_header("Main menu")
        print("  PRACTICE")
        print("  1. English-Spanish vocabulary")
        print("  2. Regular verbs")
        print("  3. Irregular verbs")
        print("  4. Grammar quiz")
        print("  5. Review incorrect answers")
        print("  6. Practice incorrect answers again")
        print("\n  LEARNING")
        print("  7. Add new vocabulary")
        print("  8. View progress")
        print("  9. Change difficulty")
        print("  10. Save and exit")

        choice = get_menu_choice()
        if choice == "1":
            practice_vocabulary(progress)
        elif choice == "2":
            practice_verbs(progress, REGULAR_VERBS, "Regular verbs")
        elif choice == "3":
            practice_verbs(progress, IRREGULAR_VERBS, "Irregular verbs")
        elif choice == "4":
            grammar_quiz(progress)
        elif choice == "5":
            review_incorrect_answers(progress)
        elif choice == "6":
            practice_incorrect_answers(progress)
        elif choice == "7":
            add_vocabulary(progress)
        elif choice == "8":
            show_progress(progress)
        elif choice == "9":
            choose_difficulty(progress)
        else:
            save_progress(progress)
            print("\nYour progress is saved. Goodbye!")
            break


if __name__ == "__main__":
    main()