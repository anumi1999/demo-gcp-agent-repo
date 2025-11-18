To create a REST API in Python, we can use Flask, a lightweight web server gateway interface (WSGI) web application framework. However, please note that the following code is a basic example and does not include any authentication or security measures. You should add those according to your project's requirements.

Here is a basic structure of the Flask application:

```python
from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/project-info', methods=['GET'])
def get_project_info():
    project_info = {}
    for filename in os.listdir('.'):
        if os.path.isfile(filename):
            with open(filename, 'r') as file:
                project_info[filename] = file.read()
    return jsonify(project_info)

if __name__ == '__main__':
    app.run(debug=True)
```

This code creates a Flask application and defines a single route '/project-info' that responds to GET requests. When a GET request is made to this route, the function `get_project_info` is called. This function reads all files in the current directory and returns a dictionary where the keys are the filenames and the values are the contents of the files.

To run this application, save the code in a file named 'app.py' and run it with the command `python app.py`. The application will start on your local machine at the address 'http://127.0.0.1:5000/'.

You can then access the project info by making a GET request to 'http://127.0.0.1:5000/project-info'. The response will be a JSON object containing the filenames and contents of all files in the directory where the application is running.

Please note that this code reads all files in the directory, which may not be what you want if the directory contains sensitive or irrelevant files. You may want to modify the code to only read certain files or types of files.