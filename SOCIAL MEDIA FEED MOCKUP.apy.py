from flask import Flask, request, redirect, render_template_string

posts = []

# Home Page
@app.route('/')
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Social Media Feed</title>
        <style>
            body {
                font-family: Arial;
                background: #f0f2f5;
                padding: 20px;
            }

            .post {
                background: white;
                padding: 15px;
                margin: 15px 0;
                border-radius: 10px;
                box-shadow: 0 0 5px gray;
            }

            .btn {
                text-decoration: none;
                padding: 8px 12px;
                border-radius: 5px;
                color: white;
            }

            .create {
                background: green;
            }

            .like {
                background: blue;
            }

            .delete {
                background: red;
            }
        </style>
    </head>
    <body>

        <h1>Social Media Feed Mockup</h1>

        <a class="btn create" href="/create">Create Post</a>

        <hr>

        {% for post in posts %}
        <div class="post">

            <h3>{{ post['username'] }}</h3>

            <p>{{ post['content'] }}</p>

            <p><b>Likes:</b> {{ post['likes'] }}</p>

            <a class="btn like" href="/like/{{ loop.index0 }}">Like</a>

            <a class="btn delete" href="/delete/{{ loop.index0 }}">Delete</a>

        </div>
        {% endfor %}

    </body>
    </html>
    """, posts=posts)

# Create Post
@app.route('/create', methods=['GET', 'POST'])
def create():

    if request.method == 'POST':

        username = request.form['username']
        content = request.form['content']

        posts.append({
            'username': username,
            'content': content,
            'likes': 0
        })

        return redirect('/')

    return """
    <h2>Create New Post</h2>

    <form method="POST">

        Username:<br>
        <input type="text" name="username" required>

        <br><br>

        Post Content:<br>
        <textarea name="content" rows="5" cols="40" required></textarea>

        <br><br>

        <button type="submit">Post</button>

    </form>

    <br>

    <a href="/">Back</a>
    """

# Like Post
@app.route('/like/<int:index>')
def like(index):
    posts[index]['likes'] += 1
    return redirect('/')

# Delete Post
@app.route('/delete/<int:index>')
def delete(index):
    posts.pop(index)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)