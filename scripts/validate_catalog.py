#!/usr/bin/env python3
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "catalog"
TYPES = {"object": dict, "array": list, "string": str, "boolean": bool}


def resolve(schema, root):
    while "$ref" in schema:
        node = root
        for part in schema["$ref"].lstrip("#/").split("/"):
            node = node[part]
        schema = node
    return schema


def is_type(value, kind):
    if isinstance(kind, list):
        return any(is_type(value, option) for option in kind)
    if kind == "null":
        return value is None
    if kind == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if kind == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    return isinstance(value, TYPES[kind])


def validate(value, schema, root, path, errors):
    schema = resolve(schema, root)
    if "const" in schema and value != schema["const"]:
        errors.append(f"{path}: expected {schema['const']!r}")
        return
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: {value!r} not in {schema['enum']}")
        return
    kind = schema.get("type")
    if kind and not is_type(value, kind):
        errors.append(f"{path}: expected {kind}, got {type(value).__name__}")
        return
    if isinstance(value, str) and "pattern" in schema and not re.search(schema["pattern"], value):
        errors.append(f"{path}: {value!r} does not match {schema['pattern']}")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{path}: {value} < {schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(f"{path}: {value} > {schema['maximum']}")
        if "exclusiveMinimum" in schema and value <= schema["exclusiveMinimum"]:
            errors.append(f"{path}: {value} <= {schema['exclusiveMinimum']}")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errors.append(f"{path}: fewer than {schema['minItems']} items")
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            errors.append(f"{path}: more than {schema['maxItems']} items")
        if "items" in schema:
            for index, item in enumerate(value):
                validate(item, schema["items"], root, f"{path}[{index}]", errors)
    if isinstance(value, dict):
        if len(value) < schema.get("minProperties", 0):
            errors.append(f"{path}: needs at least {schema['minProperties']} properties")
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing {key}")
        properties = schema.get("properties", {})
        extra = schema.get("additionalProperties", True)
        for key, item in value.items():
            if key in properties:
                validate(item, properties[key], root, f"{path}.{key}", errors)
            elif extra is False:
                errors.append(f"{path}: unexpected {key}")
            elif isinstance(extra, dict):
                validate(item, extra, root, f"{path}.{key}", errors)
    for branch in schema.get("allOf", []):
        condition = branch.get("if")
        if condition is not None:
            probe = []
            validate(value, condition, root, path, probe)
            if not probe and "then" in branch:
                validate(value, branch["then"], root, path, errors)
        else:
            validate(value, branch, root, path, errors)


def lookup(data, dotted):
    node = data
    for part in dotted.split("."):
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


def matches(data, predicate):
    for key, test in predicate.items():
        value = lookup(data, key)
        if "eq" in test and value != test["eq"]:
            return False
        if "neq" in test and value == test["neq"]:
            return False
        if "in" in test and value not in test["in"]:
            return False
        if "notIn" in test and value in test["notIn"]:
            return False
        if "gte" in test and (value is None or value < test["gte"]):
            return False
        if "lte" in test and (value is None or value > test["lte"]):
            return False
    return True


def check_semantics(catalog, errors, notes):
    def ids(collection):
        seen = set()
        for item in catalog[collection]:
            if item["id"] in seen:
                errors.append(f"{collection}: duplicate id {item['id']}")
            seen.add(item["id"])
        return seen

    films = ids("filmSimulations")
    cameras = {camera["id"]: camera for camera in catalog["cameras"]}
    ids("cameras")
    ids("lenses")
    recipes = ids("recipes")
    situations = ids("situations")
    ids("kits")
    ids("macros")
    ids("videoSituations")
    video_recipes = {recipe["id"]: recipe for recipe in catalog["videoRecipes"]}
    if len(video_recipes) != len(catalog["videoRecipes"]):
        errors.append("videoRecipes: duplicate id")
    parameters = {parameter["id"]: parameter for parameter in catalog["parameters"]}

    for camera in cameras.values():
        for film in camera["filmSimulations"] + camera["filmSimulationDial"]["fixed"]:
            if film not in films:
                errors.append(f"camera {camera['id']}: unknown film simulation {film}")

    for parameter in parameters.values():
        if parameter["type"] == "enum" and "default" in parameter and parameter["default"] not in parameter["values"]:
            errors.append(f"parameter {parameter['id']}: default not in values")

    for macro in catalog["macros"]:
        for effect in macro["effects"]:
            if effect["parameter"] not in parameters:
                errors.append(f"macro {macro['id']}: unknown parameter {effect['parameter']}")

    for recipe in catalog["recipes"]:
        name = f"recipe {recipe['id']}"
        settings = recipe["settings"]
        for camera_id in recipe["cameras"]:
            camera = cameras.get(camera_id)
            if camera is None:
                errors.append(f"{name}: unknown camera {camera_id}")
            elif settings["filmSimulation"] not in camera["filmSimulations"]:
                errors.append(f"{name}: {settings['filmSimulation']} not available on {camera_id}")
            elif settings.get("iso"):
                low, high = camera["iso"]["extended"]
                for bound in ("min", "max", "value"):
                    value = settings["iso"].get(bound)
                    if value is not None and not low <= value <= high:
                        errors.append(f"{name}: iso.{bound} {value} outside {low}–{high}")
        for key, value in settings.items():
            parameter = parameters.get(key)
            if parameter is None or parameter["type"] == "stops":
                continue
            if parameter["type"] == "enum" and value not in parameter["values"]:
                errors.append(f"{name}: {key}={value!r} not allowed")
            if parameter["type"] == "number":
                for number in value if isinstance(value, list) else [value]:
                    if not parameter["min"] <= number <= parameter["max"]:
                        errors.append(f"{name}: {key}={number} outside {parameter['min']}–{parameter['max']}")
                    steps = number / parameter["step"]
                    if abs(steps - round(steps)) > 1e-2:
                        errors.append(f"{name}: {key}={number} is not a multiple of {parameter['step']}")
                if isinstance(value, list) and value[0] > value[1]:
                    errors.append(f"{name}: {key} range {value} is reversed")
        for constraint in catalog["constraints"]:
            if matches(settings, constraint["if"]) and not matches(settings, constraint["then"]):
                line = f"{name}: [{constraint['id']}] {constraint['message']}"
                if constraint["severity"] == "error":
                    errors.append(line)
                else:
                    notes.append(f"{constraint['severity']}: {line}")
        for situation in recipe.get("situations", []):
            if situation not in situations:
                errors.append(f"{name}: unknown situation {situation}")

    for situation in catalog["situations"]:
        for recipe in situation["recipes"]:
            if recipe not in recipes:
                errors.append(f"situation {situation['id']}: unknown recipe {recipe}")

    for kit in catalog["kits"]:
        camera = cameras.get(kit["camera"])
        if camera is None:
            errors.append(f"kit {kit['id']}: unknown camera {kit['camera']}")
            continue
        slots = camera["customSlots"]
        for slot in kit["slots"]:
            if slot["slot"] not in slots["slots"]:
                errors.append(f"kit {kit['id']}: {slot['slot']} is not a custom slot on {camera['id']}")
            if slot["target"] not in slots["modes"]:
                errors.append(f"kit {kit['id']}: {slot['slot']} target {slot['target']} not supported on {camera['id']}")
            pool = video_recipes if slot["target"] == "video" else recipes
            if slot["recipe"] not in pool:
                errors.append(f"kit {kit['id']}: unknown {slot['target']} recipe {slot['recipe']}")
            if slot["target"] == "video" and not slots.get("modeTransferVerified"):
                notes.append(f"info: kit {kit['id']}: {slot['slot']} must be set to Movie in {slots['modeSetting']} by hand until transfer is verified")

    tag_values = set()
    recipe_schema = catalog_schema["$defs"]["recipe"]["properties"]["tags"]["properties"]
    for group in recipe_schema.values():
        tag_values.update(group["items"]["enum"])
    attributes = set(catalog_schema["$defs"]["attributes"]["properties"])
    for rule in catalog["scoring"]["rules"]:
        for tag in rule.get("tags", {}):
            if tag not in tag_values:
                errors.append(f"scoring rule {rule['id']}: unknown tag {tag}")
        for attribute in rule.get("attributes", {}):
            if attribute not in attributes:
                errors.append(f"scoring rule {rule['id']}: unknown attribute {attribute}")


def seconds(text):
    match = re.fullmatch(r"1/(\d+)", text)
    if match:
        return 1 / int(match.group(1))
    match = re.fullmatch(r"(\d+(?:\.\d+)?)s", text)
    return float(match.group(1)) if match else None


def longest_focal(text):
    numbers = [int(number) for number in re.findall(r"\d+", text)]
    return max(numbers) if numbers else None


def check_hardware(catalog, errors, notes):
    camera = catalog["cameras"][0]
    films = {film["id"] for film in catalog["filmSimulations"]}
    parameters = {parameter["id"]: parameter for parameter in catalog["parameters"]}
    light_values = next(set(facet["values"]) for facet in json.loads((ROOT / "source" / "taxonomy.json").read_text())["facets"] if facet["id"] == "light")
    photo_recipes = {recipe["id"] for recipe in catalog["recipes"]}
    video_recipes = {recipe["id"]: recipe for recipe in catalog["videoRecipes"]}
    rules = catalog["exposureRules"]
    kit_lens = next(lens for lens in catalog["lenses"] if lens["id"] == "xc-15-45")
    focus = camera["autofocus"]
    tolerance = 2 ** (1 / 3)

    for lens in catalog["lenses"]:
        name = f"lens {lens['id']}"
        low, high = lens["focalRange"]
        if low > high:
            errors.append(f"{name}: focal range reversed")
        if lens["stabilized"] != bool(lens.get("oisStops")):
            errors.append(f"{name}: stabilized and oisStops disagree")
        if lens["kind"] == "prime" and low != high:
            errors.append(f"{name}: a prime has one focal length")
        for point in lens["maxAperture"]:
            if not low <= point["focal"] <= high:
                errors.append(f"{name}: aperture point at {point['focal']} mm outside the focal range")

    def check_focus(name, choice):
        if choice["mode"] not in focus["modes"]:
            errors.append(f"{name}: AF mode {choice['mode']} not on camera")
        if choice.get("area") and choice["area"] not in focus["areas"]:
            errors.append(f"{name}: AF area {choice['area']} not on camera")
        if choice.get("detection", "off") not in focus["detection"] + ["off"]:
            errors.append(f"{name}: detection {choice['detection']} not on camera")

    for situation in catalog["situations"]:
        name = f"situation {situation['id']}"
        check_focus(name, situation["autofocus"])
        if situation["drive"] not in camera["drive"]["modes"]:
            errors.append(f"{name}: drive {situation['drive']} not on camera")
        if situation.get("aspectRatio") and situation["aspectRatio"] not in camera["aspectRatios"]["photo"]:
            errors.append(f"{name}: aspect ratio {situation['aspectRatio']} not available for photos")
        for light in situation.get("light", []):
            if light not in light_values:
                errors.append(f"{name}: light {light} not in taxonomy")
        for recipe in situation["recipes"]:
            if recipe not in photo_recipes:
                errors.append(f"{name}: unknown recipe {recipe}")
        time = seconds(situation["shutter"]) if situation["shutter"] != "auto" else seconds(situation["iso"].get("minShutter") or "")
        motion = rules["motion"][situation["motion"]]
        if time is None:
            if situation["handheld"] and situation["shutter"] == "auto":
                notes.append(f"info: {name}: no minimum shutter; the camera picks it")
            continue
        if motion != "none" and time > seconds(motion) * tolerance:
            errors.append(f"{name}: {situation['motion']} subject needs {motion} or faster")
        focal = longest_focal(situation.get("focal", ""))
        if situation["handheld"] and focal:
            floor = 2 ** (kit_lens["oisStops"] * rules["handheld"]["oisCredit"]) / (focal * rules["handheld"]["factor"])
            if time > floor * tolerance:
                errors.append(f"{name}: handheld at {focal} mm needs 1/{round(1 / floor)} or faster with the kit lens")

    video_modes = {mode["resolution"]: mode for mode in camera["video"]["modes"]}
    profiles = {profile["id"]: profile for profile in camera["video"]["profiles"]}
    for situation in catalog["videoSituations"]:
        name = f"video situation {situation['id']}"
        mode = video_modes.get(situation["resolution"])
        if mode is None:
            errors.append(f"{name}: resolution {situation['resolution']} not on camera")
        else:
            for region, fps in situation["frameRate"].items():
                if fps not in mode["fps"]:
                    errors.append(f"{name}: {fps} fps ({region}) not available in {situation['resolution']}")
        if situation["bitrateMbps"] not in camera["video"]["bitratesMbps"]:
            errors.append(f"{name}: bitrate {situation['bitrateMbps']} not on camera")
        ratio = situation.get("aspectRatio", "16:9")
        if ratio not in camera["aspectRatios"]["video"]:
            errors.append(f"{name}: aspect ratio {ratio} not available for video")
        if (situation["resolution"] == "FHD-vertical") != (ratio == "9:16"):
            errors.append(f"{name}: 9:16 and FHD-vertical go together")
        if ratio == "17:9" and situation["resolution"] != "DCI-4K":
            errors.append(f"{name}: 17:9 needs DCI-4K")
        if situation["resolution"] == "FHD-high-speed":
            if "playbackRate" not in situation or situation["audio"]["source"] != "none":
                errors.append(f"{name}: high speed needs a playback rate and records no sound")
        elif "playbackRate" in situation:
            errors.append(f"{name}: playback rate only applies to high speed")
        profile = profiles[situation["profile"]]
        if situation["iso"]["min"] < profile["isoMin"]:
            errors.append(f"{name}: {situation['profile']} starts at ISO {profile['isoMin']}")
        check_focus(name, situation["autofocus"])
        for recipe_id in situation["recipes"]:
            recipe = video_recipes.get(recipe_id)
            if recipe is None:
                errors.append(f"{name}: unknown video recipe {recipe_id}")
            elif recipe["settings"]["profile"] != situation["profile"]:
                errors.append(f"{name}: {recipe_id} uses {recipe['settings']['profile']}, not {situation['profile']}")

    for recipe in catalog["videoRecipes"]:
        name = f"video recipe {recipe['id']}"
        settings = recipe["settings"]
        profile = profiles[settings["profile"]]
        if settings["profile"] == "film-simulation":
            if settings.get("filmSimulation") not in camera["filmSimulations"]:
                errors.append(f"{name}: film simulation {settings.get('filmSimulation')} not on camera")
            if "lut" in settings:
                errors.append(f"{name}: a film simulation recipe takes no LUT")
        else:
            if "filmSimulation" in settings:
                errors.append(f"{name}: log recipes take no film simulation")
            if settings.get("lut") not in films:
                errors.append(f"{name}: unknown LUT {settings.get('lut')}")
        iso = settings["iso"]
        if iso["min"] < profile["isoMin"] or iso["max"] > profile["isoMax"] or iso["min"] > iso["max"]:
            errors.append(f"{name}: ISO {iso['min']}–{iso['max']} outside {profile['isoMin']}–{profile['isoMax']}")
        for key in ("whiteBalance", "whiteBalanceShiftRed", "whiteBalanceShiftBlue", "color", "sharpness", "highIsoNoiseReduction", "dynamicRange", "whiteBalanceKelvin"):
            if key not in settings:
                continue
            parameter, value = parameters[key], settings[key]
            if parameter["type"] == "enum" and value not in parameter["values"]:
                errors.append(f"{name}: {key}={value!r} not allowed")
            if parameter["type"] == "number" and not parameter["min"] <= value <= parameter["max"]:
                errors.append(f"{name}: {key}={value} outside {parameter['min']}–{parameter['max']}")
        for constraint in catalog["constraints"]:
            keys = {key.split(".")[0] for key in constraint["if"]}
            if keys <= set(settings) and matches(settings, constraint["if"]) and not matches(settings, constraint["then"]):
                line = f"{name}: [{constraint['id']}] {constraint['message']}"
                (errors if constraint["severity"] == "error" else notes).append(line if constraint["severity"] == "error" else f"{constraint['severity']}: {line}")

def nd_stops(ev100, aperture, iso, target):
    measured = aperture ** 2 / 2 ** (ev100 + math.log2(iso / 100))
    return math.log2(target / measured)


def check_gear(catalog, errors, notes):
    camera = catalog["cameras"][0]
    lenses = {lens["id"]: lens for lens in catalog["lenses"]}
    filters = {item["id"]: item for item in catalog["filters"]}
    flashes = {item["id"]: item for item in catalog["flashes"]}
    rules = catalog["gearRules"]
    light_values = next(facet["values"] for facet in json.loads((ROOT / "source" / "taxonomy.json").read_text())["facets"] if facet["id"] == "light")

    for item in catalog["filters"]:
        name = f"filter {item['id']}"
        if item["type"] == "nd-fixed":
            if "stops" not in item or "stopsRange" in item:
                errors.append(f"{name}: a fixed ND has stops, not a range")
            else:
                if "density" in item and abs(item["density"] / 0.3 - item["stops"]) > 0.05:
                    errors.append(f"{name}: density {item['density']} is not {item['stops']} stops")
                if "factor" in item and abs(math.log2(item["factor"]) - item["stops"]) > 0.05:
                    errors.append(f"{name}: factor {item['factor']} is not {item['stops']} stops")
        if item["type"].startswith("nd-variable"):
            low, high = item.get("stopsRange", [0, 0])
            if "stopsRange" not in item or low >= high:
                errors.append(f"{name}: a variable ND needs a rising stops range")
            if not item["needsFieldTest"]:
                errors.append(f"{name}: a variable ND needs a field test for the X pattern and colour")
        if (item["mount"] == "any") == ("threadMm" in item):
            errors.append(f"{name}: a thread size goes with a screw or magnetic mount, never with any")

    def denominator(text):
        return int(text.split("/")[1])

    for item in catalog["flashes"]:
        name = f"flash {item['id']}"
        if "hssMax" in item and item.get("hss") is not True:
            errors.append(f"{name}: hssMax without hss")
        if item["head"] == "fixed" and "zoomMm" in item:
            errors.append(f"{name}: a fixed head has no zoom")
        if "zoomMm" in item and "guideNumberAtMm" in item and not item["zoomMm"][0] <= item["guideNumberAtMm"] <= item["zoomMm"][1]:
            errors.append(f"{name}: guide number measured outside the zoom range")
        if "powerMin" in item and denominator(item["powerMin"]) & (denominator(item["powerMin"]) - 1):
            errors.append(f"{name}: minimum power {item['powerMin']} is not a power of two")
        if item["xm5Compatibility"] == "confirmed" and not any(source.get("verified") for source in item["sources"]):
            errors.append(f"{name}: confirmed compatibility needs a verified source")

    reach = rules["flashReach"]
    if reach["syncSpeed"] != camera["drive"]["flashSync"]:
        errors.append(f"gearRules: sync speed {reach['syncSpeed']} differs from the camera's {camera['drive']['flashSync']}")
    if abs(reach["halfPowerFactor"] - 2 ** -0.5) > 0.001:
        errors.append("gearRules: half power divides the reach by √2")

    scene = {entry["light"]: entry for entry in catalog["exposureRules"].get("sceneEv", [])}
    for light in light_values:
        if light not in scene:
            errors.append(f"exposureRules.sceneEv: no EV for light {light}")
    for light, entry in scene.items():
        if light not in light_values:
            errors.append(f"exposureRules.sceneEv: light {light} not in taxonomy")
        if entry["ev100"][0] > entry["ev100"][1]:
            errors.append(f"exposureRules.sceneEv: {light} range reversed")

    protocols = {item["id"]: item for item in catalog["measurementProtocols"]}
    if len(protocols) != len(catalog["measurementProtocols"]):
        errors.append("measurementProtocols: duplicate id")
    for item in catalog["measurementProtocols"]:
        if item["sourced"] and not item.get("sources"):
            errors.append(f"protocol {item['id']}: sourced without sources")
    collections = {"lens": lenses, "filter": filters, "flash": flashes, "camera": {cam["id"]: cam for cam in catalog["cameras"]}}
    for item in catalog["measurements"]:
        name = f"measurement {item['id']}"
        protocol = protocols.get(item["protocol"])
        if protocol is None:
            errors.append(f"{name}: unknown protocol {item['protocol']}")
        elif protocol["subject"] != item["subject"]["kind"] or protocol["unit"] != item["unit"]:
            errors.append(f"{name}: subject or unit differs from protocol {protocol['id']}")
        if item["subject"]["id"] not in collections[item["subject"]["kind"]]:
            errors.append(f"{name}: unknown {item['subject']['kind']} {item['subject']['id']}")
        for kind in ["camera", "lens", "filter", "flash"]:
            if kind in item and item[kind] not in collections[kind]:
                errors.append(f"{name}: unknown {kind} {item[kind]}")

    def fits(lens, item):
        return item["mount"] == "any" or ("filterThreadMm" in lens and item["threadMm"] >= lens["filterThreadMm"])

    for item in catalog["filters"]:
        if item["mount"] != "any":
            direct = [lens["id"] for lens in catalog["lenses"] if lens.get("filterThreadMm") == item["threadMm"]]
            stepped = [lens["id"] for lens in catalog["lenses"] if fits(lens, item) and lens.get("filterThreadMm") != item["threadMm"]]
            notes.append(f"info: filter {item['id']}: fits {', '.join(direct) or 'no lens'} directly; with a step-up ring {', '.join(stepped) or 'none'}")
    missing = [lens["id"] for lens in catalog["lenses"] if lens["kind"] != "manual" and "filterThreadMm" not in lens]
    if missing:
        notes.append(f"info: lenses without a verified filter thread: {', '.join(missing)}")

    kit_lens = lenses["xc-15-45"]
    widest = min(point["f"] for point in kit_lens["maxAperture"])
    variable = max(item["stopsRange"][1] for item in catalog["filters"] if item["type"] == "nd-variable")
    sun = scene["hard-sun"]["ev100"][1]
    profiles = {profile["id"]: profile for profile in camera["video"]["profiles"]}
    flicker = catalog["videoRules"]["regions"]["hz50"]["flickerSafeShutter"]
    for situation in catalog["videoSituations"]:
        if situation["nd"] == "none" or situation["aperture"] == "auto":
            continue
        name = f"video situation {situation['id']}"
        aperture = widest if situation["aperture"] == "widest" else float(situation["aperture"].split("/")[1])
        if aperture < widest:
            notes.append(f"info: {name}: f/{aperture:g} is wider than the kit lens opens; it stops at f/{widest:g}")
            aperture = widest
        fps = situation["frameRate"]["hz50"]
        target = {"180-degree": 1 / (2 * fps), "flicker-safe": seconds(flicker[0]), "fast": 1 / 250}[situation["shutterRule"]]
        iso = max(situation["iso"]["min"], profiles[situation["profile"]]["isoMin"])
        stops = nd_stops(sun, aperture, iso, target)
        if stops <= 0:
            errors.append(f"{name}: marked nd {situation['nd']} but needs no ND in full sun")
        level = "warning" if stops > variable + rules["ndStops"]["toleranceStops"] else "info"
        notes.append(f"{level}: {name}: needs {stops:.1f} stops of ND in full sun at f/{aperture:g}, ISO {iso}, 1/{round(1 / target)} with the kit lens (variable ND tops out at {variable:g})")


def check_generated(generated, errors, video=False):
    facets = {facet["id"]: set(facet["values"]) for facet in json.loads((ROOT / "source" / "taxonomy.json").read_text())["facets"]}
    looks = {look["id"] for look in json.loads((ROOT / "source" / "looks.json").read_text())["looks"]}
    conditions = {condition["id"] for condition in json.loads((ROOT / "source" / "conditions.json").read_text())["conditions"]}
    for recipe in generated:
        name = f"recipe {recipe['id']}"
        if recipe.get("look") not in looks and not (video and "look" not in recipe):
            errors.append(f"{name}: unknown look {recipe.get('look')}")
        if recipe.get("look") is None and video:
            pass
        elif not video and recipe.get("condition") not in conditions:
            errors.append(f"{name}: unknown condition {recipe.get('condition')}")
        for facet, value in recipe.get("facets", {}).items():
            if facet not in facets:
                errors.append(f"{name}: unknown facet {facet}")
                continue
            for item in value if isinstance(value, list) else [value]:
                if item not in facets[facet]:
                    errors.append(f"{name}: facet {facet}={item!r} not in taxonomy")


catalog_schema = json.loads((ROOT / "schema.json").read_text())
catalog = json.loads((ROOT / "catalog.json").read_text())
generated_path = ROOT / "generated" / "recipes.json"
generated = json.loads(generated_path.read_text())["recipes"] if generated_path.exists() else []
video_path = ROOT / "generated" / "video-recipes.json"
video = json.loads(video_path.read_text())["recipes"] if video_path.exists() else []
errors, notes = [], []
for index, recipe in enumerate(video):
    validate(recipe, catalog_schema["$defs"]["videoRecipe"], catalog_schema, f"video[{index}]", errors)
validate(catalog, catalog_schema, catalog_schema, "$", errors)
for index, recipe in enumerate(generated):
    validate(recipe, catalog_schema["$defs"]["recipe"], catalog_schema, f"generated[{index}]", errors)
if not errors:
    check_generated(generated, errors)
    check_generated(video, errors, video=True)
    authored = len(catalog["recipes"])
    catalog["recipes"] = catalog["recipes"] + generated
    catalog["videoRecipes"] = video
    check_semantics(catalog, errors, notes)
    check_hardware(catalog, errors, notes)
    check_gear(catalog, errors, notes)
    catalog["recipes"] = catalog["recipes"][:authored]
for note in notes:
    if not note.startswith("info:") or "--verbose" in sys.argv:
        print(note)
for error in errors:
    print(f"error: {error}")
print(f"{len(catalog['recipes'])} authored + {len(generated)} generated photo recipes, {len(video)} video recipes, {len(catalog['situations'])} photo situations, {len(catalog['videoSituations'])} video situations, {len(catalog['lenses'])} lenses, {len(catalog['filters'])} filters, {len(catalog['flashes'])} flashes, {len(catalog['measurementProtocols'])} measurement protocols, {len(catalog['measurements'])} measurements, {len(catalog['kits'])} kits, {len(notes)} notes, {len(errors)} errors")
sys.exit(1 if errors else 0)
