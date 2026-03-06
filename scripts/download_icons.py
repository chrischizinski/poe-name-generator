import requests
import os

# Create the icons directory if it doesn't exist
if not os.path.exists('icons'):
    os.makedirs('icons')

icon_urls = {
    'poe1_logo.png': 'https://upload.wikimedia.org/wikipedia/fr/a/a9/Path_of_Exile_Logo.png',
    'poe2_logo.png': 'https://www.poewiki.net/images/2/2a/Path_of_Exile_2_logo.png',
    # PoE 1 Classes
    'Marauder.png': 'https://static.wikia.nocookie.net/pathofexile_gamepedia/images/3/3d/Marauder_Portrait.png',
    'Duelist.png': 'https://static.wikia.nocookie.net/pathofexile_gamepedia/images/3/3d/Duelist_Portrait.png',
    'Ranger.png': 'https://static.wikia.nocookie.net/pathofexile_gamepedia/images/9/9f/Ranger_Portrait.png',
    'Shadow.png': 'https://static.wikia.nocookie.net/pathofexile_gamepedia/images/f/f8/Shadow_Portrait.png',
    'Witch.png': 'https://static.wikia.nocookie.net/pathofexile_gamepedia/images/2/25/Witch_Portrait.png',
    'Templar.png': 'https://static.wikia.nocookie.net/pathofexile_gamepedia/images/a/a2/Templar_Portrait.png',
    'Scion.png': 'https://static.wikia.nocookie.net/pathofexile_gamepedia/images/c/c3/Scion_Portrait.png',
    # PoE 2 Classes
    'Warrior.png': 'https://www.poe2wiki.net/images/c/c6/Warrior_portrait.png',
    'Huntress.png': 'https://www.poe2wiki.net/images/a/a8/Huntress_portrait.png',
    'Sorceress.png': 'https://www.poe2wiki.net/images/d/d2/Sorceress_portrait.png',
    'Monk.png': 'https://www.poe2wiki.net/images/e/e9/Monk_portrait.png',
    'poe2_Ranger.png': 'https://www.poe2wiki.net/images/f/f9/Ranger_portrait.png', # Renamed to avoid conflict
    'Mercenary.png': 'https://www.poe2wiki.net/images/3/33/Mercenary_portrait.png',
    'Druid.png': 'https://www.poe2wiki.net/images/7/75/Druid_portrait.png'
}

for filename, url in icon_urls.items():
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        with open(os.path.join('icons', filename), 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"Successfully downloaded {filename}")
    except requests.exceptions.RequestException as e:
        print(f"Error downloading {url}: {e}")

print("Icon download process complete.")