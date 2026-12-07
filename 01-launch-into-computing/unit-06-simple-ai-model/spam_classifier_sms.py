"""SMS spam classifier, adapted from the tutor's spam_classifier.py.

What the tutor's version does
    It trains a Naive Bayes model on five hand-written emails and classifies one test
    email. Five examples are enough to show the steps, but not enough to measure how
    well the model works.

What this version adds
    1. A real public dataset: the UCI SMS Spam Collection (5,574 labelled SMS messages).
    2. A train/test split: 80% of the messages train the model, and 20% are kept back.
       The model never sees the test messages during training, so the test shows how it
       performs on new messages.
    3. Evaluation: accuracy, precision, recall and the confusion matrix.
    4. A second model (logistic regression) for comparison, and a simple baseline.

Where the "AI" is
    No spam rule is written by hand in this file. The model learns from the labelled
    examples how strongly each word indicates spam (supervised machine learning).
    Compare the tutor's emailClassifier.js, which uses a fixed keyword list.

Run:   python3 spam_classifier_sms.py
Needs: scikit-learn, pandas   (pip install scikit-learn pandas)
"""

# --- Imports -------------------------------------------------------------------------

# pathlib builds the path to the data file, relative to this script, on any OS.
from pathlib import Path

# pandas reads the tab-separated data file into a table (a "DataFrame").
import pandas as pd

# Vectorizers turn text into numbers, because a model can only work with numbers.
#   CountVectorizer: counts how often each word appears in a message.
#   TfidfVectorizer: like counts, but gives less weight to words that appear in
#                    almost every message (such as "the" or "you").
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

# The two learning algorithms (classifiers) that this script compares.
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB

# Functions that score the predictions against the true labels.
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score

# Splits the data into a training set and a test set.
from sklearn.model_selection import train_test_split

# A Pipeline chains steps together: first the vectorizer, then the classifier.
# The same steps then run in the same order for training and for prediction.
from sklearn.pipeline import Pipeline


# --- 1. Load the dataset -------------------------------------------------------------

# The data file sits in the "data" folder next to this script.
DATA = Path(__file__).parent / "data" / "SMSSpamCollection"

# Each line of the file holds the label ("ham" = legitimate, or "spam"), a tab, then the
# message text. "ham" is the dataset's own word for a legitimate message.
#   sep="\t"            the columns are separated by a tab
#   header=None         the file has no header row
#   names=[...]         so we name the two columns ourselves
#   quoting=3           treat quote marks as normal characters (3 = csv.QUOTE_NONE);
#                       with the default setting, quote marks inside messages merge
#                       lines and 2 of the 5,574 messages are lost
#   encoding="latin-1"  latin-1 can read any byte, so an unusual character in a
#                       message can never stop the file from loading
df = pd.read_csv(DATA, sep="\t", header=None, names=["label", "text"], quoting=3, encoding="latin-1")

# Turn the text label into a number, as in the tutor's code: 1 = spam, 0 = not spam.
# (df["label"] == "spam") gives True/False; astype(int) turns that into 1/0.
df["y"] = (df["label"] == "spam").astype(int)

# Show the size of the dataset and the class balance. Only about 13% of the messages
# are spam. This imbalance matters later: it makes accuracy a misleading score.
print(f"Messages: {len(df)}  spam: {df.y.sum()} ({df.y.mean():.1%})  legitimate: {(df.y == 0).sum()}")


# --- 2. Split into training and test data --------------------------------------------

# X = the inputs (message text), y = the answers (1 or 0).
#   test_size=0.2     keep 20% of the messages back for testing
#   random_state=42   fix the random shuffle, so every run gives the same split and
#                     the same results (reproducible)
#   stratify=df["y"]  keep the same spam share (about 13%) in both sets; without it,
#                     the test set could by chance hold too few spam messages
X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["y"], test_size=0.2, random_state=42, stratify=df["y"]
)
print(f"Train: {len(X_train)}  Test: {len(X_test)}\n")


# --- 3. Define the models ------------------------------------------------------------

models = {
    # Model A: the tutor's pipeline, unchanged.
    # Multinomial Naive Bayes estimates, from the training data, how likely each word
    # is in spam and in legitimate messages. For a new message it combines these word
    # probabilities and picks the more likely class. "Naive" means it assumes the words
    # are independent of each other, which is not true, but it works well for text.
    "Naive Bayes (tutor's pipeline)": Pipeline([
        ("vectorizer", CountVectorizer()),
        ("classifier", MultinomialNB()),
    ]),
    # Model B: a second model for comparison.
    # Logistic regression learns one weight for each word: positive weights push a
    # message towards spam, negative weights towards legitimate. It outputs a
    # probability, and a message is called spam above 0.5.
    #   max_iter=1000  allow more training steps, so the algorithm can finish
    #                  (converge) on this many words without a warning
    "Logistic regression (TF-IDF)": Pipeline([
        ("vectorizer", TfidfVectorizer()),
        ("classifier", LogisticRegression(max_iter=1000)),
    ]),
}


# --- 4. Train and evaluate each model ------------------------------------------------

for name, model in models.items():
    # Training ("fit"): the vectorizer builds its vocabulary from the training messages,
    # and the classifier learns from the word counts and the labels.
    model.fit(X_train, y_train)

    # Prediction: classify the 20% of messages the model has never seen.
    pred = model.predict(X_test)

    # The confusion matrix counts the four possible outcomes:
    #   tn  true negatives   legitimate message, correctly kept
    #   fp  false positives  legitimate message, wrongly flagged as spam
    #   fn  false negatives  spam message, missed (let through)
    #   tp  true positives   spam message, correctly caught
    # ravel() flattens the 2x2 matrix into these four numbers.
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()

    print(name)
    # Accuracy  = (tp + tn) / all messages: the share of all predictions that are correct.
    print(f"  accuracy  {accuracy_score(y_test, pred):.3f}")
    # Precision = tp / (tp + fp): when the model says "spam", how often is it right?
    #             Low precision means legitimate messages get blocked.
    print(f"  precision {precision_score(y_test, pred):.3f}  (of messages flagged as spam, share that were spam)")
    # Recall    = tp / (tp + fn): of all real spam, how much did the model catch?
    #             Low recall means spam (and phishing) gets through.
    print(f"  recall    {recall_score(y_test, pred):.3f}  (of real spam, share that was caught)")
    print(f"  confusion matrix: legitimate kept {tn}, legitimate flagged {fp}, spam missed {fn}, spam caught {tp}\n")


# --- 5. Baseline -----------------------------------------------------------------------

# A "model" that calls every message legitimate, without learning anything.
# Because 87% of the test messages are legitimate, it still scores about 0.87 accuracy.
# A real model must beat this number, and this is why accuracy alone is not enough.
print(f"Baseline (always 'not spam') accuracy: {(y_test == 0).mean():.3f}\n")


# --- 6. Examples ------------------------------------------------------------------------

nb = models["Naive Bayes (tutor's pipeline)"]

# The tutor's own test message, classified by the model trained on the real data.
test_email = ["Hello, can we talk tomorrow?"]
print("Tutor's test message:", "Spam" if nb.predict(test_email)[0] == 1 else "Not Spam")

# Find spam messages that the model missed (false negatives): the true label is 1,
# but the prediction is 0. These show the model's limits, and the analysis discusses them.
missed = X_test[(y_test == 1) & (nb.predict(X_test) == 0)]
print("Examples of spam the model missed:")
for text in missed.head(2):
    print("  -", text[:100])  # first 100 characters of each message
