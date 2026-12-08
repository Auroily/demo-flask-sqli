from flask import Flask, request, g

import service

app = Flask(__name__)


@app.route("/search")
def search():
    # 写法一：拼接 —— 外部输入直接进了 SQL（Semgrep 能报，同文件）
    keyword = request.args.get("q", "")
    sql = "SELECT id, name FROM product WHERE name LIKE '%%%s%%'" % keyword
    cur = get_db().cursor()
    cur.execute(sql)
    return {"rows": cur.fetchall()}


@app.route("/user/<uid>")
def user(uid):
    # 写法二：参数从路由进来，交给下一层去查（Semgrep 看不到 dao 里的拼接）
    return {"user": service.get_user(uid)}


def get_db():
    if "db" not in g:
        import sqlite3

        g.db = sqlite3.connect("demo.db")
    return g.db


if __name__ == "__main__":
    app.run(debug=True)
