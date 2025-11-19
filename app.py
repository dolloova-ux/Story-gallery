from flask import Flask, render_template, abort

app = Flask(__name__)

# Sample data for demonstration purposes. In a real application this would
# be stored in a database. Each artist has a unique slug used for URLs.
# Definition of the artists and their data. Each artist contains galleries
# with individual artworks including titles and prices. Prices are in GBP.
artists = {
    "diana-miss-dee": {
        "name": "Diana (Miss Dee)",
        "location": "Bristol, UK",
        "bio": (
            "Diana is a street photographer and storyteller based in Bristol. "
            "Her work explores the intersection of daily life and urban structures, "
            "often highlighting patterns and textures found in overlooked places."
        ),
        "avatar": "avatar_diana.jpg",
        "galleries": [
            {
                "title": "Belfast Shadows",
                "description": "An exploration of light and shadow across Belfast’s streets and alleyways.",
                "artworks": [
                    {"src": "belfast1.jpg", "title": "Shadowed Path", "price": 150},
                    {"src": "belfast2.jpg", "title": "Alley Light", "price": 160},
                    {"src": "belfast3.jpg", "title": "Wall Patterns", "price": 140},
                ],
            },
            {
                "title": "Spaces We Live In",
                "description": "Documenting the intimate spaces where daily life unfolds.",
                "artworks": [
                    {"src": "spaces1.jpg", "title": "Warm Corner", "price": 120},
                    {"src": "spaces2.jpg", "title": "Everyday Objects", "price": 110},
                    {"src": "spaces3.jpg", "title": "Window Light", "price": 130},
                ],
            },
        ],
        "expose": {
            "title": "Behind the Frame: Diana’s Story",
            "sections": [
                {
                    "heading": "Origin Story",
                    "content": (
                        "Diana began her journey into photography as a teenager, capturing candid moments "
                        "around her neighbourhood. Over time, she developed a unique eye for storytelling "
                        "through the lens."
                    ),
                },
                {
                    "heading": "Process & Philosophy",
                    "content": (
                        "Her process involves immersing herself in the environment and waiting patiently "
                        "for the right moment. She believes every alleyway and building has a story to tell."
                    ),
                },
                {
                    "heading": "Behind the Scenes",
                    "content": (
                        "Diana often shoots early in the morning when the streets are quiet. She uses a "
                        "mix of analog and digital cameras and enjoys experimenting with double exposures."
                    ),
                },
            ],
        },
    },
    "luca-valentine": {
        "name": "Luca Valentine",
        "location": "London, UK",
        "bio": (
            "Luca is a painter whose vibrant abstracts are inspired by the chaos and colour of "
            "metropolitan life. His large canvases are noted for their energetic brush strokes "
            "and vivid palettes."
        ),
        "avatar": "avatar_luca.jpg",
        "galleries": [
            {
                "title": "Chaos & Colour",
                "description": "A series of abstract paintings representing the dynamism of city living.",
                "artworks": [
                    {"src": "chaos1.jpg", "title": "Energetic Swirl", "price": 200},
                    {"src": "chaos2.jpg", "title": "City Rhythm", "price": 220},
                    {"src": "chaos3.jpg", "title": "Spectrum Dance", "price": 210},
                ],
            },
            {
                "title": "Urban Dreams",
                "description": "Explorations of subconscious imagery juxtaposed with urban motifs.",
                "artworks": [
                    {"src": "dream1.jpg", "title": "Neon Mirage", "price": 190},
                    {"src": "dream2.jpg", "title": "Skyline Blur", "price": 180},
                    {"src": "dream3.jpg", "title": "Night Pulse", "price": 195},
                ],
            },
        ],
        "expose": {
            "title": "Colour in Motion: A Portrait of Luca Valentine",
            "sections": [
                {
                    "heading": "Early Life",
                    "content": (
                        "Born in London, Luca found solace in painting during long rainy afternoons. "
                        "He studied fine art at Central Saint Martins and quickly garnered attention for "
                        "his expressive use of colour."
                    ),
                },
                {
                    "heading": "Artistic Approach",
                    "content": (
                        "Luca works in a spontaneous, gestural style. He layers paint thickly and "
                        "scrapes back into it to reveal hidden textures beneath."
                    ),
                },
                {
                    "heading": "Future Projects",
                    "content": (
                        "Luca plans to collaborate with musicians and dancers to create immersive "
                        "multimedia installations combining painting, sound, and movement."
                    ),
                },
            ],
        },
    },
}


@app.route('/')
def home():
    """Render the home page."""
    return render_template('home.html', artists=artists)


@app.route('/artists')
def list_artists():
    """Render a page listing all artists."""
    return render_template('artists.html', artists=artists)


@app.route('/artist/<slug>')
def artist_detail(slug):
    """Render a detailed page for an individual artist."""
    artist = artists.get(slug)
    if not artist:
        abort(404)
    return render_template('artist.html', artist=artist)


# Cart and chat routes
@app.route('/cart')
def cart_page():
    """Render the shopping cart page."""
    return render_template('cart.html')


@app.route('/chat')
def chat_page():
    """Render the chat room."""
    return render_template('chat.html')


if __name__ == '__main__':
    # Run in debug mode when executed directly
    app.run(debug=True, host='0.0.0.0')