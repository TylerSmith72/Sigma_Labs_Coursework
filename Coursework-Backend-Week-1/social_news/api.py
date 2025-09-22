"""API to accessing story information."""

from datetime import datetime
from flask import Flask, current_app, request
from storage import save_to_file, load_from_file
import json


app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    """Returns the index.html file."""
    return current_app.send_static_file("index.html")


@app.route("/add", methods=["GET"])
def addstory():
    """Returns the add story html file."""
    return current_app.send_static_file("./addstory/index.html")


@app.route("/scrape", methods=["GET"])
def scrape():
    """Returns the scrape html file."""
    return current_app.send_static_file("./scrape/index.html")


@app.route("/stories", methods=["GET", "POST"])
def get_stories():
    """Returns a list of stories"""

    args = request.args.to_dict()

    with open("stories.json", encoding="utf-8", mode="r") as read_file:
        stories = json.load(read_file)

    if request.method == "GET":
        search = args.get("search")
        sort = args.get("sort")
        order = args.get("order")

        if not stories:
            return {
                "message": "No stories were found",
                "error": True
            }, 404

        if not search:
            return stories

        found_stories = []
        for story in stories:
            title = story.get("title")
            if title and search.lower() in title.lower():
                found_stories.append(story)

        if not sort or sort not in found_stories[0].keys():
            return found_stories

        is_reversed = False
        if order and order.lower() == "descending":
            is_reversed = True

        sorted_stories = sorted(
            found_stories, key=lambda x: x[sort], reverse=is_reversed)
        return sorted_stories

    if request.method == "POST":
        data = request.json

        if not data:
            return {
                "message": "Body does not contain any JSON!",
                "error": True
            }, 400

        url = data.get("url")
        title = data.get("title")
        created_at = datetime.now().strftime("%a, %d %b %Y %X %Z")
        updated_at = datetime.now().strftime("%a, %d %b %Y %X %Z")
        website = url.split("/")[2].replace("www.", "")
        id = max(story['id'] for story in stories) + 1

        new_story = {
            "created_at": created_at,
            "id": id,
            "score": 0,
            "title": title,
            "updated_at": updated_at,
            "url": url,
            "website": website,
        }

        stories.append(new_story)

        with open("stories.json", encoding="utf-8", mode="w") as write_file:
            json.dump(stories, write_file, indent=4)

        print(stories[-1])
        return {
            "message": "Successfully added new story",
            "error": False
        }, 201

    return {
        "message": "Request type not specified!",
        "error": True
    }, 400


@app.route("/stories/<int:story_id>", methods=["PATCH", "DELETE"])
def update_story(story_id: int):

    with open("stories.json", encoding="utf-8", mode="r") as read_file:
        stories = json.load(read_file)

    # Find object with that ID
    story_index = -1
    for i, story in enumerate(stories):
        if story["id"] == story_id:
            story_index = i

    if story_index < 0:
        return {
            "message": "No story with that ID found!",
            "error": True
        }, 404

    if request.method == "PATCH":
        data = request.json

        if not data:
            return {
                "message": "Body does not contain any JSON!",
                "error": True
            }, 400

        url = data.get("url")
        title = data.get("title")
        updated_at = datetime.now().strftime("%a, %d %b %Y %X %Z")

        updated_story = stories[story_index]
        updated_story["url"] = url
        updated_story["title"] = title
        updated_story["updated_at"] = updated_at

        with open("stories.json", encoding="utf-8", mode="w") as write_file:
            json.dump(stories, write_file, indent=4)

        return {
            "message": "Successfully updated the story!",
            "error": False
        }, 200

    if request.method == "DELETE":
        stories.pop(story_index)

        with open("stories.json", encoding="utf-8", mode="w") as write_file:
            json.dump(stories, write_file, indent=4)

        return {
            "message": "Successfully deleted that post!",
            "error": False
        }, 200

    return {
        "message": "Method not allowed!",
        "error": True
    }, 403


@app.route("/stories/<int:story_id>/votes", methods=["POST"])
def update_story_vote(story_id: int):
    """Changes a story's score and returns if successful."""

    with open("stories.json", encoding="utf-8", mode="r") as read_file:
        stories = json.load(read_file)

    if request.json:
        current_time = datetime.now().strftime("%a, %d %b %Y %X %Z")

        if request.json.get("direction") == "up":
            stories[story_id -
                    1]["score"] = str(int(stories[story_id-1]["score"]) + 1)
            stories[story_id - 1]["updated_at"] = current_time

            return {
                "message": "Successfully upvoted story",
                "error": False
            }, 200

        if request.json.get("direction") == "down":
            if int(stories[story_id - 1]["score"]) <= 0:
                return {
                    "message": "Can't downvote for a story with a score of 0",
                    "error": True
                }, 400

            stories[story_id -
                    1]["score"] = str(int(stories[story_id-1]["score"]) - 1)
            stories[story_id - 1]["updated_at"] = current_time

            with open("stories.json", encoding="utf-8", mode="w") as write_file:
                json.dump(stories, write_file, indent=4)

            return {
                "message": "Successfully downvoted story",
                "error": False
            }, 200

        return {
            "message": "Direction not specified!",
            "error": True
        }, 400

    return {
        "message": "No JSON Provided!",
        "error": True
    }, 400


if __name__ == "__main__":
    app.config['TESTING'] = True
    app.config['DEBUG'] = True
    app.run(debug=True, host="0.0.0.0", port=5000)
