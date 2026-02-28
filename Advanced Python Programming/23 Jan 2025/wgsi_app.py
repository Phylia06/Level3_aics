import re 
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server

data_store = {'posts': {
    1: {'title': "Test post", "content": "Test post content"}
}, 'counter': 1}

def render_template(content):
    return f"""
 <!DOCTYPE html>
 <html>
 <head>
 <title>Simple Blog</title>
 </head>
 <body>
 {content}
 </body>
 </html>
 """

new_post_form_html = """
<form method='POST' action='/posts'>
 <h3>Add a new post</h3>
 <label>Title: <input type='text' name='title'></label><br>
 <label>Content: <textarea name='content'></textarea></label><br>
 <button type='submit'>Add Post</button>
</form>
"""

def application(environ, start_response):
    # Get request method and path
    method = environ['REQUEST_METHOD']
    path = environ['PATH_INFO']
    print(f"Method: {method}, Path: {path}")
    
    if path == '/posts' and method == 'GET':
        if len(data_store['posts']) > 0:
            posts_html = "".join([
                f"""
                <div>
                    <p><a href='/posts/{post_id}'>{data['title']}</a>: {data['content'][:50]}...</p>
                    <form method='POST' action='/posts/{post_id}' style='display:inline; margin-right: 10px;'>
                        <input type='hidden' name='_method' value='DELETE'>
                        <button type='submit'>Delete Post</button>
                    </form>
                    <form method='GET' action='/posts/{post_id}' style='display:inline;'>
                        <button type='submit'>Update Post</button>
                    </form>
                </div>
                """
                for post_id, data in data_store['posts'].items()
            ])
        else:
            posts_html = 'There are currently no posts, use the form to add some.'
        
        response_body = render_template(new_post_form_html + posts_html)
        status = '200 OK'
        headers = [('Content-Type', 'text/html')]
        start_response(status, headers)
        return [response_body.encode('utf-8')]
    
    elif path == '/posts' and method == 'POST':
        try:
            content_length = int(environ.get('CONTENT_LENGTH', 0))
            body = environ['wsgi.input'].read(content_length).decode('utf-8')
            post_data = parse_qs(body)

            new_title = post_data.get('title', [''])[0]
            new_content = post_data.get('content', [''])[0]

            if new_title and new_content:
                new_id = data_store['counter'] + 1
                data_store['posts'][new_id] = {'title': new_title, 'content': new_content}
                data_store['counter'] = new_id
            
                # Redirect to /posts after adding
                environ['REQUEST_METHOD'] = 'GET'
                return application(environ, start_response)

            else:
                raise ValueError("Title and content cannot be empty.")
        except Exception as e:
            response_body = render_template(f"Error: {e}")
            status = '400 Bad Request'
            headers = [('Content-Type', 'text/html')]
            start_response(status, headers)
            return [response_body.encode('utf-8')]
    
    elif re.match(r"^/posts/\d+$", path) and method == 'GET':
        post_id = int(path.split('/')[-1])
        if post_id in data_store['posts']:
            post = data_store['posts'][post_id]
            form_html = f"""
            <form method='POST' action='/posts/{post_id}'>
                <h3>Edit Post {post_id}</h3>
                <label>Title: <input type='text' name='title' value='{post['title']}'></label><br>
                <label>Content: <textarea name='content'>{post['content']}</textarea></label><br>
                <button type='submit'>Update Post</button>
            </form>
            """
            post_content = f"<h1>{post['title']}</h1><p>{post['content']}</p>{form_html}"
            response_body = render_template(post_content)
            status = '200 OK'
            headers = [('Content-Type', 'text/html')]
            start_response(status, headers)
            return [response_body.encode('utf-8')]

        else:
            response_body = render_template("Post not found.")
            status = '404 Not Found'
            headers = [('Content-Type', 'text/html')]
            start_response(status, headers)
            return [response_body.encode('utf-8')]    


    elif re.match(r"^/posts/\d+$", path) and method == 'POST':
        try:
            post_id = int(path.split('/')[-1])  # Extract post ID from the path
            content_length = int(environ.get('CONTENT_LENGTH', 0))
            body = environ['wsgi.input'].read(content_length).decode('utf-8')
            post_data = parse_qs(body)

            # Handle DELETE via _method field
            if post_data.get('_method', [''])[0] == 'DELETE':
                if post_id in data_store['posts']:
                    # Delete the post
                    del data_store['posts'][post_id]
                    # Redirect to /posts
                    status = '303 See Other'
                    headers = [('Location', '/posts')]  # Redirect to /posts
                    start_response(status, headers)
                    return [b""]  # No body needed for redirection
                else:
                    # Post not found
                    response_body = render_template("Post not found.")
                    status = '404 Not Found'
                    headers = [('Content-Type', 'text/html')]
                    start_response(status, headers)
                    return [response_body.encode('utf-8')]

            # Handle Update (PATCH)
            new_title = post_data.get('title', [''])[0]
            new_content = post_data.get('content', [''])[0]

            if new_title and new_content:
                if post_id in data_store['posts']:
                    data_store['posts'][post_id] = {'title': new_title, 'content': new_content}
                    # Redirect to post details
                    status = '303 See Other'
                    headers = [('Location', f'/posts/{post_id}')]
                    start_response(status, headers)
                    return [b""]
                else:
                    raise KeyError("Post not found.")
            else:
                raise ValueError("Title and content cannot be empty.")
        except Exception as e:
            response_body = render_template(f"Error: {e}")
            status = '400 Bad Request'
            headers = [('Content-Type', 'text/html')]
            start_response(status, headers)
            return [response_body.encode('utf-8')]

if __name__ == '__main__':
    print("Serving on http://127.0.0.1:8000")
    server = make_server('127.0.0.1', 8000, application)
    server.serve_forever()