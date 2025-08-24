from flask import Flask, request

app = Flask(__name__)

@app.route('/callback/')
def callback():
    # Spotify will redirect here with an authorization code
    auth_code = request.args.get('code')
    print(f"Authorization Code: {auth_code}")
    return "Authorization successful! You can return to the application."

if __name__ == "__main__":
    app.run(port=8888)