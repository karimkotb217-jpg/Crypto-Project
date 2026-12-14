import ast
from flask import Flask, render_template, request
from algorithms import caesar, playfair, hill, des, rsa, aes, hashing

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    error = None

    if request.method == 'POST':
        algorithm = request.form.get('algorithm')
        operation = request.form.get('operation')
        text = request.form.get('text')
        key = request.form.get('key')

        try:
            if algorithm == 'caesar':
                key = int(key)
                if operation == 'encrypt':
                    result = caesar.encrypt(text, key)
                else:
                    result = caesar.decrypt(text, key)

            elif algorithm == 'playfair':
                if operation == 'encrypt':
                    result = playfair.encrypt(text, key)
                else:
                    result = playfair.decrypt(text, key)

            elif algorithm == 'hill':
                matrix = ast.literal_eval(key)
                if operation == 'encrypt':
                    result = hill.encrypt(text, matrix)
                else:
                    result = hill.decrypt(text, matrix)

            elif algorithm == 'des':
                if operation == 'encrypt':
                    result = des.encrypt(text, key)
                else:
                    result = des.decrypt(text, key)

            elif algorithm == 'aes':
                if operation == 'encrypt':
                    result = aes.encrypt(text, key)
                else:
                    result = aes.decrypt(text, key)

            elif algorithm == 'rsa':
                public_key, private_key = rsa.generate_keys(61, 53)
                if operation == 'encrypt':
                    result = rsa.encrypt(text, public_key)
                else:
                    result = rsa.decrypt(ast.literal_eval(text), private_key)

            elif algorithm == 'hashing':
                if operation == 'encrypt':
                    result = hashing.encrypt(text)
                else:
                    result = "Hashing does not support decryption"

        except Exception as e:
            error = str(e)

    return render_template('index.html', result=result, error=error)


if __name__ == '__main__':
    app.run(debug=False)