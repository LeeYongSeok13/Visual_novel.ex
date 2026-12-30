import json
from src.settings import STORY_FILE


class StoryLoader:

    @staticmethod
    def load_story(file_path=STORY_FILE):

        with open(file_path, "r", encoding="utf-8") as file:
            story_data = json.load(file)

            return story_data