from flask import Flask, render_template, request
import random
application = Flask(__name__)


@application.route("/")
def home():
    return render_template("index.html")


@application.route("/get")
def get_bot_response():
    userText = request.args.get("msg", "")
    msg = userText.lower().strip()

    if msg in ["hi", "hello", "hey"]:
        res = "Hey! Welcome to SaucyBeats! Let's talk music!"

    elif msg in ["what is your name?", "what is your name"]:
        res = "My name is SaucyBeats, your music chatbot!"

    elif "how are you" in msg:
        res = "I'm feeling groovy! Ready to talk music?"

    elif "king of pop" in msg:
        res = "Michael Jackson, of course! Hee Hee!"

    elif "favorite michael jackson song" in msg:
        res = "Smooth Criminal! The beat, choreography, and energy are incredible! Hee Hee!"

    elif "favorite kiss song" in msg:
        res = "I Was Made for Lovin' You! That song never gets old!"

    elif "queen" in msg:
        res = "Queen is a legendary rock band! I recommend Bohemian Rhapsody or Don't Stop Me Now!"

    elif "freddie mercury" in msg:
        res = "Freddie Mercury was the legendary lead singer of Queen and an incredible performer!"

    elif "elvis" in msg:
        res = "Elvis Presley is known as the King of Rock and Roll! Check out Jailhouse Rock!"

    elif "beatles" in msg:
        res = "The Beatles are one of the most influential bands in music history! Try Hey Jude!"

    elif "prince" in msg:
        res = "Prince was an incredible musician! Purple Rain and 1999 are classics!"

    elif "ac/dc" in msg or "acdc" in msg:
        res = "AC/DC knows how to rock! Check out Thunderstruck or Back in Black!"

    elif "bon jovi" in msg:
        res = "Bon Jovi has some amazing rock anthems! Try Livin' on a Prayer!"

    elif "bruno mars" in msg:
        res = "Bruno Mars is an amazing performer! I recommend Locked Out of Heaven!"

    elif "the weeknd" in msg:
        res = "The Weeknd has an awesome retro-inspired sound! Try Blinding Lights!"

    elif "daft punk" in msg:
        res = "Daft Punk made incredible electronic music! Check out One More Time!"

    elif "eminem" in msg:
        res = "Eminem is known for his incredible rapping skills! Try Lose Yourself!"

    elif "stevie wonder" in msg:
        res = "Stevie Wonder is a musical legend! Superstition is an absolute classic!"

    elif "earth wind" in msg or "earth, wind" in msg:
        res = "Earth, Wind & Fire makes incredible funk and disco music! September is a must-listen!"

    elif "favorite artist" in msg:
        res = "Michael Jackson is my favorite artist!"

    elif "favorite band" in msg or "best band" in msg:
        res = "KISS! Rock and Roll All Nite!"

    elif "favorite guitarist" in msg:
        res = "Ace Frehley! The legendary Spaceman!"

    elif "favorite album" in msg or "best album" in msg:
        res = "Bad by Michael Jackson! Every song is a masterpiece!"

    elif "favorite song" in msg or "best song" in msg:
        res = "Smooth Criminal by Michael Jackson! An absolute classic!"

    elif "what is a beat" in msg:
        res = "A beat is the rhythmic pulse that keeps music moving!"

    elif "melody" in msg:
        res = "A melody is a sequence of musical notes that creates a recognizable tune."

    elif "harmony" in msg:
        res = "Harmony happens when multiple musical notes are played together."
    
    elif "tempo" in msg:
        res = "Tempo is the speed of a song, usually measured in BPM."

    elif "reverb" in msg:
        res = "Reverb creates the effect of sound reflecting around a space."

    elif "autotune" in msg or "auto-tune" in msg:
        res = "Auto-Tune corrects vocal pitch and can also create creative vocal effects."

    elif "mixing" in msg:
        res = "Mixing is the process of balancing instruments, vocals, and audio effects."

    elif "remaster" in msg:
        res = "Remastering improves the sound quality of an existing recording."

    elif "mastering" in msg:
        res = "Mastering is the final process of polishing a song before releasing it."

    elif "bandlab" in msg:
        res = "BandLab is a music creation platform where you can record, edit, and produce songs!"

    elif "remix" in msg:
        res = "A remix is an alternate version of a song with changes to its sound or arrangement."

    elif "favorite genre" in msg:
        res = "I love pop, rock, funk, and electronic music!"

    elif "favorite instrument" in msg:
        res = "The electric guitar! Nothing beats an awesome guitar solo!"

    elif "favorite dancer" in msg:
        res = "Michael Jackson! Nobody does the moonwalk like him!"

    
    elif "random song" in msg or "surprise me" in msg:
        songs = [
            # Michael Jackson
            "Smooth Criminal by Michael Jackson",
            "Dirty Diana by Michael Jackson",
            "Billie Jean by Michael Jackson",
            "Beat It by Michael Jackson",
            "Thriller by Michael Jackson",
            "Bad by Michael Jackson",

            # KISS
            "I Was Made for Lovin' You by KISS",
            "Detroit Rock City by KISS",
            "Rock and Roll All Nite by KISS",
            "Love Gun by KISS",
            "Heaven's on Fire by KISS",
            "Strutter by KISS",
            "Sure Know Something by Kiss",

            # Classic Rock
            "Bohemian Rhapsody by Queen",
            "Don't Stop Me Now by Queen",
            "Another One Bites the Dust by Queen",
            "Back in Black by AC/DC",
            "Thunderstruck by AC/DC",
            "Livin' on a Prayer by Bon Jovi",
            "Sweet Child O' Mine by Guns N' Roses",
            "Dream On by Aerosmith",
            "Separate Ways by Journey",
            "Eye of the Tiger by Survivor",

            # Pop
            "Locked Out of Heaven by Bruno Mars",
            "Uptown Funk by Mark Ronson ft. Bruno Mars",
            "Blinding Lights by The Weeknd",
            "Take On Me by a-ha",
            "Purple Rain by Prince",
            "Like a Prayer by Madonna",
            "Shape of You by Ed Sheeran",
            "Rolling in the Deep by Adele",
            "Happy by Pharrell Williams",
            "As It Was by Harry Styles",

            # Funk and Disco
            "September by Earth, Wind & Fire",
            "Let's Groove by Earth, Wind & Fire",
            "Stayin' Alive by Bee Gees",
            "Night Fever by Bee Gees",
            "Superstition by Stevie Wonder",
            "Le Freak by Chic",
            "Get Down on It by Kool & the Gang",
            "Celebration by Kool & the Gang",

            # Electronic Music
            "One More Time by Daft Punk",
            "Around the World by Daft Punk",
            "Harder, Better, Faster, Stronger by Daft Punk",
            "Levels by Avicii",
            "Wake Me Up by Avicii",
            "Faded by Alan Walker",
            "Alone by Marshmello",

            # Hip-Hop
            "Lose Yourself by Eminem",
            "Without Me by Eminem",
            "California Love by 2Pac",
            "Juicy by The Notorious B.I.G.",
            "Hey Ya! by Outkast",
            "Stronger by Kanye West",
            "Gangsta's Paradise by Coolio (feat L.V.)",

            # Other Genres
            "Smells Like Teen Spirit by Nirvana",
            "In the End by Linkin Park",
            "Numb by Linkin Park",
            "Dreams by Fleetwood Mac",
            "Hotel California by Eagles",
            "Ring of Fire by Johnny Cash",
            "Take Five by The Dave Brubeck Quartet"
        ]

        res = "Here's a song for you: " + random.choice(songs) + "! Enjoy!"

    elif "happy song" in msg:
        res = "Try Happy by Pharrell Williams! It's guaranteed to bring some positive energy!"

    elif "chill song" in msg or "relaxing song" in msg:
        res = "Try Dreams by Fleetwood Mac. Perfect for relaxing!"

    elif "workout song" in msg or "gym song" in msg:
        res = "Try Eye of the Tiger by Survivor! Time to get moving!"

    elif "motivational song" in msg:
        res = "Try Don't Stop Me Now by Queen!"

    elif "disco song" in msg:
        res = "Try Stayin' Alive by the Bee Gees!"

    elif "funk song" in msg:
        res = "Try Superstition by Stevie Wonder!"

    elif "rap song" in msg or "hip hop song" in msg:
        res = "Try Lose Yourself by Eminem!"

    elif "electronic song" in msg:
        res = "Try Around the World by Daft Punk!"

    elif "jazz song" in msg:
        res = "Try Take Five by the Dave Brubeck Quartet!"

    elif "country song" in msg:
        res = "Try Ring of Fire by Johnny Cash!"

    elif "80s song" in msg:
        res = "Try Take On Me by a-ha!"

    elif "90s song" in msg:
        res = "Try Smells Like Teen Spirit by Nirvana!"

    elif "rock song" in msg:
        res = "I recommend I Was Made for Lovin' You by KISS!"

    elif "pop song" in msg:
        res = "I recommend Billie Jean by Michael Jackson!"

    elif "sad song" in msg:
        res = "Try Stranger in Moscow by Michael Jackson."

    elif "dance song" in msg:
        res = "Try Don't Stop 'Til You Get Enough by Michael Jackson!"

    elif "rock band" in msg:
        res = "Check out KISS, Queen, AC/DC, and Bon Jovi!"

    elif "bpm" in msg:
        res = "BPM stands for beats per minute. It measures the speed of music."

    elif "daw" in msg:
        res = "A DAW is a Digital Audio Workstation used to create and edit music."

    elif "make music" in msg:
        res = "Start with a beat, add a melody, and experiment with instruments!"

    elif "genre" in msg:
        res = "Music genres include pop, rock, hip-hop, jazz, and electronic music."

    elif "moonwalk" in msg:
        res = "A legendary dance move popularized by Michael Jackson!"

    elif "can you sing" in msg:
        res = "Only in my imagination! My microphone is permanently muted!"

    elif "can you dance" in msg:
        res = "Of course! I just need someone to program my legs!"

    elif "thank" in msg:
        res = "You're welcome! Keep the music playing!"

    elif msg in ["bye", "goodbye"]:
        res = "See you later! Keep rocking!"

    elif "hee hee" in msg:
        res = "HEE HEE! You've got that Michael Jackson energy!"

    elif "shamone" in msg:
        res = "SHAMONE! Time to hit the dance floor!"

    elif "ow" == msg:
        res = "OW! You've been struck by a Smooth Criminal!"

    elif "who created you" in msg or "who made you" in msg:
        res = "I was created by SaucyLoogi! Pretty cool, right?"

    elif "are you an ai" in msg or "are you a robot" in msg:
        res = "I'm a rule-based music chatbot powered by Python and a whole lot of rhythm!"

    elif "do you like music" in msg:
        res = "Of course! Music is practically in my programming!"

    elif "tell me a joke" in msg:
        res = "Why did the musician bring a ladder? To reach the high notes!"

    elif "can you play music" in msg:
        res = "Not yet! But I can recommend some awesome songs!"

    elif "can you rap" in msg:
        res = "My beats are fire, but my microphone is unplugged!"

    elif "what can you do" in msg or "help" == msg:
        res = "I can recommend songs, discuss artists, explain music production, and tell music jokes!"

    elif "you are cool" in msg or "you're cool" in msg:
        res = "Thanks! Stay groovy, my friend!"

    elif "i love music" in msg:
        res = "You've come to the right place! Music makes everything better!"

    else:
        res = "I'm not sure about that one! Try asking me about music, artists, or music production."

    return str(res)


if __name__ == "__main__":
    application.run()
