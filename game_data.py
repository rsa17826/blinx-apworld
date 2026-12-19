"""
Generic per-game data file.

Nothing in here is a built-in "engine" concept -- REGIONS/CONNECTIONS/EVENTS
below describe an arbitrary directed graph of regions, however this
particular game happens to be shaped (a menu with 11 levels, in this case).
A different game with a totally different topology (a linear world, a big
open map, a branching tree, whatever) would just populate these same three
structures differently -- the engine code (locations.py, regions.py,
rules.py, items.py, world.py) never needs to know or care about "levels" or
"hubs" as concepts.

To port these scripts to a different game, this file and `_progression.py`
(the progression/logic node list) are the only things you should need to
edit or replace.

This file runs `validate_config()` at import time. If the same fact is
represented in more than one place and those places disagree (e.g. a
connection references a region that was never declared, or an item required
somewhere is never actually granted anywhere), generation fails loudly with
`DataConsistencyError` instead of silently producing a broken/incorrect
multiworld.
"""

from __future__ import annotations

from typing import NotRequired, TypedDict

from ._progression import PROG
from itertools import product


# ---------------------------------------------------------------------------
# Region graph
# ---------------------------------------------------------------------------
GAME = "blinx"

# The region the player starts in / can always return to.
ORIGIN_REGION: str = "menu"

# Every region that exists in the world. This is the full node set of the
# graph -- CONNECTIONS below are the edges.
REGIONS: list[str] = ["menu", "null-shop"] + [f"{w}-{l}" for l in range(1, 5) for w in range(1, 9)] + [f"{w}-shop" for w in range(1, 9)]


class Connection(TypedDict):
  from_region: str
  to_region: str
  name: NotRequired[str] # entrance name; defaults to "{from_region} -> {to_region}"
  # OR-of-AND requirement groups, same format as _progression.py's "requires".
  # None / [] / [[]] all mean "always open".
  requires: NotRequired[list[list[str]]]


# The directed edges of the region graph. Any topology is fine here: a
# straight line, a menu-and-spoke (as below), a branching tree, a fully
# connected mesh, one-way shortcuts, etc.
from typing import cast

CONNECTIONS: list[Connection] = cast(
  list[Connection],
  [
    {
      "from_region": "menu",
      "to_region": f"{w}-{l}",
      "name": f"world {w}-{l}",
      "requires": [[f"level:{w}-{l}"]],
    }
    for l in range(1, 5)
    for w in range(1, 9)
  ]
  + [
    {
      "from_region": "menu",
      "to_region": f"{w}-shop",
      "name": f"world {w}-shop",
      "requires": [[f"level:{w}-shop"]],
    }
    for w in range(1, 9)
  ]
  + [
    {
      "from_region": f"{w}-shop",
      "to_region": "null-shop",
      "name": f"null-{w}-shop",
      "requires": [[]],
    }
    for w in range(1, 9)
  ],
)


class EventDef(TypedDict):
  room: str
  location_name: str
  item_name: str
  # OR-of-AND requirement groups. None / [] / [[]] means "always available".
  requires: NotRequired[list[list[str]] | None]


# Standalone logic events that aren't derived from a _progression.py node's
# "receive" list (e.g. per-star "can this star be gotten at all" checks used
# purely for logic gating elsewhere). If a game doesn't need any of these,
# this can just be an empty list.
EVENTS: list[EventDef] = []

# TODO expand each upgrade to all it's requires automatically
# also make sure it checks that all are granted items
UPGRADES: dict[str, list[str]] = {
  # "sweeper:t1": ["sweeper:t2", "sweeper:sand"],
  "sweeper:t2": ["sweeper:t3", "sweeper:flame", "sweeper:water"],
}

# ---------------------------------------------------------------------------
# Item categorization
# ---------------------------------------------------------------------------
# Purely a matter of *string prefix convention* for this game's item/receive
# names -- the engine only ever asks "does this name start with a prefix in
# category X", it never hardcodes what the prefixes themselves are.

# Prefixes for items that get placed as real, shuffled locations.
LOCATION_ITEM_PREFIXES: tuple[str, ...] = ("level:", "cat:", "sweeper:", "upg:")

# Prefixes for items that are logic-only events (not real placed locations).
EVENT_ITEM_PREFIXES: tuple[str, ...] = ("flag:", "canget:", "trash:")

# Prefixes for items that go in the real AP item pool as progression items.
POOL_PROGRESSION_PREFIXES: tuple[str, ...] = ("level:", "upg:", "sweeper:", "move:")

# Prefixes for items that are never created as real pool items (they're
# events/locations only, handled elsewhere in the item pool step).
NON_POOL_PREFIXES: tuple[str, ...] = ("flag:", "canget:", "cat:", "trash:")

# Items that always exist in the item pool regardless of whether they're
# granted by any _progression.py node's "receive" list (e.g. abilities the
# player starts able to find copies of that aren't gated behind a specific
# progression node). Previously called "moves" for this particular game --
# there's nothing move-specific about the mechanism itself.
# NOTE used for all items that are only added in the ap and not origionaly in the game as if not granted in game they wont be in any receives
CORE_ITEMS: tuple[str, ...] = ("move:pause", "move:ff", "move:rew", "move:rec", "move:slow", "move:fdm", "move:button", "move:dbjump", "move:target")

# Filler / trap items. Anything starting with "trap:" is classified as a
# trap, everything else here is classified as ordinary filler.
FILLER_ITEMS: tuple[str, ...] = ("filler:nothing",)

# Some _progression.py "receive" prefixes have a matching standalone
# location declared in EVENTS (e.g. receiving "star:2" should also apply
# that node's rule to the "can this star be got at all" event location).
# Maps receive-prefix -> a format string for the linked event's location
# name, using {room} and {index} (the part of the receive item after the
# prefix, e.g. "2" from "star:2") as placeholders. Purely data -- the engine
# just does template.format(room=..., index=...) and looks the location up.
LINKED_EVENT_TEMPLATES: dict[str, str] = {}


# ---------------------------------------------------------------------------
# Completion condition
# ---------------------------------------------------------------------------

# Name of the boolean world option that, when True, gates completion behind
# COMPLETION_REQUIRED_ITEMS. Set to None if completion should never be
# gated by an option (rule is then just always-True).
COMPLETION_OPTIONS: dict[str, list[list[str]]] = {
  "all_levels_complete": [
    [f"flag:beat {w}-{l}" for l in range(1, 5) for w in range(1, 9)],
  ]
}

OPTIONAL_CHECKS: dict[str, tuple[str, ...]] = {}

# ---------------------------------------------------------------------------
# Early-check weighting (used by generate_early / weight_early_checks option)
# ---------------------------------------------------------------------------

# Locations that get an early, weighted-random item forced onto them.
EARLY_CHECK_LOCATIONS: list[tuple[str, str]] = []

# (item_name, weight) pairs -- kept together as tuples so the item list and
# its weights can never silently drift out of sync in length/order.
EARLY_CHECK_POOL: list[tuple[str, float]] = []

from Options import Toggle

OPTIONS = {
  "Gameplay": (
    (
      "death_link",
      "Links your fate to other players in the multiworld.\nWhen enabled, if you die, everyone else on Death Link dies too. If they die, you die.",
      True,
      Toggle,
    ),
  ),
  "Win Condition": (
    (
      "all_levels_complete",
      "game won when all levels have been beaten",
      True,
      Toggle,
    ),
  ),
  "Invinites": (
    (
      "infinite_gold",
      "get 5 9's of gold, games default max cap",
      True,
      Toggle,
    ),
    (
      "specific_time_controls",
      "select exactly what time controls to have before entering every level - more can still be obtained in level but all collected are reset to the selected set when entering any level",
      False,
      Toggle,
    ),
  ),
}

EXTRA_SLOT_DATA: dict[str, int | float | str] = {}

# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------


def _upgrade_closure(item: str) -> list[str]:
  """item plus every item reachable through UPGRADES, in stable order."""
  out: list[str] = [item]
  for nxt in UPGRADES.get(item, []):
    for sub in _upgrade_closure(nxt):
      if sub not in out:
        out.append(sub)



  return out


def expand_requires(requires: list[list[str]]) -> list[list[str]]:
  """OR-of-AND -> OR-of-AND where every item that has an UPGRADES entry
  is replaced by 'it or anything it upgrades into'."""
  result: list[list[str]] = []
  for group in requires:
    if len(group) == 0:
      result.append([])
      continue

    # "item#N" style counts: expand only the base name, keep the suffix.
    per_item_options: list[list[str]] = []
    for item in group:
      base, sep, count = item.partition("#")
      per_item_options.append([alt + sep + count for alt in _upgrade_closure(base)])

    for combo in product(*per_item_options):
      combo_list = list(dict.fromkeys(combo)) # dedupe within the AND group
      if combo_list not in result:
        result.append(combo_list)



  return result


class DataConsistencyError(Exception):
  """Raised when the data files disagree with each other about a fact that
  MUST match everywhere it's represented, instead of allowing generation to
  potentially proceed with incorrect/incomplete data."""


def _all_requires_items(requires: list[list[str]] | None) -> set[str]:
  if not requires:
    return set()

  return {item for group in requires for item in group}


def validate_config() -> None:
  errors: list[str] = []
  region_set = set(REGIONS)

  # --- Region graph internal consistency ---
  if ORIGIN_REGION not in region_set:
    errors.append(f"ORIGIN_REGION '{ORIGIN_REGION}' is not declared in REGIONS.")

  for conn in CONNECTIONS:
    for key in ("from_region", "to_region"):
      if conn[key] not in region_set:
        errors.append(f"CONNECTIONS entry {conn} references region '{conn[key]}' not declared in REGIONS.")



  for event in EVENTS:
    if event["room"] not in region_set:
      errors.append(f"EVENTS entry {event} references room '{event['room']}' not declared in REGIONS.")


  seen_event_locations: set[str] = set()
  for event in EVENTS:
    key = f"{event['room']} - {event['location_name']}" if not event["location_name"].startswith(event["room"]) else event["location_name"]
    if event["location_name"] in seen_event_locations:
      errors.append(f"EVENTS declares duplicate location_name '{event['location_name']}'.")

    seen_event_locations.add(event["location_name"])

  # --- _progression.py rooms must be declared regions ---
  for node in PROG:
    if node["room"] not in region_set:
      errors.append(f"_progression.py references unknown room '{node['room']}' not declared in REGIONS.")


  # --- Build the universe of items that are actually ever granted ---
  granted_items: set[str] = set(CORE_ITEMS)
  for node in PROG:
    granted_items.update(node.get("receive", []))

  for event in EVENTS:
    granted_items.add(event["item_name"])

  # --- UPGRADES: every key and value must be a real granted pool item ---
  for key, values in UPGRADES.items():
    for name in (key, *values):
      if name not in granted_items:
        errors.append(f"UPGRADES references '{name}', which is never granted anywhere.")
      elif name.startswith(NON_POOL_PREFIXES):
        errors.append(f"UPGRADES references '{name}', which is never a real pool item.")



  def _has_cycle(start: str, seen: tuple[str, ...] = ()) -> bool:
    if start in seen:
      return True

    return any(_has_cycle(n, seen + (start,)) for n in UPGRADES.get(start, []))

  for key in UPGRADES:
    if _has_cycle(key):
      errors.append(f"UPGRADES has a cycle through '{key}'.")


  # --- Every item referenced in a requirement (progression or connection)
  #     must actually be granted somewhere, or it can never be satisfied. ---
  referenced_items: set[str] = set()
  for node in PROG:
    for group in node["requires"]:
      referenced_items.update(group)


  for conn in CONNECTIONS:
    referenced_items.update(_all_requires_items(conn.get("requires")))

  for event in EVENTS:
    referenced_items.update(_all_requires_items(event.get("requires")))

  # flag:starCanBeGot#N style items reference the base event item with a
  # "#N" suffix -- strip that before checking membership.
  def _base_name(item: str) -> str:
    return item.split("#", 1)[0]

  ungranted = {item for item in referenced_items if _base_name(item) not in granted_items}
  if ungranted:
    errors.append(
      f"""The following items are required somewhere (in _progression.py
      'requires', a CONNECTIONS requirement, or an EVENTS requirement) but
      are never granted by any _progression.py 'receive', CORE_ITEMS, or
      EVENTS item_name: {sorted(ungranted)}"""
    )

  # --- Every item referenced in ANY requires group -- including groups that
  #     are not on the "reachable" OR path, like a stray second alternative
  #     in an OR-of-AND list -- must be an item that CORE_ITEMS or some
  #     _progression.py node's 'receive' actually lists verbatim. This is
  #     deliberately narrower than 'granted_items' above (which also allows
  #     EVENTS item_name): a group referencing a name that's never once
  #     spelled out in CORE_ITEMS/receive is a broken/typo'd requirement,
  #     even if the node as a whole is still reachable via a different
  #     group in the same OR-of-AND list. ---
  core_and_receive_items: set[str] = set(CORE_ITEMS)
  for node in PROG:
    core_and_receive_items.update(node.get("receive", []))

  def _check_requires_groups(source_label: str, requires: list[list[str]] | None) -> None:
    if not requires:
      return

    for group in requires:
      for item in group:
        base = _base_name(item)
        if base not in core_and_receive_items:
          errors.append(f"{source_label} requires group {group} references item '{item}', which is not in CORE_ITEMS or any _progression.py node's 'receive' list.")
        elif base.startswith(NON_POOL_PREFIXES) and not base.startswith(EVENT_ITEM_PREFIXES):
          errors.append(f"{source_label} requires group {group} references item '{item}', which matches a NON_POOL_PREFIXES prefix -- it's never created as a real pool item, so it can never actually be granted to a player and used to satisfy this requirement.")




  for node in PROG:
    _check_requires_groups(f"_progression.py node {node}", node.get("requires"))

  for conn in CONNECTIONS:
    _check_requires_groups(f"CONNECTIONS entry {conn}", conn.get("requires"))

  for event in EVENTS:
    _check_requires_groups(f"EVENTS entry {event}", event.get("requires"))

  # --- CORE_ITEMS should not overlap items already granted via PROG receive
  #     under a location/event prefix, since that would double-declare it. ---

  # --- No two PROG nodes may grant the same (room, item) pair when that
  #     item is a real placed location (LOCATION_ITEM_PREFIXES). Each such
  #     pair is a location identity -- granting it from two different nodes
  #     means two different logic rules would silently overwrite each
  #     other's item placement at that single location. ---
  seen_location_pairs: dict[tuple[str, str], dict] = {}
  for node in PROG:
    room = node["room"]
    for item in node.get("receive", []):
      if not item.startswith(LOCATION_ITEM_PREFIXES):
        continue

      key = (room, item)
      if key in seen_location_pairs:
        errors.append(
          f"""Location collision: room '{room}' item '{item}' is granted by
          more than one _progression.py node ({seen_location_pairs[key]} and
          {node}), which would create two locations that overwrite each
          other's item placement."""
        )
      else:
        seen_location_pairs[key] = node



  # --- EVENTS locations must not collide with PROG-derived (room, item)
  #     locations either -- same room + same underlying item name means the
  #     event location and a PROG receive-derived location would be the
  #     same physical location declared twice, from different sources. ---
  for event in EVENTS:
    key = (event["room"], event["item_name"])
    if key in seen_location_pairs:
      errors.append(
        f"""Location collision: EVENTS entry {event} declares room
        '{event["room"]}' item '{event["item_name"]}', which is also
        granted by _progression.py node {seen_location_pairs[key]} --
        both would resolve to the same (room, item) location."""
      )


  # --- EARLY_CHECK_LOCATIONS must correspond to a real (room, receive) pair. ---
  all_receive_pairs = {(node["room"], item) for node in PROG for item in node.get("receive", [])}
  for room, receive_name in EARLY_CHECK_LOCATIONS:
    if (room, receive_name) not in all_receive_pairs:
      errors.append(f"EARLY_CHECK_LOCATIONS entry ('{room}', '{receive_name}') does not match any (room, receive) pair declared in _progression.py.")


  # --- EARLY_CHECK_POOL items must be real, known items. ---
  early_pool_names = {name for name, _weight in EARLY_CHECK_POOL}
  unknown_pool_items = early_pool_names - granted_items
  if unknown_pool_items:
    errors.append(f"EARLY_CHECK_POOL references unknown item(s): {sorted(unknown_pool_items)}")

  seen: set[str] = set()
  dupes: set[str] = set()
  for name, _weight in EARLY_CHECK_POOL:
    if name in seen:
      dupes.add(name)

    seen.add(name)

  if dupes:
    errors.append(f"EARLY_CHECK_POOL contains duplicate item name(s): {sorted(dupes)}")

  # --- LINKED_EVENT_TEMPLATES must resolve to real EVENTS-declared locations
  #     for every matching receive item in _progression.py. ---
  declared_event_locations = {event["location_name"] for event in EVENTS}
  for node in PROG:
    room = node["room"]
    for itemInfo in node.get("receive", []):
      for prefix, template in LINKED_EVENT_TEMPLATES.items():
        if itemInfo.startswith(prefix):
          index = itemInfo.split(":", 1)[1]
          expected_location = template.format(room=room, index=index)
          if expected_location not in declared_event_locations:
            errors.append(
              f"""_progression.py receive item '{itemInfo}' in room '{room}'
              expects a linked event location '{expected_location}' via
              LINKED_EVENT_TEMPLATES, but no such location is declared in EVENTS."""
            )





  # --- Completion items must actually be granted somewhere. ---
  for copt, val in COMPLETION_OPTIONS.items():
    for vval in val:
      missing_completion_items = set(vval) - granted_items
      if missing_completion_items:
        errors.append(f"COMPLETION_OPTIONS[{copt}] references item(s) never granted anywhere: {sorted(missing_completion_items)}")



  if errors:
    raise DataConsistencyError("Data file consistency check failed -- refusing to generate with potentially incorrect data:\n- " + "\n- ".join(errors))


validate_config()
