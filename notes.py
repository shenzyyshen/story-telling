# #5. raw wiki sentence to start the story of our character
# def start_of_story():
#     ragnar_char = (" wiki input ")
#     hulk_char = ("wiki input")
#     bart_simpson_char =("wiki input ")
#     yoda_char = ("wiki input")
#     gandalf_char = ("wiki input")
#     cat_woman_char = ("wiki input")
#
# #user goes through loop creating the story x amount of times
# #8. display the links
# def link_loop():
#     for link in link_loop
#         #show all links
#             #select link
#                 # send to ai
#                     #ai implement 3 sentences = character_story
#                 #repeat 5 times
#         return link_loop
# #9.
# def wiki_articles():
#     # Save articles in a dictionary (Article_name - Article_content). The dictionary will be the input to the AI
#
# #11. print partial/ do you want to add to your story or end your story
# def character_story():
#     for character in characters:
#                 print(character_story)
#
# #def main():
# #story = link_loop()
# #print(story)
#
# #10.
# def create_final_story(num_of_articles, genre_input, character_selection, ):
#
#     client = OpenAI(api_key=os.getenv("API_KEY"))
#
#     user_prompt = (f"I want you to write a story with the main character {character_selection}. Use the introduction text as the first sentences"
#                    f"I will pass you {num_of_articles} wikipedia articles in total that you are supposed to encorporate into the story."
#                    f"I want you to write the story in this style: {genre_input}".
#                    "Limit the total number of character of the story to 1000."
#                    )
#
#     response = client.chat.completions.create(
#         model="gpt-4",
#         messages=[
#                 {"role": "system", "content": "You are a storyteller."},
#                 {"role": "user", "content": user_prompt}
#         ]
#     )
#
#     print(response.choices[0].message.content)
#
# #14.
# def ask_ai_rate():
#     pass

# Notes
# you need the starting point inside the loop with the char starting point

# character will already be inside the loop
# characrer will be outside of the loop

# - 1 interation
# counter 3 stop min to loop
# fetch link select article
# character article to ai -

# 2
# ask user what article from the list of links previously fetched
# send ai the article

# step 3 of story building loop
# char info + genre + article content

# 'what happens from step 3 to step 4 '
# step 4 will be step 1
#
#
# do u want to finish your story or do u want to add one more
# if yes while true loop

# stop - continue is false and you wrap up

# print entire story - do u want to play again call first function
# if no good bye

# print(" Here is your story so far:\n")
# print(story'







#  print(sample_of_characters)

#    for i in range(1,6):
#       character = random.choice(unique_list_of_characters)
#      if character not in character_dictionary.items():
#          character_dictionary[i] = character
# print(character_dictionary)
