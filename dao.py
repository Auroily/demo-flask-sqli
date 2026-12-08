import sqlite3

CONN = sqlite3.connect("demo.db")


def fetch_by_id(uid):
    """数据层写法一：拼接 —— 危险，但 uid 在本文件里只是个普通形参。"""
    cur = CONN.cursor()
    cur.execute("SELECT id, name FROM users WHERE id = " + uid)
    return cur.fetchall()


def fetch_by_id_safe(uid):
    """数据层写法二：参数化 —— 安全，第二个参数才是关键。"""
    cur = CONN.cursor()
    cur.execute("SELECT id, name FROM users WHERE id = ?", (uid,))
    return cur.fetchall()
