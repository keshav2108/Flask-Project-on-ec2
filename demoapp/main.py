from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory list to store tasks while the app is running
tasks = []
task_counter = 1

@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    global task_counter
    task_title = request.form.get('title')
    if task_title:
        # Simulate a database row using a dictionary
        new_task = {
            'id': task_counter,
            'title': task_title
        }
        tasks.append(new_task)
        task_counter += 1
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    global tasks
    # Filter out the task with the matching ID
    tasks = [task for task in tasks if task['id'] != task_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
