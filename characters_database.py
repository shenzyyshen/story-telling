SUPERHEROES = [
    "Spider-Man", "Batman", "Superman", "Wonder Woman", "Iron Man",
    "Captain America", "Black Panther", "Hulk", "Thor", "Wolverine",
    "Doctor Strange", "Deadpool", "Aquaman", "Green Lantern", "The Flash",
    "Black Widow", "Scarlet Witch", "Ant-Man", "Hawkeye", "Silver Surfer",
    "Jean Grey", "Cyborg", "Beast Boy", "Raven", "Storm",
    "Nightcrawler", "Shazam", "Vision", "The Punisher", "Ghost Rider",
    "Captain Marvel", "Luke Cage", "Jessica Jones", "Moon Knight", "She-Hulk",
    "Daredevil", "Elektra", "Iron Fist", "Star-Lord", "Rocket Raccoon",
    "Groot", "Gamora", "Drax the Destroyer", "Supergirl", "Batgirl",
    "Robin", "Green Arrow", "Blue Beetle", "The Atom", "Martian Manhunter"
]

POLITICIANS = [
    "Barack Obama", "Angela Merkel", "Nelson Mandela", "Margaret Thatcher", "Donald Trump",
    "Joe Biden", "Winston Churchill", "John F. Kennedy", "Abraham Lincoln", "Vladimir Putin",
    "Mahatma Gandhi", "Franklin D. Roosevelt", "Theodore Roosevelt", "Justin Trudeau", "Boris Johnson",
    "Luiz Inácio Lula da Silva", "Emmanuel Macron", "Jacinda Ardern", "Kamala Harris", "Ronald Reagan",
    "Hillary Clinton", "Bernie Sanders", "Recep Tayyip Erdoğan", "Xi Jinping", "Narendra Modi",
    "Pedro Sánchez", "Yoon Suk-yeol", "Ursula von der Leyen", "Jair Bolsonaro", "Volodymyr Zelenskyy",
    "Al Gore", "George W. Bush", "Bill Clinton", "Dick Cheney", "Gordon Brown",
    "Shinzo Abe", "Yulia Tymoshenko", "Tony Blair", "Aung San Suu Kyi", "Evo Morales",
    "Sebastián Piñera", "Michelle Bachelet", "Andrés Manuel López Obrador", "Enrique Peña Nieto", "Nicolás Maduro",
    "Juan Guaidó", "Alan García", "Cristina Fernández de Kirchner", "Mauricio Macri", "Felipe Calderón"
]

CARTOONS = [
    ['SpongeBob SquarePants', 'Homer Simpson', 'Mickey Mouse', 'Scooby-Doo', 'Daffy Duck', 'Shaggy Rogers', 'Garfield', 'Velma Dinkley', 'Plankton', 'Brian Griffin', 'Peter Griffin', 'Morty Smith', 'Kyle Broflovski', 'Stan Marsh', 'Kenny McCormick', 'Finn the Human', 'Jake the Dog', 'Bender', 'Philip J. Fry', 'Zoidberg', "Dexter (Dexter's Lab)", 'Dee Dee', 'Samurai Jack', 'Courage the Cowardly Dog', 'Ed (Ed, Edd n Eddy)', 'Ben Tennyson', 'Jimmy Neutron', 'Cosmo']
]

ACTORS = [
    "Tom Hanks", "Leonardo DiCaprio", "Meryl Streep", "Denzel Washington", "Morgan Freeman",
    "Brad Pitt", "Angelina Jolie", "Natalie Portman", "Johnny Depp", "Robert Downey Jr.",
    "Scarlett Johansson", "Keanu Reeves", "Emma Stone", "Ryan Reynolds", "Anne Hathaway",
    "Chris Hemsworth", "Jennifer Lawrence", "Viola Davis", "Will Smith", "Christian Bale",
    "Tom Cruise", "Julia Roberts", "Hugh Jackman", "Cillian Murphy", "Daniel Day-Lewis",
    "Joaquin Phoenix", "Michael Fassbender", "Jessica Chastain", "Amy Adams", "Nicole Kidman",
    "Kate Winslet", "Cate Blanchett", "Charlize Theron", "Zac Efron", "Dwayne Johnson",
    "Jason Momoa", "Idris Elba", "Jake Gyllenhaal", "Rachel McAdams", "Emily Blunt",
    "Rami Malek", "Millie Bobby Brown", "Florence Pugh", "Zendaya", "Austin Butler",
    "Ana de Armas", "Pedro Pascal", "Diego Luna", "Paul Mescal", "Timothée Chalamet"
]



import wikipedia

def filter(characters):
    valid_characters = []
    for name in characters:
        try:
            page = wikipedia.summary(name)
            if page:
                valid_characters.append(name)
        except Exception as e:
            continue
    print(valid_characters)
    return valid_characters


#valid_superheroes = filter(SUPERHEROES)
valid_politicans = filter(POLITICIANS)
#valid_cartoons = filter(CARTOONS)
#valid_actors = filter(ACTORS)