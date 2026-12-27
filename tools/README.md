# Drawing the profile

The [river](../art/dusk.svg) is a 480 × 212 scene. The clouds move behind the lettering, the train travels behind the trees, and the paddle rotates independently of the boat. Click the scene on the profile to [steer the canoe](https://yashportfolio-blush.vercel.app/).

- [draw.py](draw.py) builds the landscape, bitmap lettering, and reusable SVG shapes.
- [covers.py](covers.py) draws the three project illustrations and the hidden cat.
- [city.py](city.py) turns GitHub’s daily contribution counts into the [skyline](../dist/city.svg). Each week has a nine-pixel lot, oldest on the left. The tower rises by up to 66 pixels above a five-pixel foundation. Its height follows log(1 + weekly count), scaled to the busiest week, so a single busy week leaves the quieter weeks visible. The lights are decorative.

The SVGs carry their own CSS animations. They use no scripts, remote fonts, or external images. With reduced motion enabled, each illustration stays on a still frame.

## Redraw locally

From the repository root, use Python 3.10 or newer. The river and covers only need the standard library.

~~~sh
python tools/draw.py
python tools/covers.py
~~~

The [daily workflow](../.github/workflows/snake.yml) uses GitHub CLI and its built-in Actions token to update the skyline and the contribution snake. To preview the skyline locally with an authenticated GitHub CLI, run the following command.

~~~sh
python tools/city.py
~~~

Your login may see different totals. Let the workflow publish the public version. For an offline preview, pass a JSON file containing the GraphQL contributionCalendar object as the first argument to city.py.
