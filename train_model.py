import nltk
nltk.download('punkt')
nltk.download('wordnet')
from nltk.stem import WordNetLemmatizer
lemmatizer = WordNetLemmatizer()
import json
import pickle

import numpy as np
from keras.models import Sequential
from keras.layers import Dense, Activation, Dropout
# from keras.optimizers import SGD
from tensorflow.keras.optimizers import SGD
import random


class TrainChatbot:
    def __init__(self):
        self.words = []
        self.classes = []
        self.documents = []
        self.ignore_words = ['?', '!']
        data_file = open('intents.json').read()
        self.intents = json.loads(data_file)

        for intent in self.intents['intents']:
            for pattern in intent['patterns']:
                # take each word and tokenize it
                w = nltk.word_tokenize(pattern)
                self.words.extend(w)
                # adding documents
                self.documents.append((w, intent['tag']))

                # adding classes to our class list
                if intent['tag'] not in self.classes:
                    self.classes.append(intent['tag'])

            self.words = [lemmatizer.lemmatize(w.lower()) for w in self.words if w not in self.ignore_words]
            self.words = sorted(list(set(self.words)))

            self.classes = sorted(list(set(self.classes)))

        pickle.dump(self.words, open('words.pkl', 'wb'))
        pickle.dump(self.classes, open('classes.pkl', 'wb'))

        # initializing training data
        training = []
        output_empty = [0] * len(self.classes)
        for doc in self.documents:
            # initializing bag of words
            bag = []
            # list of tokenized words for the pattern
            pattern_words = doc[0]
            # lemmatize each word - create base word, in attempt to represent related words
            pattern_words = [lemmatizer.lemmatize(word.lower()) for word in pattern_words]
            # create our bag of words array with 1, if word match found in current pattern
            for w in self.words:
                bag.append(1) if w in pattern_words else bag.append(0)

            # output is a '0' for each tag and '1' for current tag (for each pattern)
            output_row = list(output_empty)
            output_row[self.classes.index(doc[1])] = 1

            training.append([bag, output_row])
        # shuffle our features and turn into np.array
        random.shuffle(training)
        training = np.array(training, dtype=object)
        # create train and test lists. X - patterns, Y - intents
        self.train_x = list(training[:, 0])
        self.train_y = list(training[:, 1])
        del training
        print("Training data created")


    def get_model(self, model_name):
        # Create model - 3 layers. First layer 128 neurons, second layer 64 neurons and 3rd output layer contains number of neurons
        # equal to number of intents to predict output intent with softmax
        model = Sequential()
        model.add(Dense(128, input_shape=(len(self.train_x[0]),), activation='relu'))
        model.add(Dropout(0.5))
        model.add(Dense(64, activation='relu'))
        model.add(Dropout(0.5))
        model.add(Dense(len(self.train_y[0]), activation='softmax'))

        # Compile model. Stochastic gradient descent with Nesterov accelerated gradient gives good results for this model
        sgd = SGD(learning_rate=0.01, decay=1e-6, momentum=0.9, nesterov=True)
        model.compile(loss='categorical_crossentropy', optimizer=sgd, metrics=['accuracy'])

        # fitting and saving the model
        hist = model.fit(np.array(self.train_x), np.array(self.train_y), epochs=100, batch_size=5, verbose=1)
        model.save(f'{model_name}.h5', hist)



if __name__ == '__main__':
    RUN = TrainChatbot()
    while True:
        try:
            name = str(input("Enter name of model: "))
            RUN.get_model(name)
            break
        except EOFError:
            break
