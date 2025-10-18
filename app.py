from flask import Flask, render_template, url_for, abort

app = Flask(__name__)

# Customize these messages
stories = {
    "1": {
        "title": "Our Unexpected Journey",
        "note": "How it all began, the start of something beautiful.",
        "content": """Let's go back to where it all began —
        Anuu but it felt magical. I never thought we would
        become this close, but God had other plans.""",
        "next": "2"
    },
    "2": {
        "title": "Remember This",
        "note": """This is a note for the second story.""",
        "content": """No matter what, you are brave, loved, and never alone.
        In times you feel weak, remember that you carry a strength
        inside you that inspires even me.""",
        "next": "3"
    },
    "3": {
        "title": "Smile",
        "note": """This is a note for the third story.""",
        "content": """Your smile makes the world brighter.
        Every time you laugh, the world seems lighter — and so does my heart.""",
        "next": "4"
    },
    "4": {
        "title": "Our Unexpected Journey",
        "note": """This is a note for the fourth story.""",
        "content": """Let's go back to where it all began —
        Anuu but it felt magical. I never thought we would
        become this close, but God had other plans.""",
        "next": "5"
    },
    "5": {
        "title": "Remember This",
        "note": """This is a note for the fifth story.""",
        "content": """No matter what, you are brave, loved, and never alone.
        In times you feel weak, remember that you carry a strength
        inside you that inspires even me.""",
        "next": "6"
    },
    "6": {
        "title": "Smile",
        "note": """This is a note for the sixth story.""",
        "content": """Your smile makes the world brighter.
        Every time you laugh, the world seems lighter — and so does my heart.""",
        "next": None
    }
}


# Put the filenames of images you add into static/images here
gallery_images = ["pic1.jpg", "pic2.jpg", "pic3.jpg"]

@app.route("/")
def welcome():
    return render_template("welcome.html")

@app.route("/main")
def main():
    return render_template("main.html")

@app.route("/stories")
def stories_page():
    return render_template("messages.html", messages=stories)

@app.route("/story/<sid>")
def story(sid):
    s = stories.get(sid)
    if not s:
        abort(404)

    # Find previous story
    prev_id = None
    for key, value in stories.items():
        if value.get("next") == sid:
            prev_id = key
            break

    return render_template("story.html", story=s, sid=sid, prev_id=prev_id)



@app.route("/gallery")
def gallery():
    return render_template("gallery.html", images=gallery_images)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(port=1203, debug=True)
