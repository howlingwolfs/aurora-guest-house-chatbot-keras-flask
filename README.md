# Aurora Guest House Chatbot Keras Flask
Very simple chatbot using keras

AI chatbots: They use artificial intelligence (AI), specifically Natural Language Processing (NLP) and Machine Learning (ML), to understand human language in a more nuanced way. Instead of just looking for keywords, they can interpret the user's intent and context. The more they interact with people, the "smarter" they get, as they learn from new data and conversations. This is the technology that powers popular virtual assistants like Siri, Alexa, and Google Assistant.

#### Files:
* intents.json
* classes.pkl
* words.pkl
* chatbot_model.h5
* train_model.py
* use_chatbot.py
* Train Model.ipynb
* Response.ipynb

## Intents.json

This document serves as the training dataset for our chatbot's natural language understanding (NLU) model. While the initial version contains a minimal set of question-and-answer pairs, its true power comes from expansion. The more questions and corresponding responses you add, the better the bot will become at recognizing user intent, handling diverse phrasings, and providing accurate, context-aware answers. 

#### intent file

<img width="1278" height="538" alt="Capture" src="https://github.com/user-attachments/assets/50d357a2-0ad4-4ce5-b4a1-25b06d47818e" />

<b>Patterns</b> are the potential questions that a user can ask

<b>Responses</b> are the answer the chatbot will give.

## Train Model.ipynb / train_model.py

Both files train model for better understanding use the jupyter notebook

* #### Data is loaded from json file, data cleaned and tokenized
* #### Model summery:

<img width="766" height="445" alt="Capture" src="https://github.com/user-attachments/assets/5e80c7aa-c76f-4590-ad86-7c3c8a7f0b6a" />

<img width="617" height="415" alt="Capture" src="https://github.com/user-attachments/assets/f5b82365-fc83-4a21-a90b-f0524c512bf7" />

<img width="626" height="416" alt="Capture" src="https://github.com/user-attachments/assets/8e8393e7-0f8b-48e8-b7ef-03cae2165450" />

## Flask App

#### Made this small flask app for demonstration

#### To run flask app run app.py

<img src="https://github.com/user-attachments/assets/3f8ee25c-1934-4f8b-8be9-1d6de28083b7" height="600" width="250" alt="Chatbot gif">
