# Unit 6 – Implementing and Evaluating a Simple AI Model

Launch into Computing · formative activity. The tutor's Naive Bayes spam classifier (`spam_classifier.py`), trained on a public dataset instead of five sample emails, tested on held-back data and compared with a second model.

```
pip install scikit-learn pandas
python3 spam_classifier_sms.py
```

- Code: `spam_classifier_sms.py`
- Dataset: `data/SMSSpamCollection` (UCI SMS Spam Collection, with its original `readme`)
- Output: `output.txt`

## Analysis

**The problem.** The model classifies SMS messages as spam or legitimate. Spam filtering is a security control: SMS phishing ("smishing") uses text messages to steal credentials and money. I trained the tutor's pipeline (word counts and Multinomial Naive Bayes) on the SMS Spam Collection, 5,574 labelled English messages (Almeida, Gómez Hidalgo and Yamakami, 2011). I held back 20% of the messages for testing. This is machine learning, a narrow and statistical form of AI: the model learns from labelled examples how strongly each word indicates spam, without hand-written rules, but it does not understand meaning.

**Results.**

| Model | Accuracy | Precision | Recall |
|---|---|---|---|
| Naive Bayes (tutor's pipeline) | 0.985 | 0.978 | 0.906 |
| Logistic regression (TF-IDF) | 0.975 | 1.000 | 0.812 |

Accuracy alone is misleading. Only 13% of messages are spam, so a model that calls everything legitimate already scores 0.866. Precision and recall show the real trade-off. Naive Bayes caught 135 of 149 spam messages but blocked 3 legitimate ones. Logistic regression blocked no legitimate messages but missed 28 spam messages. For a security filter, a missed phishing message usually costs more than a quarantined legitimate one, so Naive Bayes is the better choice here.

**Ethical considerations.** The data has a sampling bias (Manure and Bengani, 2023). Most legitimate messages come from students in Singapore, and most spam comes from a UK complaints forum. The model can therefore learn region and writing style as signals of spam. It could then misclassify legitimate messages from other groups, or miss spam written in their style. The dataset is also from 2011, and the missed messages show that spam written in a casual, personal style already gets past the model. Most legitimate messages are real private texts, published with the volunteers' consent. Even so, a production filter would need data minimisation and regular retraining, and users would need a way to report wrong decisions.

## References

Almeida, T.A., Gómez Hidalgo, J.M. and Yamakami, A. (2011) 'Contributions to the study of SMS spam filtering: new collection and results', *Proceedings of the 11th ACM Symposium on Document Engineering*. Mountain View, CA, 19–22 September. New York: ACM, pp. 259–262. Available at: https://doi.org/10.1145/2034691.2034742.

Almeida, T. and Gómez Hidalgo, J.M. (2011) *SMS Spam Collection* [Dataset]. UCI Machine Learning Repository. Available at: https://doi.org/10.24432/C5CC84 (Accessed: 7 December 2026).

Manure, A. and Bengani, S. (2023) *Introduction to responsible AI: implement ethical AI using Python*. Berkeley, CA: Apress.
