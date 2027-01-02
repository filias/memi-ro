"""Memi Romania - practise your memory of Romania."""

from memi_engine import MemiConfig, create_app

# Import providers to register them
import memi_ro.providers  # noqa: F401
from memi_ro.descriptions import DESCRIPTIONS

# The home page's empty card shows Romania's outline in one colour above
# "pick a category". The engine has no setting for that, so this rides on
# analytics_html (raw HTML at the bottom of every page, after app.js): while
# the card still says "pick a category", put the map above the text.
# Loading a category replaces the card's text, so the map goes with it.
# static/map-romania.png: the outline of Wikimedia Commons' "Flag map of
# Romania.svg" (public domain), in one colour.
HOME_CARD_HTML = """
<style>
    #status.home { width: 100%; text-align: center; }
    #status .home-map, #done-art .home-map { display: block; width: 80%; margin: 0 auto 1.5rem; }
</style>
<script>
(function () {
    var status = document.getElementById('status');
    if (status && status.textContent.trim() === 'pick a category') {
        status.classList.add('home');
        status.insertAdjacentHTML('afterbegin', '<img class="home-map" src="/static/map-romania.png" alt="Romania">');
    }
})();
</script>
"""

config = MemiConfig(
    # Details panel beside the card on reveal: the Wikipedia intro and, for
    # places, a map.
    layout="enriched",
    wikipedia_lang="en",
    title="memi romania",
    subtitle="practise your memory of Romania",
    # Search and link previews (see memi_engine/seo.py): what Google shows
    # for the home page and for each category's landing page.
    description="Free picture quiz about Romania: name its counties, cities, sights, food, kings and famous people, and learn Romanian words.",
    home_title="memi romania — picture quiz about Romania",
    category_title="{category} picture quiz — {title}",
    category_description="{category}: {count} cards to name from memory. {description}",
    category_intro="{count} cards in this category. Look at each picture and try to name it before you reveal the answer.",
    category_descriptions=DESCRIPTIONS,
    # IndexNow (Bing and others): public by design, served at /<key>.txt.
    indexnow_key="1b0213ab077d4c96906655385846cb2a",
    favicon_color="#002B7F",
    # GoatCounter (privacy-friendly, no cookies), memi-ro's own site.
    analytics_html=(
        '<script data-goatcounter="https://memi-ro.goatcounter.com/count"'
        ' async src="//gc.zgo.at/count.js"></script>'
    ) + HOME_CARD_HTML,
    sponsor_url="https://github.com/sponsors/filias",
    sponsor_text="sponsor",
    # The memi.games landing page, then every other public edition (memi
    # mallorca is private), in the landing page's order.
    related_sites=[
        {"name": "memi.games", "url": "https://memi.games"},
        {"name": "memi world", "url": "https://world.memi.games"},
        {"name": "memi portugal", "url": "https://pt.memi.games"},
        {"name": "memi lisboa", "url": "https://lx.memi.games"},
        {"name": "memi slovensko", "url": "https://sk.memi.games"},
        {"name": "memi united states", "url": "https://us.memi.games"},
        {"name": "memi pyrenees", "url": "https://py.memi.games"},
        {"name": "memi kraków", "url": "https://kr.memi.games"},
    ],
    about_html="""
        <p>Memi Romania is a memory game about Romania. Counties, sights,
        food, famous people &mdash; there's always something new to
        learn.</p>

        <h2>How to play</h2>
        <p>Pick a category, look at the picture and try to name it before revealing
        the answer. No accounts, no scores, no time limits &mdash; just you and your
        memory.</p>
        <ul>
            <li><strong>To learn:</strong> when you don't know one, reveal the answer
            and read about it &mdash; each time strengthens the link between the
            picture and the name.</li>
            <li><strong>To test yourself:</strong> once a category feels familiar, go
            through it and see how many you can name without revealing.</li>
        </ul>

        <h2>Play with your friends</h2>
        <p>Memi is more fun with someone else. Every card has a share button right
        next to its question:</p>
        <ul>
            <li><strong>ask a friend:</strong> sends the card without its answer.
            Your friend sees the picture and the question and has to name it before
            revealing it &mdash; send the one that stumped you, or one you bet
            they'll get wrong.</li>
            <li><strong>share the answer:</strong> once revealed, sends the card
            with its answer, to pass on something you've just learned.</li>
        </ul>
        <p>The link opens straight on that card, with its picture as the preview in
        WhatsApp, Signal, Slack and the like, and nobody needs an account. The
        address bar always holds a link to the category you're playing, too, so you
        can send a whole category.</p>
        <p>Some ideas: send someone a card a day, get ready for a trip together with
        the cards of the place you're going to, or play a category at the table,
        taking turns.</p>

        <h2>More features</h2>
        <ul>
            <li><strong>clues:</strong> shows the answer's first letter, then the
            next, and so on &mdash; for when the name is on the tip of your
            tongue.</li>
            <li><strong>on reveal:</strong> a short summary sits beside the card
            (below it on phones), with a map for some places; <em>know more</em>
            opens the whole Wikipedia article.</li>
            <li><strong>listen:</strong> on language cards, the speaker button says
            the Romanian out loud.</li>
            <li><strong>report:</strong> flags a card whose picture doesn't match its
            answer (a wrong or broken picture), so it gets fixed.</li>
        </ul>

        <h2>Why it works</h2>
        <p>This is a simple form of <em>active recall</em> &mdash; pulling
        information out of memory instead of re-reading it. The <em>testing
        effect</em>, well documented in cognitive psychology, shows that retrieval
        practice builds more durable memory traces than re-exposure alone.</p>
        <p>Because each prompt is a picture, the game also leverages the
        <em>picture superiority effect</em>: images are encoded more richly than
        words and are easier to retrieve later. Naming the item is a form of
        <em>cued recall</em>, sitting between simple recognition (&ldquo;have I seen
        this before?&rdquo;) and unaided <em>free recall</em>.</p>
        <p>Short, frequent sessions outperform long ones &mdash; the <em>spacing
        effect</em>. A few minutes a day is enough.</p>
        <h2>Credits</h2>
        <p>Images and descriptions from Wikipedia and Wikimedia Commons, under
        their Creative Commons licences. Romanian recordings by native
        speakers for <a href="https://lingualibre.org">Lingua Libre</a>
        (CC BY-SA 4.0 / CC0; speakers listed in
        <a href="https://github.com/filias/memi-ro/blob/main/static/audio/CREDITS.md">CREDITS.md</a>).
        Maps &copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>
        contributors.</p>
    """,
    # The "all done" card shows the same map as the home card.
    done_html='<img class="home-map" src="/static/map-romania.png" alt="Romania">',
)

import os
from flask import redirect

instance_static = os.path.join(os.path.dirname(__file__), "..", "static")
app = create_app(config, instance_static=instance_static)


# "monarchy 1859–1947" had an en dash, which the address dropped
# (/monarchy-18591947); the hyphen gives /monarchy-1859-1947.
@app.route("/monarchy-18591947")
def old_monarchy_link():
    return redirect("/monarchy-1859-1947", code=301)

if __name__ == "__main__":
    app.run(debug=True, port=8110)
