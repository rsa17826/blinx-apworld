from __future__ import annotations

from rule_builder.rules import Has, Rule, True_

from worlds.AutoWorld import World

from . import game_data as data
from ._progression import PROG
from .locations import LOCATION_NAME_TO_ID
from .regions import reqs_to_rule


def set_all_rules(world: World) -> None:
  set_all_entrance_rules(world)
  set_all_location_rules(world)
  set_completion_condition(world)


def set_all_entrance_rules(world: World) -> None:
  for conn in data.CONNECTIONS:
    rule = reqs_to_rule(conn.get("requires"))
    if rule is None:
      continue

    entrance_name = conn.get("name") or f"{conn['from_region']} -> {conn['to_region']}"
    entrance = world.get_entrance(entrance_name)
    world.set_rule(entrance, rule)


def set_all_location_rules(world: World) -> None:
  for node in PROG:
    room = node["room"]
    rule = reqs_to_rule(node["requires"])
    if rule is None:
      continue

    for itemInfo in node["receive"]:
      if itemInfo.startswith(data.LOCATION_ITEM_PREFIXES + data.EVENT_ITEM_PREFIXES):
        world.set_rule(world.get_location(f"{room} - {itemInfo}"), rule)

      for prefix, template in data.LINKED_EVENT_TEMPLATES.items():
        if itemInfo.startswith(prefix):
          index = itemInfo.split(":", 1)[1]
          world.set_rule(world.get_location(template.format(room=room, index=index)), rule)





def set_completion_condition(world: World) -> None:
  rule: Rule[World] = True_()

  for option_name in data.COMPLETION_OPTIONS:
    if getattr(world.options, option_name):
      for group in data.COMPLETION_OPTIONS[option_name]:
        tempRule: Rule[World] = True_()
        for item in group:
          tempRule &= Has(item)

        rule &= tempRule



  # print(rule, "rulerulerulerule")
  world.set_completion_rule(rule)
