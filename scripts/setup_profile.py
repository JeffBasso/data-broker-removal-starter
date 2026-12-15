"""Write config/profile.json from a few answers.

Two ways to run it:
  - On GitHub (easiest): Actions -> "Set up my profile" -> Run workflow. The form's answers arrive as
    SETUP_NAME, SETUP_EMAIL, SETUP_LOCATION, SETUP_CITY environment variables.
  - On your computer: python3 scripts/setup_profile.py   (it asks the questions)

Only the minimum is ever stored: full name, the dedicated opt-out Gmail address, state or country, optional city.
No street address, birthday, phone number or ID.
"""

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / 'config' / 'profile.json'

# US states whose privacy law the tool cites by name. Every other state uses 'us_other' (the broker's own policy).
US_LAW_STATES = {
    'california', 'colorado', 'connecticut', 'delaware', 'indiana', 'iowa', 'kentucky', 'maryland', 'minnesota',
    'montana', 'nebraska', 'new hampshire', 'new jersey', 'oregon', 'rhode island', 'tennessee', 'texas', 'utah',
    'virginia',
}
US_STATES = US_LAW_STATES | {
    'alabama', 'alaska', 'arizona', 'arkansas', 'florida', 'georgia', 'hawaii', 'idaho', 'illinois', 'kansas',
    'louisiana', 'maine', 'massachusetts', 'michigan', 'mississippi', 'missouri', 'nevada', 'new mexico', 'new york',
    'north carolina', 'north dakota', 'ohio', 'oklahoma', 'pennsylvania', 'south carolina', 'south dakota', 'vermont',
    'washington', 'west virginia', 'wisconsin', 'wyoming', 'district of columbia', 'puerto rico',
}
US_ABBREV = {
    'AL': 'alabama', 'AK': 'alaska', 'AZ': 'arizona', 'AR': 'arkansas', 'CA': 'california', 'CO': 'colorado',
    'CT': 'connecticut', 'DE': 'delaware', 'FL': 'florida', 'GA': 'georgia', 'HI': 'hawaii', 'ID': 'idaho',
    'IL': 'illinois', 'IN': 'indiana', 'IA': 'iowa', 'KS': 'kansas', 'KY': 'kentucky', 'LA': 'louisiana',
    'ME': 'maine', 'MD': 'maryland', 'MA': 'massachusetts', 'MI': 'michigan', 'MN': 'minnesota',
    'MS': 'mississippi', 'MO': 'missouri', 'MT': 'montana', 'NE': 'nebraska', 'NV': 'nevada', 'NH': 'new hampshire',
    'NJ': 'new jersey', 'NM': 'new mexico', 'NY': 'new york', 'NC': 'north carolina', 'ND': 'north dakota',
    'OH': 'ohio', 'OK': 'oklahoma', 'OR': 'oregon', 'PA': 'pennsylvania', 'RI': 'rhode island',
    'SC': 'south carolina', 'SD': 'south dakota', 'TN': 'tennessee', 'TX': 'texas', 'UT': 'utah', 'VT': 'vermont',
    'VA': 'virginia', 'WA': 'washington', 'WV': 'west virginia', 'WI': 'wisconsin', 'WY': 'wyoming',
    'DC': 'district of columbia', 'PR': 'puerto rico',
}
CANADA = {'alberta', 'british columbia', 'manitoba', 'new brunswick', 'newfoundland and labrador', 'nova scotia',
          'ontario', 'prince edward island', 'saskatchewan', 'northwest territories', 'nunavut', 'yukon', 'canada'}
EEA = {'austria', 'belgium', 'bulgaria', 'croatia', 'cyprus', 'czechia', 'czech republic', 'denmark', 'estonia',
       'finland', 'france', 'germany', 'greece', 'hungary', 'ireland', 'italy', 'latvia', 'lithuania', 'luxembourg',
       'malta', 'netherlands', 'poland', 'portugal', 'romania', 'slovakia', 'slovenia', 'spain', 'sweden', 'norway',
       'iceland', 'liechtenstein'}
OTHER = {'united kingdom': 'uk', 'uk': 'uk', 'england': 'uk', 'scotland': 'uk', 'wales': 'uk',
         'northern ireland': 'uk', 'brazil': 'brazil', 'australia': 'australia', 'new zealand': 'new_zealand',
         'switzerland': 'switzerland', 'mexico': 'mexico', 'south africa': 'south_africa', 'japan': 'japan',
         'india': 'india', 'israel': 'israel', 'south korea': 'south_korea', 'singapore': 'singapore'}
EMAIL = re.compile(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$')


def place_for(location):
    """Turn 'Ohio', 'OH', 'Ontario' or 'Germany' into (region, country, place)."""
    raw = location.strip()
    key = US_ABBREV.get(raw.upper(), raw.lower().replace('.', '').strip())
    if key in US_STATES:
        place = key.replace(' ', '_') if key in US_LAW_STATES else 'us_other'
        return key.title().replace(' Of ', ' of '), 'United States', place
    if key == 'quebec':
        return 'Quebec', 'Canada', 'quebec'
    if key in CANADA:
        return ('' if key == 'canada' else key.title().replace(' And ', ' and ')), 'Canada', 'canada_other'
    if key in EEA:
        return '', key.title(), 'eu'
    if key in OTHER:
        return '', key.title() if key != 'uk' else 'United Kingdom', OTHER[key]
    return '', raw, 'other'


def check(name, email, location, city):
    problems = []
    if len(name.split()) < 2 or len(name) > 100 or any(c.isdigit() for c in name):
        problems.append('Full name: give your first and last name, as on official papers.')
    if not EMAIL.match(email):
        problems.append('Email: that does not look like an email address.')
    if not location.strip():
        problems.append('State: say which US state you live in (for example Ohio), or your country.')
    if any(c.isdigit() for c in city) or len(city) > 60:
        problems.append('City: just the city or town name, no street address or ZIP code. Or leave it empty.')
    return problems


def build(name, email, location, city):
    region, country, place = place_for(location)
    return {
        'name': ' '.join(name.split()),
        'email': email.strip().lower(),
        'known_emails': '',
        'city': ' '.join(city.split()),
        'region': region,
        'country': country,
        'place': place,
    }


def ask(question, default=''):
    answer = input(question + (f' [{default}]' if default else '') + ': ').strip()
    return answer or default


def main():
    from_form = 'SETUP_NAME' in os.environ
    if from_form:
        name, email = os.environ['SETUP_NAME'].strip(), os.environ['SETUP_EMAIL'].strip()
        location, city = os.environ['SETUP_LOCATION'].strip(), os.environ.get('SETUP_CITY', '').strip()
    else:
        print('A few questions. Your answers stay in this private repo; nothing is sent yet.\n')
        name = ask('Your full legal name')
        email = ask('The NEW Gmail address you made just for this (not your personal email)')
        location = ask('Your US state (for example Ohio), or your country if outside the US')
        city = ask('Your city (optional, press Enter to skip)')
    problems = check(name, email, location, city)
    if problems:
        sys.exit('Setup stopped, nothing was saved:\n- ' + '\n- '.join(problems))
    profile = build(name, email, location, city)
    PROFILE.parent.mkdir(parents=True, exist_ok=True)
    PROFILE.write_text(json.dumps(profile, indent=2) + '\n')
    where = ', '.join(x for x in (profile['city'], profile['region'], profile['country']) if x)
    print(f"Saved config/profile.json: {profile['name']}, {profile['email']}, {where} (letters use: {profile['place']}).")
    if profile['place'] == 'other':
        print('Note: that location is not in the built-in list, so letters rely on each broker\'s own privacy '
              'policy. If that is wrong, set "place" in config/profile.json to a key from the tool\'s laws.py.')
    if not from_form:
        print('\nNext: commit and push config/profile.json, then follow the "After setup" steps in README.md.')


if __name__ == '__main__':
    main()
