# app.py
from flask import Flask, render_template, request, jsonify
from use_chatbot import UseChatBot

chatbot = UseChatBot()

app = Flask(__name__)

# The main route that serves our HTML template
@app.route('/')
def index():
    return render_template('index.html')

# The API endpoint for handling chat messages
@app.route('/ask', methods=['POST'])
def ask():
    user_message = request.json.get('message').lower().strip()
    
    # Get a response based on the user's message
    response = chatbot.chatbot_response(user_message)

    return jsonify({'answer': response})

if __name__ == '__main__':
    app.run(debug=True)
