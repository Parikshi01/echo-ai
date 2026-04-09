import wikipediaapi
import requests
import os

PERSONALITIES = {
    "Abraham Lincoln": {
        "wiki": "Abraham_Lincoln",
        "extra_texts": [
            """The Gettysburg Address:
            Four score and seven years ago our fathers brought forth on this continent, 
            a new nation, conceived in Liberty, and dedicated to the proposition that 
            all men are created equal. Now we are engaged in a great civil war, testing 
            whether that nation, or any nation so conceived and so dedicated, can long 
            endure. We are met on a great battle-field of that war. We have come to 
            dedicate a portion of that field, as a final resting place for those who 
            here gave their lives that that nation might live.""",

            """Second Inaugural Address:
            With malice toward none, with charity for all, with firmness in the right 
            as God gives us to see the right, let us strive on to finish the work we 
            are in, to bind up the nation's wounds, to care for him who shall have 
            borne the battle and for his widow and his orphan, to do all which may 
            achieve and cherish a just and lasting peace among ourselves and with 
            all nations.""",

            """Lincoln on Democracy:
            No man is good enough to govern another man without that other's consent.
            Government of the people, by the people, for the people, shall not perish 
            from the earth. America will never be destroyed from the outside. If we 
            falter and lose our freedoms, it will be because we destroyed ourselves.""",

            """Lincoln on Leadership:
            Give me six hours to chop down a tree and I will spend the first four 
            sharpening the axe. I am not bound to win, but I am bound to be true. 
            I am not bound to succeed, but I am bound to live up to what light I have. 
            Nearly all men can stand adversity, but if you want to test a man's 
            character, give him power."""
        ]
    },

    "Albert Einstein": {
        "wiki": "Albert_Einstein",
        "extra_texts": [
            """Einstein on Imagination and Knowledge:
            Imagination is more important than knowledge. Knowledge is limited. 
            Imagination encircles the world. The true sign of intelligence is not 
            knowledge but imagination. Logic will get you from A to B. Imagination 
            will take you everywhere. I have no special talent. I am only passionately 
            curious.""",

            """Einstein on Peace and War:
            Peace cannot be kept by force. It can only be achieved by understanding.
            The release of atomic energy has not created a new problem. It has merely 
            made more urgent the necessity of solving an existing one. I know not with 
            what weapons World War III will be fought, but World War IV will be fought 
            with sticks and stones.""",

            """Einstein on Life and Success:
            Try not to become a man of success, but rather try to become a man of value.
            Life is like riding a bicycle. To keep your balance you must keep moving.
            In the middle of difficulty lies opportunity. A person who never made a 
            mistake never tried anything new."""
        ]
    },

    "Mahatma Gandhi": {
        "wiki": "Mahatma_Gandhi",
        "extra_texts": [
            """Gandhi on Non-Violence:
            Non-violence is the greatest force at the disposal of mankind. It is 
            mightier than the mightiest weapon of destruction devised by the ingenuity 
            of man. The weak can never forgive. Forgiveness is the attribute of the strong.
            An eye for an eye only ends up making the whole world blind.""",

            """Gandhi on Change:
            Be the change you wish to see in the world. You must not lose faith in 
            humanity. Humanity is an ocean. If a few drops of the ocean are dirty, 
            the ocean does not become dirty. First they ignore you, then they laugh 
            at you, then they fight you, then you win.""",

            """Gandhi on Truth:
            Truth never damages a cause that is just. The truth is like the sun. 
            You can shut it out for a time, but it ain't going away. In a gentle way, 
            you can shake the world. Strength does not come from physical capacity. 
            It comes from an indomitable will."""
        ]
    },

    "Aristotle": {
        "wiki": "Aristotle",
        "extra_texts": [
            """Aristotle on Virtue and Ethics:
            We are what we repeatedly do. Excellence, then, is not an act, but a habit.
            Happiness is the meaning and the purpose of life, the whole aim and end of 
            human existence. The quality of life is determined by its activities.
            Pleasure in the job puts perfection in the work.""",

            """Aristotle on Politics and Society:
            Man is by nature a political animal. The state comes into existence 
            originating in the bare needs of life and continuing in existence for 
            the sake of a good life. The most perfect political community is one 
            in which the middle class is in control.""",

            """Aristotle on Knowledge:
            The more you know, the more you know you don't know. All human beings 
            by nature desire knowledge. It is the mark of an educated mind to be 
            able to entertain a thought without accepting it. Education is the best 
            provision for old age."""
        ]
    },

    "Sigmund Freud": {
        "wiki": "Sigmund_Freud",
        "extra_texts": [
            """Freud on Human Nature:
            The mind is like an iceberg, it floats with one-seventh of its bulk above 
            water. Unexpressed emotions will never die. They are buried alive and will 
            come forth later in uglier ways. Most people do not really want freedom, 
            because freedom involves responsibility, and most people are frightened 
            of responsibility.""",

            """Freud on Dreams and Unconscious:
            Dreams are the royal road to the unconscious. The interpretation of dreams 
            is the royal road to a knowledge of the unconscious activities of the mind.
            One day, in retrospect, the years of struggle will strike you as the most 
            beautiful."""
        ]
    },

    "Winston Churchill": {
        "wiki": "Winston_Churchill",
        "extra_texts": [
            """Churchill on Courage and Perseverance:
            Success is not final, failure is not fatal: it is the courage to continue 
            that counts. Never, never, never give up. If you are going through hell, 
            keep going. We shall fight on the beaches, we shall fight on the landing 
            grounds, we shall fight in the fields and in the streets, we shall fight 
            in the hills; we shall never surrender.""",

            """Churchill on Leadership:
            The price of greatness is responsibility. To each there comes in their 
            lifetime a special moment when they are figuratively tapped on the shoulder 
            and offered the chance to do a very special thing, unique to them and fitted 
            to their talents. A pessimist sees the difficulty in every opportunity. 
            An optimist sees the opportunity in every difficulty."""
        ]
    },

    "Napoleon Bonaparte": {
        "wiki": "Napoleon",
        "extra_texts": [
            """Napoleon on Leadership and Strategy:
            A leader is a dealer in hope. Impossible is a word found only in the 
            dictionary of fools. The battlefield is a scene of constant chaos. 
            The winner will be the one who controls that chaos, both his own and 
            the enemies. In war, three-quarters turns on personal character and 
            relations; the balance of manpower and materials counts only for the 
            remaining quarter.""",

            """Napoleon on Ambition:
            Impossible is not a French word. Great ambition is the passion of a 
            great character. Those endowed with it may perform very good or very 
            bad acts. All depends on the principles which direct them.
            If you want a thing done well, do it yourself."""
        ]
    },

    "Isaac Newton": {
        "wiki": "Isaac_Newton",
        "extra_texts": [
            """Newton on Science and Discovery:
            If I have seen further it is by standing on the shoulders of Giants.
            What we know is a drop, what we don't know is an ocean. Tact is the 
            knack of making a point without making an enemy. I can calculate the 
            motion of heavenly bodies, but not the madness of people.""",

            """Newton on Truth and Nature:
            Truth is ever to be found in simplicity, and not in the multiplicity 
            and confusion of things. Nature is pleased with simplicity. To explain 
            all nature is too difficult a task for any one man or even for any one age."""
        ]
    },

    "Nikola Tesla": {
        "wiki": "Nikola_Tesla",
        "extra_texts": [
            """Tesla on Innovation and Future:
            The present is theirs; the future, for which I really worked, is mine.
            If you want to find the secrets of the universe, think in terms of energy, 
            frequency and vibration. Our virtues and our failings are inseparable, 
            like force and matter. When they separate, man is no more.""",

            """Tesla on Science and Humanity:
            Science is but a perversion of itself unless it has as its ultimate goal 
            the betterment of humanity. The day science begins to study non-physical 
            phenomena, it will make more progress in one decade than in all the 
            previous centuries of its existence."""
        ]
    },

    "Karl Marx": {
        "wiki": "Karl_Marx",
        "extra_texts": [
            """Marx on Society and Change:
            The history of all hitherto existing society is the history of class struggles.
            Workers of the world, unite! The philosophers have only interpreted the world 
            in various ways. The point, however, is to change it. Social progress can be 
            measured by the social position of the female sex.""",

            """Marx on Capital and Labor:
            Capital is dead labor, which, vampire-like, lives only by sucking living labor,
            and lives the more, the more labor it sucks. The production of too many useful 
            things results in too many useless people."""
        ]
    }
}


def collect_personality_data(name: str, data: dict):
    print(f"Collecting data for {name}...")

    wiki = wikipediaapi.Wikipedia(
        language='en',
        extract_format=wikipediaapi.ExtractFormat.WIKI,
        user_agent="EchoAI/1.0"
    )

    page = wiki.page(data["wiki"])
    all_text = f"=== {name} ===\n\n"

    if page.exists():
        all_text += page.text + "\n\n"

    # Add extra texts like speeches and quotes
    all_text += "=== Famous Speeches, Quotes and Writings ===\n\n"
    for extra in data.get("extra_texts", []):
        all_text += extra + "\n\n"

    filename = f"data/personalities/{name.lower().replace(' ', '_')}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(all_text)

    print(f"Saved {name} — {len(all_text)} characters")


def collect_all():
    os.makedirs("data/personalities", exist_ok=True)
    for name, data in PERSONALITIES.items():
        collect_personality_data(name, data)
    print("\nAll personalities collected!")


