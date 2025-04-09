from openai import OpenAI
import os
import emoji
import wikipedia
import random
import textwrap
from dotenv import load_dotenv
from characters_database import DATA_BASE_OF_CHARACTERS

load_dotenv()

client = OpenAI(api_key=os.getenv("API_KEY"))


# #(libraries)rich / colorama / emoji
def welcome_rules():
    """Welcomes the player and states the rules of the game"""
    book_emoji = emoji.emojize(":open_book:")
    writing_emoji = emoji.emojize(":writing_hand:")
    print()
    print(f"---------{book_emoji}Welcome to StoryBuilding{writing_emoji}---------")
    print()
    print("In this game you will choose a character and build your own story! You will\n"
          "have the option to choose a genre and topics to include in the story. Have fun!")
    print()


# selected link for character selection
# def get_characters():
#     """Uses Wikipedia module to generate a list of characters.
#     Returns a list of characters."""
#     #https://en.wikipedia.org/wiki/List_of_Ultimate_Marvel_characters
#     wiki_characters = wikipedia.WikipediaPage("List_of_Ultimate_Marvel_characters").links
#     list_of_characters = []
#     for character in wiki_characters:
#         if "List" not in character and "Ultimate" not in character:
#             list_of_characters.append(character)
#     return list_of_characters


def get_characters():
    """Uses our own dictionary to generate a list of characters.
    Returns a list of characters with unique names."""
    wiki_characters = DATA_BASE_OF_CHARACTERS
    unique_list_of_characters = []
    for character in wiki_characters:
        unique_list_of_characters.append(character)
    return unique_list_of_characters


# randomized character selection from selected link
def character_selection(unique_list_of_characters):
    """User receives a list of 5 characters to choose from.
    Uses a List of characters from get_characters() as parameter.
    Prints player's choice of character and returns player's choice (int)."""
    character_dictionary = {}
    index = 1

    sample_of_characters = random.sample(unique_list_of_characters, 5)

    for character in sample_of_characters:
        character_dictionary[index] = character
        index += 1

    print("----Whose destiny would you like to write?----")
    print()
    for key in character_dictionary:
        print(f"{key}. {character_dictionary[key]}")
    print()
    players_character = int(input("Choose your character: "))
    print()
    selected_character = character_dictionary[players_character]
    print(f"You chose {selected_character}")
    print()
    return selected_character


def define_genre():
    """User receives a list of possible themes to choose from.
    Function returns player's choice"""
    predefined_genre = {1: "Romance", 2: "Sci-fi", 3: "Horror", 4: "Comedy"}  # optionally make it a tuple
    print("----Which story genre would you like to use?----")
    print()
    for key, value in predefined_genre.items():
        print(f"{key}. {value}")
    print()
    players_genre = int(input("Your choice: "))
    print()
    return players_genre


# # 2. question of articles
# def choose_articles_number():
#     """The user selects how many Wikipedia links to go through and connect
#     to each other to further define the story"""
#     MAX_NUMBER_OF_ARTICLES = 4
#     MIN_NUMBER_OF_ARTICLES = 1
#
#     while True:
#         try:
#             article_num = int(input(f"How many Wikipedia topics would you like to include in your story? (Between {MIN_NUMBER_OF_ARTICLES} and {MAX_NUMBER_OF_ARTICLES}) "))
#             if MIN_NUMBER_OF_ARTICLES <= article_num <= MAX_NUMBER_OF_ARTICLES:
#                 return article_num
#             else:
#                 print("Sorry, the number of articles you have entered is not between 1 and 10")
#         except ValueError:
#             print("Not a valid number, please try again")


# Two sentences for the character
def get_wikipedia_text_of_character(players_character):
    """This function gets the initial text about the chosen character from
    their wikipedia page and returns the 2 sentences"""
    characters_text = wikipedia.summary(players_character, sentences=2, auto_suggest=False)
    return characters_text


# randomized character selection from selected link

# Define function for first iteration.

def create_initial_text(selected_character):
    """This function uses the character selected by the player as parameter to
    get the links from the character's page using Wikipedia Module, then offers
    random options to the player, gets the player's choice and returns the selected
    topic and its content"""
    get_characters_wiki_links = wikipedia.WikipediaPage(selected_character).links
    # print("Character links", get_characters_wiki_links)
    link_options = {}
    for i in range(1, 5):
        random_link_characters_wiki = random.choice(get_characters_wiki_links)
        link_options[i] = random_link_characters_wiki
    print("--------Write your next chapter--------")
    print()
    for key, value in link_options.items():
        print(f"{key}. {value}")
    print()
    players_topic = int(input("Choose a topic to add to the story: "))
    print()
    selected_topic = link_options[players_topic]
    content_of_first_selected_topic = wikipedia.WikipediaPage(selected_topic).content
    # print("Topic 1 Links", wikipedia.WikipediaPage(selected_topic).links)
    return content_of_first_selected_topic, selected_topic


def create_first_story_block(selected_character, players_genre, characters_text, content_of_first_selected_topic):
    """
    This part includes the characters name, the first two sentences of the name
    and the first link selected by the user. It returns the first block of the story.
    """

    # prompt = (f"You are a storyteller. I want you to build a {players_genre} story which is based on {selected_character}."
    #           f"Start the story with these two sentences {characters_text}. "
    #           "Over time I will pass you more topics to add to the story. With every new topic, please add 3 sentences to the story and connect the beginning with the addition"
    #           "The story is going to be fictional. Use easy language"
    #           "You will always built upon the text that is already there. Do not change the previous generated text when you add new parts to it"
    #           f"Here is the first part of the story that you should add to: {content_of_first_selected_topic}. Do not exceed a total of 200 words for the first part.")

    prompt = (
        f"You are a creative storyteller. Your task is to write a fictional story in the **{players_genre}** genre, "
        f"based on the character **{selected_character}**. "
        f"The story should begin with the following two sentences taken from the character's Wikipedia page: **{characters_text}**. "
        f"The story will grow step by step: I will provide three topics in total, each based on a Wikipedia link related to the main character. "
        f"For each topic I provide, you will continue the story by adding **exactly 3 new sentences**. "
        f"Each time you add to the story, always build on the existing text and connect the new content logically — **never rewrite or remove previous parts**. "
        f"The writing style should be simple and easy to understand, suitable for a broad audience. "
        f"At the end, the full story should read as one cohesive piece of fiction, centered around the original character. "
        f"Here is the first topic to expand the story: **{content_of_first_selected_topic}**. "
        f"Start the story now, including the intro and your continuation. The total length should not exceed **80 words** at this point."
    )

    first_story_block = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a creative storyteller."},
            {"role": "user", "content": prompt}
        ]
    )
    story_part_1 = textwrap.fill(first_story_block.choices[0].message.content, width=100)
    print("-- This is how your story begins: ")
    print()
    print(story_part_1)
    print()
    return story_part_1


def select_second_link(selected_topic):
    get_previous_article_wiki_links = wikipedia.WikipediaPage(selected_topic).links
    # print("Topic 1 links from second link function", get_previous_article_wiki_links)
    link_options = {}
    for i in range(1, 5):
        random_link_characters_wiki = random.choice(get_previous_article_wiki_links)
        link_options[i] = random_link_characters_wiki
    print("--------Write your next chapter--------")
    print()
    for key, value in link_options.items():
        print(f"{key}. {value}")
    print()
    players_topic = int(input("Choose a topic to add to the story: "))
    print()
    selected_topic = link_options[players_topic]
    # print("Topic 2 links", wikipedia.WikipediaPage(selected_topic).links)
    content_of_second_selected_topic = wikipedia.WikipediaPage(selected_topic).content
    return content_of_second_selected_topic, selected_topic


def create_second_story_block(story_part_1, players_genre, content_of_second_selected_topic):
    prompt = f"""
        You are a creative storyteller.

        You're writing a fictional story in the **{players_genre}** genre,
        based on the character.

        Then you added to the story based on the first topic.
        Here is the story so far:

        {story_part_1}

        ---

        Now, expand the story by adding exactly **3 new sentences**.

        Use the following content as inspiration for this part:
        "{content_of_second_selected_topic}"

        ⚠️ Important instructions:
        - Connect your new sentences logically to the existing story.
        - Do not change or rewrite any previous part of the story.
        - Keep the tone, language, and writing style consistent and easy to understand.
        """

    second_story_block = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a creative storyteller."},
            {"role": "user", "content": prompt}
        ]
    )
    story_part_2 = textwrap.fill(second_story_block.choices[0].message.content, width=100)
    print("-- This is your second chapter: ")
    print()
    print(story_part_2)
    print()
    return story_part_2


def select_third_link(selected_topic):
    get_previous_article_wiki_links = wikipedia.WikipediaPage(selected_topic).links
    # print("Topic 2 links from third link function", get_previous_article_wiki_links)
    link_options = {}
    for i in range(1, 5):
        random_link_characters_wiki = random.choice(
            get_previous_article_wiki_links)
        link_options[i] = random_link_characters_wiki
    print("--------Write your next chapter--------")
    print()
    for key, value in link_options.items():
        print(f"{key}. {value}")
    print()
    players_topic = int(input("Choose a topic: "))
    print()
    selected_topic = link_options[players_topic]
    # print("Topic 3 links", wikipedia.WikipediaPage(selected_topic).links)
    content_of_third_selected_topic = wikipedia.WikipediaPage(selected_topic).content
    return content_of_third_selected_topic, selected_topic


def create_third_story_block(story_part_2, players_genre, content_of_third_selected_topic):
    prompt = (
        f"You are a creative storyteller. Here I want you to create the next chapter. "
        f"Once you are done only show this chapter in your output. Do not include any of the ones you creates before."
        f"Your task is to write a fictional story "
        f"in the **{players_genre}** genre, based on the first story block "
        f"**{story_part_2}**. The story will grow step by step: I will provide "
        f"three topics in total, each based on a Wikipedia link related to "
        f"the main character. For each topic I provide, you will continue the story "
        f"by adding **exactly 3 new sentences**. Each time you add to the story, "
        f"always build on the existing text and connect the new content logically — "
        f"**never rewrite or remove previous parts**. The writing style should be "
        f"simple and easy to understand, suitable for a broad audience. At the end, "
        f"the full story should read as one cohesive piece of fiction, centered "
        f"around the original character. Here is the first topic to expand the story: "
        f"**{content_of_third_selected_topic}**. Don't include what we already have"
        f"so far, only the continuation. The total length should not exceed "
        f"**200 words** at this point."
    )

    third_story_block = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a creative storyteller."},
            {"role": "user", "content": prompt}
        ]
    )
    story_part_3 = textwrap.fill(third_story_block.choices[0].message.content, width=100)
    print("-- This is your third chapter: ")
    print()
    print(story_part_3)
    print()
    return story_part_3


def user_continue_story(story_part_3, players_genre):
    print("We continue")


def check_user_continue_or_end(story_part_3, players_genre):
    condition = True
    while condition:
        user_yes_and_no_answer = (input("Would you like to continue? [Y/N]: ")).lower().strip()
        if user_yes_and_no_answer == "y" or user_yes_and_no_answer == "yes":
            user_continue_story(story_part_3, players_genre)
            condition = True
        elif user_yes_and_no_answer == "n" or user_yes_and_no_answer == "no":
            user_end_story()
            condition = False
        else:
            print("Please enter a valid input")
            condition = True


def user_end_story():
    print("We end")


def main():
    welcome_rules()
    initial_character_list = get_characters()
    selected_character = character_selection(initial_character_list)
    players_genre = define_genre()
    # choose_articles_number()
    characters_text = get_wikipedia_text_of_character(selected_character)

    content_of_first_selected_topic, first_selected_topic = create_initial_text(selected_character)
    # content_of_first_selected_topic = create_first_story_block(selected_character, players_genre, characters_text, content_of_first_selected_topic)
    first_story_block = create_first_story_block(selected_character, players_genre, characters_text,
                                                 content_of_first_selected_topic)

    content_of_second_selected_topic, second_selected_topic = select_second_link(first_selected_topic)
    story_part_2 = create_second_story_block(first_story_block, players_genre, content_of_second_selected_topic)

    content_of_third_selected_topic = select_third_link(second_selected_topic)
    story_part_3 = create_third_story_block(story_part_2, players_genre, content_of_third_selected_topic)

    check_user_continue_or_end(story_part_3, players_genre)


if __name__ == "__main__":
    main()

# change name to Play the game
# def start_application():
#     """Start build your story if 's' is pressed"""
#     while True:
#         user_input = input("Press 's' to start ")
#         if user_input == 's':
#             return "choose_articles_number()" # Change for next function


############LOOP########################LOOP########################LOOP########################LOOP############

# Define function for first iteration.

