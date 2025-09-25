from flask import Flask
from datetime import datetime

app = Flask(__name__)


@app.route('/')
def hello_world():
    return 'Hello world!'


@app.route('/time')
def current_time():
    # 获取当前时间并格式化输出
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"Current time: {now}"


if __name__ == '__main__':
    app.run(host='0.0.0.0',
            port=8080,
            debug=True)
