"""What each category is, for its landing page, side panel and search snippet.

Read by MemiConfig(category_descriptions=...). Each says what the card shows
and what to answer, with a few of the names people search for; {count} is the
category's size, kept current by the engine. Under ~160 characters, so the
search snippet shows it whole.
"""

DESCRIPTIONS = {
    # -- Culture --
    "culture:food": "Name {count} Romanian dishes and drinks from a photo, from sarmale, mici and mămăligă to papanași, cozonac and țuică.",
    "culture:sights": "Name {count} sights of Romania from a photo, from Bran and Peleș castles to Voroneț Monastery, the Merry Cemetery and the Transfăgărășan.",
    # -- Geography --
    "geography:cities": "Name {count} Romanian cities and towns from a photo, from Bucharest, Cluj-Napoca and Timișoara to Brașov, Sibiu and Sighișoara.",
    "geography:counties": "Name Romania's {count} counties, Bucharest included, from a map that highlights each one, from Alba and Brașov to Cluj, Constanța and Timiș.",
    # -- Language --
    "language:english → romanian": "Read the English, say it in Romanian: {count} everyday words and phrases, from hello and thank you to the bill, please, then listen to how they sound.",
    "language:romanian → english": "Hear and read the Romanian, name the English: {count} everyday words and phrases, from bună ziua and mulțumesc to noroc and poftă bună.",
    # -- Nature --
    "nature:animals": "Name {count} animals of Romania from photos, from the brown bear, wolf and lynx of the Carpathians to the pelicans of the Danube Delta.",
    "nature:plants": "Name {count} plants of Romania from photos, from edelweiss and the Norway spruce to the snowdrop, wild garlic and the Romanian peony.",
    # -- People --
    "people:before 1859": "Who is it? Recognise {count} figures of Romanian history before 1859, from Decebalus and Vlad the Impaler to Stephen the Great and Michael the Brave.",
    "people:monarchy 1859-1947": "Who is it? Recognise {count} Romanians of the monarchy years, from Carol I and Queen Marie to Mihai Eminescu, George Enescu and Constantin Brâncuși.",
    "people:since 1947": "Who is it? Recognise {count} Romanians since 1947, from Nicolae Ceaușescu and Eugène Ionesco to Nadia Comăneci, Gheorghe Hagi and Simona Halep.",
}
