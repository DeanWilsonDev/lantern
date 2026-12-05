#!/usr/bin/env python3
"""Writes the three language schools, their people and where they stand, from tools/school_texts.py.

- content/packs/german/schools/<id>.calamus: each school (contract/school.nyx).
- content/packs/german/people/<id>.calamus: each teacher, rival and classmate (contract/school-person.nyx), the rival's
  scenes on the journey with them.
- content/packs/german/dialogs/school-<id>.calamus: what each of them says when the player talks to them.
- content/packs/german/extras/school-<school>.calamus: everyone from a school, standing in its building in Sternheim,
  so the player can meet the other schools' people too.
- content/packs/german/extras/rival-<id>-outing.calamus: each rival where they go when they aren't at their school.
- Each person's week (contract/person-task.nyx): class at their school on weekdays at its class time, a rival's outing,
  and otherwise around the school until night, when they're at home and nowhere to be met. Students learn German class
  by class (`languageGrowth`).
- content/packs/german/extras/rival-on-the-road.calamus: the three rivals on the Field Lane, each shown only to a
  player of their school and gone once the first badge is won.

The writing is a placeholder. Edit school_texts.py and run it again from anywhere:

    python3 games/lexifera/tools/schools.py
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import school_texts  # noqa: E402

PACK_DIRECTORY = pathlib.Path(__file__).resolve().parent.parent / "content" / "packs" / "german"
ROAD_AREA = "feldweg"
ROAD_SPOT = (10, 34)
FIRST_BADGE_FLAG = "won:gym-steiner"
PERSON_COLOURS = ["3A6EA5", "A55A3A", "5A8A4A", "8A4A8A", "C08A30", "2E7A7A", "9A3A4A", "6A6A3A"]
HAIR_COLOURS = ["2A1E18", "6A4428", "C9A060", "1E1A18", "8A8A8A", "B05A2A"]


def quoted(text):
    return json.dumps(text, ensure_ascii=False)


def text_list(lines, indent="*   "):
    return [f"{indent}- {quoted(line)}" for line in lines]


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def school_rival(school_id):
    return next(person for person in school_texts.PEOPLE if person["school"] == school_id and person["role"] == "rival")


def school_teacher(school_id):
    return next(person for person in school_texts.PEOPLE if person["school"] == school_id and person["role"] == "teacher")


def render_school(school):
    lines = ["@version 1", "@type School", ""]
    lines.append(f"* displayName : {quoted(school['displayName'])}")
    lines.append(f"* kind : {quoted(school['kind'])}")
    lines.append(f"* headline : {quoted(school['headline'])}")
    lines.append("* profile:")
    lines += text_list(school["profile"])
    lines.append(f"* teacherId : {quoted(school_teacher(school['id'])['id'])}")
    lines.append(f"* rivalId : {quoted(school_rival(school['id'])['id'])}")
    for field_name in ("experiencePercent", "tipWordLevel", "glossesUntilBadges", "allyBonusPercent"):
        if field_name in school:
            lines.append(f"* {field_name} : {school[field_name]}")
    lines.append(f"* classTime : {quoted(school['classTime'])}")
    lines.append(f"* areaId : {quoted(school['areaId'])}")
    lines.append(f"* order : {school['order']}")
    return lines


WEEKDAYS = ["monday", "tuesday", "wednesday", "thursday", "friday"]
DAYTIME = ["morning", "afternoon", "evening"]


def render_task(weekdays, day_parts, area_id, spot, activity, teaches, urgency, importance, doing=""):
    lines = ["*   -"]
    lines.append("*     weekdays : [" + ", ".join(quoted(day) for day in weekdays) + "]")
    lines.append("*     dayParts : [" + ", ".join(quoted(part) for part in day_parts) + "]")
    lines.append(f"*     areaId : {quoted(area_id)}")
    lines.append(f"*     spot : {quoted(spot)}")
    lines.append(f"*     activity : {quoted(activity)}")
    if doing:
        lines.append(f"*     doing : {quoted(doing)}")
    if teaches:
        lines.append(f"*     teaches : {quoted(teaches)}")
    lines.append(f"*     urgency : {urgency:.1f}")
    lines.append(f"*     importance : {importance:.1f}")
    return lines


def render_schedule(person, school):
    spot = f"school-{person['id']}"
    lines = ["* schedule:"]
    if person["id"] in school_texts.RIVAL_OUTINGS:
        area_id, _, weekdays, day_parts, activity, urgency, importance, doing, _ = school_texts.RIVAL_OUTINGS[person["id"]]
        lines += render_task(weekdays, day_parts, area_id, f"rival-{person['id']}-outing", activity, "", urgency, importance, doing)
    lines += render_task(WEEKDAYS, [school["classTime"]], school["areaId"], spot, "class", "de", 0.6, 0.9)
    lines += render_task([], DAYTIME, school["areaId"], spot, "out", "", 0.2, 0.3)
    if person["role"] != "teacher":
        per_step = person.get("classesPerStep", school_texts.CLASSES_PER_STEP[school["id"]])
        lines.append("* languageGrowth:")
        lines.append("*   -")
        lines.append('*     language : "de"')
        lines.append(f"*     classesPerStep : {per_step}")
        lines.append("*     cap : 12")
    return lines


def render_attraction(person_id):
    if person_id not in school_texts.ATTRACTION:
        return []
    traits, likes, likes_personality, receptivity, interest = school_texts.ATTRACTION[person_id]
    lines = ["* attraction:"]
    lines.append("*   traits : [" + ", ".join(quoted(trait) for trait in traits) + "]")
    if likes:
        lines.append("*   likes:")
        for tag, weight in likes.items():
            lines.append(f"*     {tag} : {weight}")
    if likes_personality:
        lines.append("*   likesPersonality:")
        for dimension, value in likes_personality.items():
            lines.append(f"*     {dimension} : {value}")
    lines.append(f"*   receptivity : {receptivity}")
    lines.append("*   romanticInterest : [" + ", ".join(quoted(sex) for sex in interest) + "]")
    return lines


def render_person(person, home_area_id):
    lines = ["@version 1", "@type Person", ""]
    lines.append(f"* displayName : {quoted(person['name'])}")
    lines.append(f"* sex : {quoted(person['sex'])}")
    lines.append(f"* age : {person['age']}")
    lines.append(f"* role : {quoted(person['role'])}")
    lines.append(f"* school : {quoted(person['school'])}")
    lines.append(f"* headline : {quoted(person['headline'])}")
    lines.append("* languages:")
    for language, level in person["languages"].items():
        lines.append(f"*   {language} : {level}")
    lines.append(f"* germanOnly : {'true' if person.get('germanOnly') else 'false'}")
    lines.append("* personality:")
    for name, value in zip(school_texts.PERSONALITY_NAMES, person["personality"]):
        lines.append(f"*   {name} : {value:.1f}")
    lines.append(f"* homeAreaId : {quoted(home_area_id)}")
    scenes = school_texts.RIVAL_SCENES.get(person["id"], [])
    if scenes:
        lines.append("* scenes:")
        for scene_id, area_id, after_badges, scene_lines in scenes:
            lines.append("*   -")
            lines.append(f"*     id : {quoted(scene_id)}")
            lines.append(f"*     areaId : {quoted(area_id)}")
            lines.append(f"*     afterBadges : {after_badges}")
            lines.append("*     lines:")
            lines += text_list(scene_lines, "*       ")
    return lines


def render_dialog(speaker, spoken, talk_with="", reply=None):
    lines = ["@version 1", "@type Dialog", ""]
    lines.append(f"* speaker : {quoted(speaker)}")
    if talk_with:
        lines.append(f"* talkWith : {quoted(talk_with)}")
    lines.append("* lines:")
    lines += text_list(spoken)
    if reply:
        prompt, choices, answer = reply
        lines.append("* reply:")
        lines.append(f"*   prompt : {quoted(prompt)}")
        lines.append("*   choices : [" + ", ".join(quoted(choice) for choice in choices) + "]")
        lines.append(f"*   answer : {answer}")
    return lines


def render_character(character):
    lines = ["*   -"]
    for field_name in ("id", "displayName"):
        lines.append(f"*     {field_name} : {quoted(character[field_name])}")
    lines.append(f"*     x : {character['x']}")
    lines.append(f"*     z : {character['z']}")
    for field_name in ("color", "accent", "hair", "facing", "dialogId", "showFlag", "hideFlag"):
        if character.get(field_name):
            lines.append(f"*     {field_name} : {quoted(character[field_name])}")
    return lines


def render_extras(map_path, characters):
    lines = ["@version 1", "@type MapExtras", "", f"* mapPath : {quoted(map_path)}", "* characters:"]
    for character in characters:
        lines += render_character(character)
    return lines


def map_path_of(area_id):
    area_text = (PACK_DIRECTORY / "areas" / f"{area_id}.calamus").read_text(encoding="utf-8")
    return re.search(r'^\* mapPath : "([^"]+)"', area_text, re.MULTILINE).group(1)


def taken_tiles(map_path, own_extras_name):
    map_text = (PACK_DIRECTORY / "maps" / f"{map_path.split('/')[-1]}.calamus").read_text(encoding="utf-8")
    texts = [map_text]
    for extras_file in sorted((PACK_DIRECTORY / "extras").glob("*.calamus")):
        if extras_file.name == own_extras_name:
            continue
        extras_text = extras_file.read_text(encoding="utf-8")
        if f'mapPath : "{map_path}"' in extras_text:
            texts.append(extras_text)
    taken = set()
    for text in texts:
        for x_text, z_text in re.findall(r"^\*     x : (\d+)\n\*     z : (\d+)", text, re.MULTILINE):
            taken.add((int(x_text), int(z_text)))
    spawn = re.search(r"^\* spawn:\n\*   x : (\d+)\n\*   z : (\d+)", map_text, re.MULTILINE)
    taken.add((int(spawn.group(1)), int(spawn.group(2))))
    rows = re.findall(r'^\*   - "([^"]*)"', map_text.split("* legend:")[0], re.MULTILINE)
    return rows, taken


def free_tiles(map_path, own_extras_name, count):
    rows, taken = taken_tiles(map_path, own_extras_name)
    exits = {(x, z) for z, row in enumerate(rows) for x, symbol in enumerate(row) if symbol.isdigit()}
    chosen = []
    for z in range(2, len(rows) - 1):
        for x in range(2, len(rows[z]) - 2, 2):
            if rows[z][x] != "." or (x, z) in taken:
                continue
            if any(abs(x - exit_x) + abs(z - exit_z) <= 2 for exit_x, exit_z in exits):
                continue
            if any(abs(x - other_x) + abs(z - other_z) <= 1 for other_x, other_z in taken | set(chosen)):
                continue
            chosen.append((x, z))
            if len(chosen) == count:
                return chosen
    raise SystemExit(f"{map_path} has room for only {len(chosen)} of {count} people")


def look_of(person, index):
    if person["id"] in school_texts.RIVAL_LOOKS:
        return school_texts.RIVAL_LOOKS[person["id"]]
    return (PERSON_COLOURS[index % len(PERSON_COLOURS)], "3C3C46", HAIR_COLOURS[index % len(HAIR_COLOURS)])


def main():
    people_by_school = {}
    for person in school_texts.PEOPLE:
        people_by_school.setdefault(person["school"], []).append(person)
    for school in school_texts.SCHOOLS:
        write(PACK_DIRECTORY / "schools" / f"{school['id']}.calamus", render_school(school))
        cast = people_by_school[school["id"]]
        extras_name = f"school-{school['id']}.calamus"
        map_path = map_path_of(school["areaId"])
        characters = []
        for index, (person, (x, z)) in enumerate(zip(cast, free_tiles(map_path, extras_name, len(cast)))):
            write(PACK_DIRECTORY / "people" / f"{person['id']}.calamus", render_person(person, school["areaId"]) + render_attraction(person["id"]) + render_schedule(person, school))
            write(PACK_DIRECTORY / "dialogs" / f"school-{person['id']}.calamus", render_dialog(person["name"], person["lines"], person["id"], person.get("reply")))
            colour, accent, hair = look_of(person, index)
            characters.append({"id": f"school-{person['id']}", "displayName": person["name"], "x": x, "z": z,
                               "color": colour, "accent": accent, "hair": hair, "facing": "south",
                               "dialogId": f"school-{person['id']}"})
        write(PACK_DIRECTORY / "extras" / extras_name, render_extras(map_path, characters))
    road = []
    for school in school_texts.SCHOOLS:
        rival = school_rival(school["id"])
        write(PACK_DIRECTORY / "dialogs" / f"rival-{rival['id']}-road.calamus",
              render_dialog(rival["name"], school_texts.RIVAL_ON_THE_ROAD[rival["id"]]))
        colour, accent, hair = school_texts.RIVAL_LOOKS[rival["id"]]
        road.append({"id": f"rival-{rival['id']}", "displayName": rival["name"], "x": ROAD_SPOT[0], "z": ROAD_SPOT[1],
                     "color": colour, "accent": accent, "hair": hair, "facing": "west",
                     "dialogId": f"rival-{rival['id']}-road", "showFlag": f"school:{school['id']}",
                     "hideFlag": FIRST_BADGE_FLAG})
    write(PACK_DIRECTORY / "extras" / "rival-on-the-road.calamus", render_extras(map_path_of(ROAD_AREA), road))
    for rival_id, (area_id, (x, z), _, _, _, _, _, _, facing) in school_texts.RIVAL_OUTINGS.items():
        rival = next(person for person in school_texts.PEOPLE if person["id"] == rival_id)
        colour, accent, hair = school_texts.RIVAL_LOOKS[rival_id]
        outing = {"id": f"rival-{rival_id}-outing", "displayName": rival["name"], "x": x, "z": z, "color": colour,
                  "accent": accent, "hair": hair, "facing": facing, "dialogId": f"school-{rival_id}"}
        write(PACK_DIRECTORY / "extras" / f"rival-{rival_id}-outing.calamus", render_extras(map_path_of(area_id), [outing]))


if __name__ == "__main__":
    main()
