from flask import Flask, render_template, request, redirect
app = Flask(__name__)
tasks = []

@app.route('/', methods=['GET','POST'])
def home():
    if request.method == 'POST':
        tasks.append(request.form['task'])
        return redirect('/')
    return render_template('index.html', tasks=tasks)

@app.route('/delete/<int:i>')
def delete(i):
    if 0 <= i < len(tasks):
        tasks.pop(i)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
