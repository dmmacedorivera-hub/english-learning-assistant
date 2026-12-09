# English Learning Assistant

A beginner-friendly, command-line Python application for practicing English vocabulary, verbs, and grammar. Learners can review mistakes, track scores, and save custom English-Spanish vocabulary between sessions.

## Project Purpose and Motivation

The project provides a simple, accessible way for English learners to practice essential language skills in short sessions. Immediate feedback and saved progress help learners see what they know, revisit challenging questions, and continue learning at their own pace.

## Main Features

- English-to-Spanish vocabulary practice with built-in and user-added words.
- Regular and irregular verb practice for past simple forms, with past participles shown as reference.
- Multiple-choice grammar quizzes with explanations for incorrect answers.
- Beginner, Intermediate, and Advanced difficulty settings.
- Session scores, correct-answer percentages, and encouraging feedback.
- Review and retry incorrect answers; correctly retried items are removed from the review list.
- Persistent progress and custom vocabulary stored in JSON.
- Input validation and answers that ignore capitalization and extra whitespace.

## Technologies Used

- **Python 3**
- **Python standard library only**:
  - `json` for saving and loading learner data.
  - `random` for selecting practice questions.
  - `pathlib` for locating the data file.

No third-party packages are required.

## Installation and Running the Program

1. Install Python 3 if it is not already available.
2. Clone or download this repository.
3. Open a terminal in the project directory.
4. Run:

   ```bash
   python main.py
   ```

   On some systems, use:

   ```bash
   python3 main.py
   ```

The application runs in the terminal. It creates or updates `learning_data.json` in the same directory as `main.py`.

## Main Menu

Choose an option by entering its number:

| Option | Activity |
| --- | --- |
| 1 | Practice English-Spanish vocabulary |
| 2 | Practice regular verbs |
| 3 | Practice irregular verbs |
| 4 | Take a grammar quiz |
| 5 | Review incorrect answers |
| 6 | Practice incorrect answers again |
| 7 | Add new vocabulary |
| 8 | View progress |
| 9 | Change difficulty |
| 10 | Save progress and exit |

For practice activities, enter how many questions you want to answer. Press Enter to use the default of up to 10 questions. The program displays feedback as you go and shows a score and percentage at the end of each session.

## Difficulty Levels

Select a difficulty from the menu. The chosen level is saved and used the next time the application starts.

- **Beginner** focuses on foundational vocabulary, verbs, and grammar.
- **Intermediate** includes Beginner material and adds Intermediate items.
- **Advanced** includes material from all three levels.

The question banks are organized into these levels. Vocabulary added by the learner is assigned to the currently selected level. Older custom vocabulary without a saved level remains available at every level.

## Progress Tracking and JSON Data Storage

The application stores data in `learning_data.json`, next to `main.py`. The file contains:

- Scores and attempted-question totals for each activity.
- Incorrect answers and their correct answers for review.
- Custom English-Spanish vocabulary.
- The selected difficulty level.

The program loads this file when it starts and saves changes during practice, when vocabulary or difficulty is updated, and on exit. If the file does not exist, the application starts with fresh progress. If saved JSON cannot be read, it reports the issue and starts with fresh progress rather than stopping.

The JSON file can contain personal learning data. Avoid committing it to a public repository if you do not want to share that information.

## Error Handling and Testing

The application checks menu choices, difficulty selections, question counts, quiz options, and blank text input. It prompts again when input is invalid. File-reading and file-writing errors are reported in the terminal.

The program has been manually exercised through its practice activities, progress tracking, vocabulary entry, mistake review, and input validation. The repository does not currently include an automated test suite.

## Future Improvements

- Add more vocabulary, verb, and grammar material with clearer CEFR alignment.
- Offer Spanish-to-English practice and additional question formats.
- Add spaced repetition to schedule review of difficult items.
- Create an automated test suite.
- Explore a graphical interface while keeping the terminal version available.

## Author

**Dana Monserrath Macedo Rivera**
