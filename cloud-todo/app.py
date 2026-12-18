from flask import Flask, render_template_string, request, redirect, url_for
import os

app = Flask(__name__)
tasks = ["إعداد ملف Dockerfile", "اختبار الحاوية محلياً", "النشر على السحابة"]

HTML = """
<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <title>Cloud To-Do List</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 520px; margin: 40px auto; padding: 0 16px; background: #f4f6f9; }
    .card { background: #fff; padding: 24px; border-radius: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
    form { display: flex; gap: 8px; margin-bottom: 16px; }
    input[type="text"] { flex: 1; padding: 8px; border: 1px solid #ccc; border-radius: 6px; }
    button { padding: 8px 14px; border: none; border-radius: 6px; background: #2563eb; color: #fff; cursor: pointer; }
    ul { list-style: none; padding: 0; }
    li { display: flex; justify-content: space-between; align-items: center; padding: 8px 0; border-bottom: 1px solid #eee; }
    .del { background: #dc2626; font-size: 12px; padding: 4px 10px; }
  </style>
</head>
<body>
  <div class="card">
    <h2>قائمة المهام السحابية</h2>
    <form method="post" action="/add">
      <input type="text" name="task" placeholder="أضف مهمة جديدة..." required>
      <button type="submit">إضافة</button>
    </form>
    <ul>
      {% for t in tasks %}
      <li>
        <span>{{ t }}</span>
        <form method="post" action="/delete/{{ loop.index0 }}" style="margin:0;">
          <button class="del" type="submit">حذف</button>
        </form>
      </li>
      {% endfor %}
    </ul>
  </div>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML, tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("task", "").strip()
    if task:
        tasks.append(task)
    return redirect(url_for("index"))

@app.route("/delete/<int:idx>", methods=["POST"])
def delete(idx):
    if 0 <= idx < len(tasks):
        tasks.pop(idx)
    return redirect(url_for("index"))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
