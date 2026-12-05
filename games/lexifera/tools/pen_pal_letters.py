#!/usr/bin/env python3
"""Writes the letters of the pen pals other than Paulina (content/packs/german/jobs/brief-<id>-<n>.calamus).

Letter N of every pen pal is posted on the same board after the same badge, teaches the same words and pays the same
as Paulina's letter N (brief-paulina-<n>.calamus, read for those fields), so choosing a pen pal at the agency changes
the story, not the German. Only the reading, its questions and the lines around it differ. Run it from anywhere:

    python3 games/lexifera/tools/pen_pal_letters.py
"""
import json
import pathlib
import re

PACK_DIRECTORY = pathlib.Path(__file__).resolve().parent.parent / "content" / "packs" / "german"
JOBS_DIRECTORY = PACK_DIRECTORY / "jobs"
SHARED_FIELDS = ("board", "region", "maximumBand", "words", "payShare", "practiceRuleSetId", "practiceQuestions",
                 "practiceLandings", "order")


def quoted(text):
    return json.dumps(text, ensure_ascii=False)


def read_shared_fields(letter_number):
    source_text = (JOBS_DIRECTORY / f"brief-paulina-{letter_number}.calamus").read_text(encoding="utf-8")
    fields = {}
    for field_name in SHARED_FIELDS:
        found = re.search(rf"^\* {field_name} : (.+)$", source_text, re.MULTILINE)
        fields[field_name] = found.group(1)
    rewards = re.findall(r"^\*   coins : (\d+)\n\*   itemId : \"([^\"]+)\"\n\*   count : (\d+)", source_text, re.MULTILINE)
    fields["reward"], fields["masteredReward"] = rewards
    fields["badgeFlag"] = re.search(r"^\*   flag : \"([^\"]+)\"", source_text, re.MULTILINE).group(1)
    return fields


def render_letter(pen_pal, letter_number, letter):
    shared = read_shared_fields(letter_number)
    name = pen_pal["name"]
    lines = ["@version 1", "@type Job", ""]
    lines.append(f"* title : {quoted(f'Ein Brief von {name} ({letter_number})')}")
    lines.append(f"* board : {shared['board']}")
    lines.append(f"* region : {shared['region']}")
    lines.append(f"* maximumBand : {shared['maximumBand']}")
    lines.append(f"* giver : {quoted(name)}")
    lines.append(f"* penPal : {quoted(pen_pal['id'])}")
    lines.append("* pages:")
    lines.append(f"*   - {quoted(letter['page'])}")
    lines.append("* takenLines:")
    lines.append(f"*   - {quoted(pen_pal['taken'])}")
    lines.append("* paidLines:")
    lines.append(f"*   - {quoted(pen_pal['paid'])}")
    lines.append("* masteredLines:")
    lines.append(f"*   - {quoted(pen_pal['mastered'])}")
    lines.append(f"* words : {shared['words']}")
    lines.append(f"* payShare : {shared['payShare']}")
    mastered_item = shared["masteredReward"][1]
    if letter_number == 12:
        mastered_item = f"briefbuendel-{pen_pal['id']}"
    for reward_name, (coins, item_id, count) in (("reward", shared["reward"]),
                                                 ("masteredReward", (shared["masteredReward"][0], mastered_item, shared["masteredReward"][2]))):
        lines.append(f"* {reward_name}:")
        lines.append(f"*   coins : {coins}")
        lines.append(f"*   itemId : {quoted(item_id)}")
        lines.append(f"*   count : {count}")
    lines.append(f"* practiceRuleSetId : {shared['practiceRuleSetId']}")
    lines.append(f"* practiceQuestions : {shared['practiceQuestions']}")
    lines.append(f"* practiceLandings : {shared['practiceLandings']}")
    lines.append('* kind : "Brief"')
    lines.append("* reading:")
    for page in letter["reading"]:
        lines.append(f"*   - {quoted(page)}")
    lines.append("* tasks:")
    for prompt, choices, why in letter["tasks"]:
        lines.append("*   -")
        lines.append(f"*     prompt : {quoted(prompt)}")
        lines.append('*     detail : ""')
        lines.append(f"*     choices : [{', '.join(quoted(choice) for choice in choices)}]")
        lines.append("*     answerIndex : 0")
        lines.append(f"*     why : {quoted(why)}")
        lines.append("*     words : []")
    lines.append(f"* order : {shared['order']}")
    lines.append("* opensWhen:")
    lines.append('*   kind : "flag"')
    lines.append(f"*   flag : {quoted(shared['badgeFlag'])}")
    lines.append(f"*   description : {quoted(name + ' schreibt nach jedem Abzeichen.')}")
    return "\n".join(lines) + "\n"


def render_keepsake(pen_pal):
    return "\n".join([
        "@version 1",
        "@type Item",
        "",
        '* displayName : "Briefbündel"',
        f"* description : {quoted(pen_pal['keepsake'])}",
        '* kind : "keepsake"',
        "* price : 0",
        '* icon : "keepsake"',
    ]) + "\n"


def main():
    from pen_pal_letter_texts import PEN_PALS
    for pen_pal in PEN_PALS:
        assert len(pen_pal["letters"]) == 12, pen_pal["id"]
        for letter_number, letter in enumerate(pen_pal["letters"], start=1):
            path = JOBS_DIRECTORY / f"brief-{pen_pal['id']}-{letter_number}.calamus"
            path.write_text(render_letter(pen_pal, letter_number, letter), encoding="utf-8")
        (PACK_DIRECTORY / "items" / f"briefbuendel-{pen_pal['id']}.calamus").write_text(render_keepsake(pen_pal), encoding="utf-8")
    print(f"wrote {sum(len(pen_pal['letters']) for pen_pal in PEN_PALS)} letters")


if __name__ == "__main__":
    main()
