import glob
import json
import math
import os
import random
import re
import sys

MAP_WIDTH = 2048
MAP_HEIGHT = 1152
MAP_MARGIN = 90
EVEN_SPREAD = 0.4
FEWEST_PIXELS_APART = 110
SEPARATION_STEPS = 400
NEIGHBOUR_DISTANCE = 1.0
CROWDED_DISTANCE = 1.6
RELAXATION_STEPS = 3000
SPRING_STRENGTH = 0.1
CROWD_STRENGTH = 0.12
CAVE_WORDS = ("hoehle", "grotte", "gewoelbe", "stollen", "tunnel", "katakomben")
EDGE_DIRECTIONS = {"north": (0, -1), "south": (0, 1), "west": (-1, 0), "east": (1, 0)}
INNER_EXIT_DIRECTION = (0.7, 0.7)
TOWN_ICON = "german/stadt"
ROUTE_ICON = "map-route"
CAVE_ICON = "map-cave"
PIN_ICON = "map-you"

script_folder = os.path.dirname(os.path.abspath(__file__))
pack_id = sys.argv[1] if len(sys.argv) > 1 else "german"
pack_folder = os.path.join(script_folder, "..", "content", "packs", pack_id)


def read_areas():
    areas = {}
    for area_path in glob.glob(os.path.join(pack_folder, "areas", "*.calamus")):
        area_id = os.path.basename(area_path)[: -len(".calamus")]
        area_text = open(area_path).read()
        map_name = re.search(r'mapPath : "([^"]+)"', area_text).group(1).split("/")[-1]
        map_text = open(os.path.join(pack_folder, "maps", map_name + ".calamus")).read()
        tile_rows = re.findall(r'^\*   - "([^"]*)"', map_text.split("* legend:")[0], re.M)
        exits = []
        for exit_match in re.finditer(r'symbol : "(.)"\n\*     kind : "exit"\n\*     toAreaId : "([^"]+)"', map_text):
            symbol, to_area_id = exit_match.groups()
            for row_index, row in enumerate(tile_rows):
                column_index = row.find(symbol)
                if column_index >= 0:
                    exits.append((to_area_id, column_index, row_index))
                    break
        areas[area_id] = {
            "haven": "haven : true" in area_text,
            "indoors": "indoors : true" in map_text,
            "width": len(tile_rows[0]) if tile_rows else 0,
            "height": len(tile_rows),
            "exits": exits,
        }
    return areas


def exit_direction(area, column_index, row_index):
    if row_index == 0:
        return EDGE_DIRECTIONS["north"]
    if row_index == area["height"] - 1:
        return EDGE_DIRECTIONS["south"]
    if column_index == 0:
        return EDGE_DIRECTIONS["west"]
    if column_index == area["width"] - 1:
        return EDGE_DIRECTIONS["east"]
    return INNER_EXIT_DIRECTION


def outdoor_links(areas):
    links = []
    for area_id, area in sorted(areas.items()):
        if area["indoors"]:
            continue
        for to_area_id, column_index, row_index in area["exits"]:
            if to_area_id in areas and not areas[to_area_id]["indoors"]:
                links.append((area_id, to_area_id, exit_direction(area, column_index, row_index)))
    return links


def first_positions(start_area_id, links):
    positions = {start_area_id: (0.0, 0.0)}
    waiting = [start_area_id]
    while waiting:
        area_id = waiting.pop(0)
        for from_area_id, to_area_id, direction in links:
            if from_area_id == area_id and to_area_id not in positions:
                positions[to_area_id] = (positions[area_id][0] + direction[0], positions[area_id][1] + direction[1])
                waiting.append(to_area_id)
    return positions


def relaxed_positions(positions, links):
    random.seed(4)
    moving = {area_id: [x + random.uniform(-0.05, 0.05), y + random.uniform(-0.05, 0.05)] for area_id, (x, y) in positions.items()}
    area_ids = sorted(moving)
    for _ in range(RELAXATION_STEPS):
        pushes = {area_id: [0.0, 0.0] for area_id in area_ids}
        for from_area_id, to_area_id, direction in links:
            if from_area_id not in moving or to_area_id not in moving:
                continue
            gap_x = moving[from_area_id][0] + direction[0] * NEIGHBOUR_DISTANCE - moving[to_area_id][0]
            gap_y = moving[from_area_id][1] + direction[1] * NEIGHBOUR_DISTANCE - moving[to_area_id][1]
            pushes[to_area_id][0] += SPRING_STRENGTH * gap_x
            pushes[to_area_id][1] += SPRING_STRENGTH * gap_y
            pushes[from_area_id][0] -= SPRING_STRENGTH * gap_x
            pushes[from_area_id][1] -= SPRING_STRENGTH * gap_y
        for first_index, first_area_id in enumerate(area_ids):
            for second_area_id in area_ids[first_index + 1 :]:
                apart_x = moving[second_area_id][0] - moving[first_area_id][0]
                apart_y = moving[second_area_id][1] - moving[first_area_id][1]
                distance = math.hypot(apart_x, apart_y) + 1e-6
                if distance < CROWDED_DISTANCE:
                    push = CROWD_STRENGTH * (CROWDED_DISTANCE - distance) / distance
                    pushes[second_area_id][0] += apart_x * push
                    pushes[second_area_id][1] += apart_y * push
                    pushes[first_area_id][0] -= apart_x * push
                    pushes[first_area_id][1] -= apart_y * push
        for area_id in area_ids:
            moving[area_id][0] += pushes[area_id][0]
            moving[area_id][1] += pushes[area_id][1]
    return moving


def spread_evenly(values_by_area_id):
    ordered = sorted(values_by_area_id, key=lambda area_id: values_by_area_id[area_id])
    lowest = values_by_area_id[ordered[0]]
    highest = values_by_area_id[ordered[-1]]
    span = max(highest - lowest, 1e-6)
    spread = {}
    for rank, area_id in enumerate(ordered):
        linear = (values_by_area_id[area_id] - lowest) / span
        ranked = rank / max(len(ordered) - 1, 1)
        spread[area_id] = (1.0 - EVEN_SPREAD) * linear + EVEN_SPREAD * ranked
    return spread


def fitted_to_map(positions):
    across = spread_evenly({area_id: x for area_id, (x, _) in positions.items()})
    down = spread_evenly({area_id: y for area_id, (_, y) in positions.items()})
    return {
        area_id: (round(MAP_MARGIN + across[area_id] * (MAP_WIDTH - 2 * MAP_MARGIN)), round(MAP_MARGIN + down[area_id] * (MAP_HEIGHT - 2 * MAP_MARGIN)))
        for area_id in positions
    }


def separated(placements):
    moving = {area_id: [float(x), float(y)] for area_id, (x, y) in placements.items()}
    area_ids = sorted(moving)
    for _ in range(SEPARATION_STEPS):
        moved = False
        for first_index, first_area_id in enumerate(area_ids):
            for second_area_id in area_ids[first_index + 1 :]:
                apart_x = moving[second_area_id][0] - moving[first_area_id][0]
                apart_y = moving[second_area_id][1] - moving[first_area_id][1]
                distance = math.hypot(apart_x, apart_y)
                if distance >= FEWEST_PIXELS_APART:
                    continue
                if distance < 1e-6:
                    apart_x, apart_y, distance = 1.0, 0.0, 1.0
                push = (FEWEST_PIXELS_APART - distance) / 2.0 / distance
                moving[first_area_id][0] -= apart_x * push
                moving[first_area_id][1] -= apart_y * push
                moving[second_area_id][0] += apart_x * push
                moving[second_area_id][1] += apart_y * push
                moved = True
        for area_id in area_ids:
            moving[area_id][0] = min(max(moving[area_id][0], MAP_MARGIN), MAP_WIDTH - MAP_MARGIN)
            moving[area_id][1] = min(max(moving[area_id][1], MAP_MARGIN), MAP_HEIGHT - MAP_MARGIN)
        if not moved:
            break
    return {area_id: (round(x), round(y)) for area_id, (x, y) in moving.items()}


def place_kind(area_id, areas):
    if areas[area_id]["haven"]:
        return "town"
    if any(word in area_id for word in CAVE_WORDS):
        return "cave"
    return "route"


def world_map_text(placements, areas):
    lines = ["@version 1", "@type WorldMap", "", f"* width : {MAP_WIDTH}", f"* height : {MAP_HEIGHT}", f'* townIcon : "{TOWN_ICON}"', f'* routeIcon : "{ROUTE_ICON}"', f'* caveIcon : "{CAVE_ICON}"', f'* pinIcon : "{PIN_ICON}"', "* places:"]
    for area_id in sorted(placements):
        x, y = placements[area_id]
        lines += ["*   -", f'*     areaId : "{area_id}"', f'*     kind : "{place_kind(area_id, areas)}"', f"*     x : {x}", f"*     y : {y}"]
    return "\n".join(lines) + "\n"


def start_area_id():
    pack_text = open(os.path.join(pack_folder, "pack.calamus")).read()
    return re.search(r'startAreaId : "([^"]+)"', pack_text).group(1)


areas = read_areas()
links = outdoor_links(areas)
placements = separated(fitted_to_map(relaxed_positions(first_positions(start_area_id(), links), links)))
world_map_path = os.path.join(pack_folder, "world-map.calamus")
open(world_map_path, "w").write(world_map_text(placements, areas))
print(f"{world_map_path}: {len(placements)} places")
