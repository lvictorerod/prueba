# prueba

Small repo to test an agent workflow end to end.

    python3 notes_status.py examples
    python3 notes_status.py <folder> --type <value>   # only notes with that frontmatter type
    python3 -m unittest discover -s tests

Hello endpoint (local only):

    python3 hello_server.py
    curl http://127.0.0.1:8765/hello
