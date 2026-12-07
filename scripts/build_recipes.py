#!/usr/bin/env python3
import json
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "catalog"
LADDERS = {
    "grainRoughness": ["off", "weak", "strong"],
    "colorChromeEffect": ["off", "weak", "strong"],
    "colorChromeFxBlue": ["off", "weak", "strong"],
    "dynamicRange": ["dr100", "dr200", "dr400"],
}
DR_MIN_ISO = {"dr200": 320, "dr400": 640}
BW = {"acros", "acros-ye", "acros-r", "acros-g", "monochrome", "monochrome-ye", "monochrome-r", "monochrome-g", "sepia"}


def load(name):
    return json.loads((ROOT / "source" / name).read_text())


def rank(parameter, value):
    ladder = LADDERS[parameter]
    return ladder.index("dr100" if value == "auto" else value)


def apply_delta(settings, parameter, rule, spec):
    current = settings.get(parameter)
    if rule.startswith("="):
        raw = rule[1:]
        settings[parameter] = type(current)(raw) if isinstance(current, (int, float)) and not isinstance(current, bool) else raw
        return
    if rule.startswith(">=") or rule.startswith("<="):
        raw, upward = rule[2:], rule.startswith(">=")
        if parameter in LADDERS:
            target, now = rank(parameter, raw), rank(parameter, current)
            if (upward and now < target) or (not upward and now > target):
                settings[parameter] = raw
        else:
            bound = float(raw)
            settings[parameter] = clamp(max(current, bound) if upward else min(current, bound), spec)
        return
    settings[parameter] = clamp(current + float(rule), spec)


def clamp(value, spec):
    value = min(max(value, spec["min"]), spec["max"])
    step = spec["step"]
    value = round(value / step) * step
    return int(value) if float(step).is_integer() else float(value)


def thirds(value):
    return round(float(Fraction(value).limit_denominator(3)) * 3) / 3


def attributes(settings, film, condition):
    base = film.get("attributes", {})
    bw = settings["filmSimulation"] in BW
    vividness = 0 if bw else base.get("vividness", 3) + settings["color"] / 2 + rank("colorChromeEffect", settings["colorChromeEffect"]) * 0.25
    warmth = (settings["whiteBalanceShiftRed"] - settings["whiteBalanceShiftBlue"]) / 4 + base.get("warmth", 0)
    if settings["whiteBalance"] == "colorTemperature":
        warmth += (5500 - settings.get("whiteBalanceKelvin", 5500)) / -1500
    contrast = base.get("contrast", 3) + (settings["highlight"] + settings["shadow"]) / 3 + settings["clarity"] / 5
    skin = base.get("skin", 3) - max(0, settings["color"] - 1) * 0.5 - max(0, settings["clarity"]) * 0.2
    low_light = {"night-city": 4, "neon-night": 4, "blue-hour": 3.5, "indoor-warm": 3.5}.get(condition["id"], 2)
    low_light += 0.5 if settings["highIsoNoiseReduction"] >= 0 else -0.5
    low_light -= rank("grainRoughness", settings["grainRoughness"]) * 0.5
    grain = rank("grainRoughness", settings["grainRoughness"]) * 2 + (1 if settings.get("grainSize") == "large" and settings["grainRoughness"] != "off" else 0)

    def bound(value, low, high):
        return int(max(low, min(high, round(value))))

    return {
        "vividness": bound(vividness, 0, 5),
        "warmth": bound(warmth, -2, 2),
        "contrast": bound(contrast, 0, 5),
        "skin": bound(skin, 0, 5),
        "lowLight": bound(low_light, 0, 5),
        "grain": bound(grain, 0, 5),
    }


def build():
    base = load("base.json")
    looks = load("looks.json")
    conditions = {condition["id"]: condition for condition in load("conditions.json")["conditions"]}
    specs = {parameter["id"]: parameter for parameter in base["parameters"]}
    films = {film["id"]: film for film in base["filmSimulations"]}
    recipes, seen, skipped = [], {}, []

    for look in looks["looks"]:
        for condition_id in look["fits"]:
            condition = conditions[condition_id]
            settings = {**looks["defaults"], **look["s"]}
            for parameter, rule in condition["deltas"].items():
                if parameter == "whiteBalance" and look.get("wbLocked"):
                    continue
                if parameter == "grainRoughness" and look.get("keepGrain") and rule == "=off":
                    rule = "<=weak"
                apply_delta(settings, parameter, rule, specs.get(parameter, {}))
            if settings["whiteBalance"] != "colorTemperature":
                settings.pop("whiteBalanceKelvin", None)
            if settings["grainRoughness"] == "off":
                settings.pop("grainSize", None)
            if settings["filmSimulation"] not in BW:
                settings.pop("monochromaticWarmCool", None)
                settings.pop("monochromaticMagentaGreen", None)
            low = max(160, DR_MIN_ISO.get(settings["dynamicRange"], 160))
            settings["iso"] = {"mode": "auto", "min": low, "max": condition["iso"]["max"], "minShutter": condition["iso"]["minShutter"]}
            bias = look.get("evBias", 0)
            ev = [thirds(max(-5, min(5, value + bias))) for value in condition["exposureCompensation"]]
            settings["exposureCompensation"] = [round(value, 4) for value in ev]

            fingerprint = json.dumps(settings, sort_keys=True)
            recipe_id = f"{look['id']}-{condition_id}"
            if fingerprint in seen:
                skipped.append((recipe_id, seen[fingerprint]))
                continue
            seen[fingerprint] = recipe_id

            facets = dict(look["f"])
            facets["environment"] = sorted(set(facets["environment"]) | set(condition["environment"]))
            facets.update({
                "light": condition_id,
                "timeOfDay": condition["timeOfDay"],
                "weather": condition["weather"],
                "family": look["family"],
                "kind": "bw" if settings["filmSimulation"] in BW else "color",
            })
            recipes.append({
                "id": recipe_id,
                "name": f"{look['name']} · {condition['name']}",
                "summary": f"{look['intent']} {condition['adaptation']}",
                "look": look["id"],
                "condition": condition_id,
                "origin": {"kind": "generated", "author": "byescaleira", "license": "CC-BY-4.0", "method": "look × condition v1", "sensor": "x-trans-v"},
                "cameras": ["x-m5"],
                "level": look["level"],
                "settings": settings,
                "attributes": attributes(settings, films[settings["filmSimulation"]], condition),
                "facets": facets,
            })
    return recipes, skipped


LOW_LIGHT = {"night-city", "neon-night", "indoor-warm", "blue-hour"}
LOG_LUTS = ["eterna", "provia", "velvia", "astia", "classic-chrome", "reala-ace", "pro-neg-std", "classic-neg", "acros"]
VIDEO_ORIGIN = {"kind": "generated", "author": "byescaleira", "license": "CC-BY-4.0", "method": "look → video v1", "sensor": "x-trans-v"}


def video_settings(settings, light, specs):
    video = {"profile": "film-simulation", "filmSimulation": settings["filmSimulation"], "whiteBalance": settings["whiteBalance"]}
    if settings["whiteBalance"] == "colorTemperature":
        video["whiteBalanceKelvin"] = settings["whiteBalanceKelvin"]
    video["whiteBalanceShiftRed"] = settings["whiteBalanceShiftRed"]
    video["whiteBalanceShiftBlue"] = settings["whiteBalanceShiftBlue"]
    day = light == "day"
    video["dynamicRange"] = "dr200" if day else "dr100"
    video["color"] = 0 if settings["filmSimulation"] in BW else clamp(min(settings["color"], 2), specs["color"])
    video["sharpness"] = clamp(min(settings["sharpness"], 0) - 2, specs["sharpness"])
    video["highIsoNoiseReduction"] = -2 if day else 0
    video["iso"] = {"mode": "auto", "min": DR_MIN_ISO["dr200"] if day else 160, "max": 3200 if day else 6400}
    return video


def build_video():
    base = load("base.json")
    looks = load("looks.json")
    specs = {parameter["id"]: parameter for parameter in base["parameters"]}
    recipes = []
    for look in looks["looks"]:
        settings = {**looks["defaults"], **look["s"]}
        fits = set(look["fits"])
        lights = (["day"] if fits - LOW_LIGHT else []) + (["low-light"] if fits & LOW_LIGHT else [])
        for light in lights:
            facets = {key: value for key, value in look["f"].items() if key not in ("environment",)}
            facets.update({"family": look["family"], "kind": "bw" if settings["filmSimulation"] in BW else "color"})
            recipes.append({
                "id": f"video-{look['id']}-{light}",
                "name": f"{look['name']} · Video{' low light' if light == 'low-light' else ''}",
                "summary": f"{look['intent']} Video version: softer sharpening, color capped at +2, {'DR200 for daylight' if light == 'day' else 'DR100 to keep ISO low at night'}. Grain, Color Chrome, Clarity and tone curve stay photo-only.",
                "look": look["id"],
                "light": light,
                "origin": VIDEO_ORIGIN,
                "cameras": ["x-m5"],
                "level": look["level"],
                "settings": video_settings(settings, light, specs),
                "facets": facets,
                "fieldTested": False,
            })
    for lut in LOG_LUTS:
        recipes.append({
            "id": f"log-{lut}",
            "name": f"F-Log2 · {lut.replace('-', ' ').title()} LUT",
            "summary": f"Record flat in F-Log2 and apply Fujifilm's official {lut.replace('-', ' ').title()} LUT when editing. Color and sharpness stay neutral; the look comes from the LUT.",
            "light": "log",
            "origin": {**VIDEO_ORIGIN, "method": "f-log2 + official LUT v1"},
            "cameras": ["x-m5"],
            "level": "pro",
            "settings": {
                "profile": "f-log2", "lut": lut, "whiteBalance": "daylight",
                "whiteBalanceShiftRed": 0, "whiteBalanceShiftBlue": 0,
                "color": 0, "sharpness": 0, "highIsoNoiseReduction": 0,
                "iso": {"mode": "auto", "min": 1250, "max": 6400},
            },
            "facets": {"mood": ["cinematic"], "family": "cine", "kind": "bw" if lut == "acros" else "color"},
            "fieldTested": False,
        })
    return recipes


recipes, skipped = build()
out = ROOT / "generated" / "recipes.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps({"method": "look × condition v1", "count": len(recipes), "recipes": recipes}, indent=2, ensure_ascii=False))
print(f"{len(recipes)} recipes written to {out.relative_to(ROOT.parent)}; {len(skipped)} duplicates skipped")
for recipe_id, original in skipped:
    print(f"  duplicate: {recipe_id} == {original}")
video = build_video()
video_out = ROOT / "generated" / "video-recipes.json"
video_out.write_text(json.dumps({"method": "look → video v1", "count": len(video), "recipes": video}, indent=2, ensure_ascii=False))
print(f"{len(video)} video recipes written to {video_out.relative_to(ROOT.parent)}")
sys.exit(0)
