from typing import NotRequired, TypedDict


class ProgressionNode(TypedDict):
  room: str
  receive: list[str]
  # requires: NotRequired[list[list[str]]]
  requires: list[list[str]]
  info: NotRequired[str]


PROG: list[ProgressionNode] = [
  {
    "room": "menu",
    "requires": [
      [],
    ],
    "receive": [
      "level:1-1",
    ],
  },
  {
    "room": "1-1",
    "requires": [
      [
        "move:button",
      ],
      [
        "sweeper:t3",
        "trash:bomb",
      ],
      [
        "sweeper:t3",
        "trash:superbomb",
      ],
    ],
    "receive": [
      "level:1-2",
      "flag:beat 1-1",
    ],
  },
  {
    "room": "1-1",
    "requires": [
      [
        "move:slow",
      ],
      [
        "move:pause",
      ],
      [
        "move:fdm",
      ],
      [
        "move:rew",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "1-1",
    "requires": [
      [
        "sweeper:t3",
      ],
      [
        "move:button",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "1-1",
    "requires": [
      [
        "move:rew",
      ],
      [
        "move:button",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "1-2",
    "requires": [
      [
        "move:button",
      ],
    ],
    "receive": [
      "level:1-3",
      "level:1-shop",
      "flag:beat 1-2",
    ],
  },
  {
    "room": "1-2",
    "requires": [
      [],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "1-2",
    "requires": [
      [
        "move:button",
      ],
      [
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "1-2",
    "requires": [
      [
        "move:dbjump",
        "move:pause",
      ],
      [
        "move:dbjump",
        "move:rew",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "1-3",
    "requires": [
      [],
    ],
    "receive": [
      "level:1-4",
      "flag:beat 1-3",
    ],
  },
  {
    "room": "1-3",
    "requires": [
      [
        "sweeper:t3",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "1-3",
    "requires": [
      [],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "1-3",
    "requires": [
      [
        "sweeper:t3",
        "move:ff",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "1-4",
    "requires": [
      [],
    ],
    "receive": [
      "level:2-1",
      "flag:beat 1-4",
    ],
  },
  {
    "room": "2-1",
    "requires": [
      [
        "move:rew",
        "move:button",
      ],
      [
        "move:pause",
        "move:button",
      ],
      [
        "move:fdm",
        "move:dbjump",
        "move:button",
      ],
    ],
    "receive": [
      "level:2-2",
      "flag:beat 2-1",
    ],
  },
  {
    "room": "2-1",
    "requires": [
      [],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "2-1",
    "requires": [
      [
        "sweeper:water",
        "move:pause",
      ],
      [
        "move:dbjump",
        "move:fdm",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "2-1",
    "requires": [
      [
        "sweeper:water",
        "move:button",
        "move:rew",
        # "move:dbjump", # only to get out
      ],
      [
        "sweeper:water",
        "move:button",
        "move:pause",
        # "move:dbjump", # only to get out
      ],
      [
        "sweeper:water",
        "move:button",
        "move:slow",
        # "move:dbjump", # only to get out
      ],
      [
        "sweeper:water",
        "move:button",
        "move:fdm",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "2-2",
    "requires": [
      [
        "move:rew",
        "move:button",
      ],
      [
        "move:pause",
        "move:button",
      ],
      [
        "move:fdm",
        "move:dbjump",
      ],
      [
        "move:slow",
        "move:button",
      ],
    ],
    "receive": [
      "level:2-3",
      "level:2-shop",
      "flag:beat 2-2",
    ],
  },
  {
    "room": "2-2",
    "requires": [
      [
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "2-2",
    "requires": [
      [
        "sweeper:t3",
        "move:button",
        "move:slow",
      ],
      [
        "sweeper:t3",
        "move:button",
        "move:pause",
      ],
      [
        "sweeper:t3",
        "move:button",
        "move:rew",
      ],
      [
        "move:dbjump",
        "move:fdm",
      ],
      [
        "move:rew",
        "move:button",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "2-2",
    "requires": [
      [
        "sweeper:t2",
      ],
      [
        "sweeper:t3",
      ],
    ],
    "receive": [
      "cat:blue",
    ],
  },
  {
    "room": "2-2",
    "requires": [
      [
        "move:rew",
        "move:dbjump",
      ],
      [
        "move:rew",
        "move:button",
      ],
      [
        "move:dbjump",
        "move:fdm",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "2-3",
    "requires": [
      [
        "move:target",
        "move:dbjump",
      ],
      [
        "move:target",
        "move:fdm",
      ],
      [
        "move:fdm",
        "move:dbjump",
      ],
    ],
    "receive": [
      "level:2-4",
      "flag:beat 2-3",
    ],
  },
  {
    "room": "2-3",
    "requires": [
      [
        "move:target",
        "move:dbjump",
      ],
      [
        "move:target",
        "move:fdm",
      ],
      [
        "move:fdm",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "2-3",
    "requires": [
      [
        "move:target",
        "move:dbjump",
        "sweeper:t3",
      ],
      [
        "move:target",
        "move:fdm",
        "sweeper:t3",
      ],
      [
        "move:fdm",
        "sweeper:t3",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:blue",
    ],
  },
  {
    "room": "2-3",
    "requires": [
      [
        "move:target",
        "move:dbjump",
        "sweeper:water",
      ],
      [
        "move:target",
        "move:fdm",
        "sweeper:water",
      ],
      [
        "move:fdm",
        "sweeper:water",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "2-3",
    "requires": [
      [
        "move:target",
        "move:dbjump",
      ],
      [
        "move:target",
        "move:fdm",
      ],
      [
        "move:fdm",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "2-4",
    "requires": [
      [],
    ],
    "receive": [
      "level:3-1",
      "flag:beat 2-4",
    ],
  },
  {
    "room": "3-1",
    "requires": [
      [
        "move:button",
        "move:dbjump",
      ],
      [
        "move:button",
        "move:fdm",
      ],
    ],
    "receive": [
      "level:3-2",
      "flag:beat 3-1",
    ],
  },
  {
    "room": "3-1",
    "requires": [
      [
        "sweeper:t3",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "3-1",
    "requires": [
      [
        "move:button",
        "move:dbjump",
      ],
      [
        "move:button",
        "move:fdm",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "3-1",
    "requires": [
      [
        "move:button",
        "move:dbjump",
        "move:rew",
      ],
      [
        "move:button",
        "move:dbjump",
        "move:fdm",
        "move:rew",
      ],
      [
        "move:button",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "3-2",
    "requires": [
      [
        "move:dbjump",
        # "move:button",
      ],
    ],
    "receive": [
      "level:3-3",
      "level:3-shop",
      "flag:beat 3-2",
    ],
  },
  {
    "room": "3-2",
    "requires": [
      [],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "3-2",
    "requires": [
      [
        "sweeper:t3",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "3-2",
    "requires": [
      [
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "3-3",
    "requires": [
      [
        "move:rec",
        "move:fdm",
      ],
      [
        "move:dbjump",
        "move:fdm",
      ],
      [
        "move:dbjump",
        "move:rec",
      ],
    ],
    "receive": [
      "level:3-4",
      "flag:beat 3-3",
    ],
  },
  {
    "room": "3-3",
    "requires": [
      [
        "move:dbjump",
      ],
      [
        "move:fdm",
      ],
      [
        "move:slow",
      ],
      [
        "move:pause",
      ],
      [
        "move:rew",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "3-3",
    "requires": [
      [
        "move:fdm",
      ],
      [
        "move:dbjump",
      ],
      [
        "move:slow",
      ],
      [
        "move:pause",
      ],
      [
        "move:rew",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "3-3",
    "requires": [],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "3-4",
    "requires": [
      [],
    ],
    "receive": [
      "level:4-1",
      "flag:beat 3-4",
    ],
  },
  {
    "room": "4-1",
    "requires": [
      [
        "move:rec",
        "move:slow",
        "move:button",
        "upg:retryHolder#1",
      ],
      [
        "move:rec",
        "move:pause",
        "move:button",
        "upg:retryHolder#1",
      ],
      [
        "move:rec",
        "move:rew",
        "move:button",
        "upg:retryHolder#1",
      ],
      [
        # "trash:superbomb", # not required, octobollons can shoot tall trash
        "move:dbjump",
        "move:button",
        "upg:retryHolder#1",
      ],
      [
        "move:fdm",
        "move:dbjump",
        # "trash:superbomb", # not required, octobollons can shoot tall trash
        "upg:retryHolder#1",
      ],
      [
        "move:fdm",
        "move:dbjump",
        "move:rew",
        "upg:retryHolder#1",
      ],
    ],
    "receive": [
      "level:4-2",
      "flag:beat 4-1",
    ],
  },
  {
    "room": "4-1",
    "requires": [
      [
        "move:fdm",
        "move:dbjump",
      ],
      [
        "move:rec",
        "move:slow",
        "move:button",
        "sweeper:t2",
      ],
      [
        "move:rec",
        "move:slow",
        "move:button",
        "sweeper:t2",
      ],
      [
        "move:rec",
        "move:slow",
        "move:button",
        "sweeper:t2",
      ],
      [
        "move:rec",
        "move:slow",
        "move:button",
        "sweeper:t3",
      ],
      [
        "move:rec",
        "move:slow",
        "move:button",
        "sweeper:t3",
      ],
      [
        "move:rec",
        "move:slow",
        "move:button",
        "sweeper:t3",
      ],
      [
        # "trash:superbomb", # not required, octobollons can shoot tall trash
        "move:dbjump",
        "move:button",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "4-1",
    "requires": [
      [
        "move:fdm",
        "move:dbjump",
      ],
      [
        "move:rec",
        "move:dbjump",
        "move:slow",
        "move:button",
      ],
      [
        "move:rec",
        "move:dbjump",
        "move:slow",
        "move:button",
      ],
      [
        "move:rec",
        "move:dbjump",
        "move:slow",
        "move:button",
      ],
      [
        # "trash:superbomb", # not required, octobollons can shoot tall trash
        "move:dbjump",
        "move:button",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "4-1",
    "requires": [
      [
        "move:fdm",
        "move:dbjump",
      ],
      [
        "move:rec",
        "move:slow",
        "move:button",
      ],
      [
        "move:rec",
        "move:slow",
        "move:button",
      ],
      [
        "move:rec",
        "move:slow",
        "move:button",
      ],
      [
        # "trash:superbomb", # not required, octobollons can shoot tall trash
        "move:dbjump",
        "move:button",
      ],
    ],
    "receive": [
      "cat:blue",
    ],
  },
  {
    "room": "4-1",
    "requires": [
      [
        "move:fdm",
        "move:dbjump",
      ],
      [
        "move:rec",
        "move:dbjump",
        "move:button",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "4-2",
    "requires": [
      [
        "move:button",
        "upg:retryHolder#1",
      ],
    ],
    "receive": [
      "level:4-3",
      "level:4-shop",
      "flag:beat 4-2",
    ],
  },
  {
    "room": "4-2",
    "requires": [
      [
        "move:fdm",
        "move:dbjump",
        "sweeper:t2",
      ],
      [
        "move:fdm",
        "move:dbjump",
        "sweeper:t3",
      ],
      [
        "move:pause",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "4-2",
    "requires": [
      [],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "4-2",
    "requires": [
      [
        "sweeper:t2",
      ],
      [
        "sweeper:t3",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "4-2",
    "requires": [
      [
        "move:button",
      ],
    ],
    "receive": [
      "cat:blue",
    ],
  },
  {
    "room": "4-3",
    "requires": [
      [
        "move:button",
        "upg:retryHolder#1",
      ],
    ],
    "receive": [
      "level:4-4",
      "flag:beat 4-3",
    ],
  },
  {
    "room": "4-3",
    "requires": [
      [],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "4-3",
    "requires": [
      [
        "move:button",
      ],
    ],
    "receive": [
      "cat:blue",
    ],
  },
  {
    "room": "4-3",
    "requires": [
      [
        "move:button",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "4-3",
    "requires": [
      [
        "move:button",
        "sweeper:t3",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "4-4",
    "requires": [
      [
        "upg:retryHolder#1",
      ],
    ],
    "receive": [
      "level:5-1",
      "flag:beat 4-4",
    ],
  },
  {
    "room": "5-1",
    "requires": [
      [
        "move:button",
        "move:dbjump",
        "upg:retryHolder#2",
      ],
      [
        "move:dbjump",
        "move:fdm",
        "upg:retryHolder#2",
      ],
    ],
    "receive": [
      "level:5-2",
      "flag:beat 5-1",
    ],
  },
  {
    "room": "5-1",
    "requires": [
      [],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "5-1",
    "requires": [
      [
        "move:pause",
        "move:button",
      ],
      [
        "move:slow",
        "move:button",
      ],
      [
        "move:rew",
        "move:button",
      ],
      [
        "move:dbjump",
        "move:fdm",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "5-1",
    "requires": [
      [
        "move:dbjump",
        "move:pause",
        "move:fdm",
      ],
      [
        "move:dbjump",
        "move:pause",
        "move:button",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "5-2",
    "requires": [
      [
        "move:dbjump",
        "move:button",
        "move:slow",
        "upg:retryHolder#2",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:rew",
        "upg:retryHolder#2",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:rec",
        "upg:retryHolder#2",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:pause",
        "upg:retryHolder#2",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:fdm",
        "upg:retryHolder#2",
      ],
    ],
    "receive": [
      "level:5-3",
      "level:5-shop",
      "flag:beat 5-2",
    ],
  },
  {
    "room": "5-2",
    "requires": [
      [
        "move:dbjump",
        "move:pause",
        "move:button",
      ],
      [
        "move:dbjump",
        "move:pause",
        "move:rew",
        "move:button",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "5-2",
    "requires": [
      [
        "move:ff",
        "move:button",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "5-2",
    "requires": [
      [
        "move:dbjump",
        "move:button",
        "move:slow",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:rew",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:rec",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:pause",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:fdm",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "5-3",
    "requires": [
      [
        "move:button",
        "move:dbjump",
        "upg:retryHolder#2",
      ],
    ],
    "receive": [
      "level:5-4",
      "flag:beat 5-3",
    ],
  },
  {
    "room": "5-3",
    "requires": [
      [
        "move:button",
        "move:dbjump",
      ],
      [
        "move:fdm",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "5-3",
    "requires": [
      [
        "move:button",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "5-3",
    "requires": [
      [
        "move:pause",
        "move:button",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "5-4",
    "requires": [
      [
        "upg:retryHolder#2",
      ],
    ],
    "receive": [
      "level:6-1",
      "flag:beat 5-4",
    ],
  },
  {
    "room": "6-1",
    "requires": [
      [
        "move:fdm",
        "move:dbjump",
        "move:button",
        "move:target",
        "upg:retryHolder#3",
      ],
      [
        "move:rec",
        "move:pause",
        "move:dbjump",
        "move:button",
        "move:target",
        "upg:retryHolder#3",
      ],
      [
        "move:rec",
        "move:slow",
        "move:dbjump",
        "move:button",
        "move:target",
        "upg:retryHolder#3",
      ],
      [
        "move:rec",
        "move:rew",
        "move:dbjump",
        "move:button",
        "move:target",
        "upg:retryHolder#3",
      ],
    ],
    "receive": [
      "level:6-2",
      "flag:beat 6-1",
    ],
  },
  {
    "room": "6-1",
    "requires": [
      [
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "6-1",
    "requires": [
      [
        "sweeper:t3",
        "move:dbjump",
      ],
      [
        "move:dbjump",
        "move:fdm",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "6-1",
    "requires": [
      [],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "6-2",
    "requires": [
      [
        "move:fdm",
        "move:dbjump",
        "upg:retryHolder#3",
      ],
      [
        "move:fdm",
        "move:button",
        "move:target",
        "upg:retryHolder#3",
      ],
      [
        "move:slow",
        "move:button",
        "move:target",
        "upg:retryHolder#3",
      ],
      [
        "move:pause",
        "move:button",
        "move:target",
        "upg:retryHolder#3",
      ],
      [
        "move:rew",
        "move:button",
        "move:target",
        "upg:retryHolder#3",
      ],
    ],
    "receive": [
      "level:6-3",
      "level:6-shop",
      "flag:beat 6-2",
    ],
  },
  {
    "room": "6-2",
    "requires": [
      [
        "move:dbjump",
        "move:fdm",
      ],
      [
        "move:slow",
        "move:button",
        "move:dbjump",
        # "sweeper:t3", out only
      ],
      [
        "move:pause",
        "move:button",
        "move:dbjump",
        # "sweeper:t3", out only
      ],
      [
        "move:rew",
        "move:button",
        "move:dbjump",
        # "sweeper:t3", out only
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "6-2",
    "requires": [
      [
        "move:dbjump",
        "move:fdm",
      ],
      [
        "move:slow",
        "move:button",
        "move:dbjump",
      ],
      [
        "move:pause",
        "move:button",
        "move:dbjump",
      ],
      [
        "move:rew",
        "move:button",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "6-2",
    "requires": [
      [
        "move:dbjump",
        "move:fdm",
      ],
      [
        "move:slow",
        "move:button",
        "move:dbjump",
        "move:target",
      ],
      [
        "move:pause",
        "move:button",
        "move:dbjump",
        "move:target",
      ],
      [
        "move:rew",
        "move:button",
        "move:dbjump",
        "move:target",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "6-3",
    "requires": [
      [
        "move:dbjump",
        "move:rew",
        "upg:retryHolder#3",
      ],
      [
        "move:dbjump",
        "move:fdm",
        "upg:retryHolder#3",
      ],
    ],
    "receive": [
      "level:6-4",
      "flag:beat 6-3",
    ],
  },
  {
    "room": "6-3",
    "requires": [
      [
        "move:dbjump",
      ],
      [
        "move:dbjump",
        "move:button",
      ],
      [
        "move:dbjump",
        "move:rew",
      ],
      [
        "move:dbjump",
        "move:rec",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "6-3",
    "requires": [
      [
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "6-3",
    "requires": [
      [
        "move:dbjump",
        "move:rew",
      ],
      [
        "move:dbjump",
        "move:rew",
        "move:button",
      ],
      [
        "move:dbjump",
        "move:rew",
        "move:rew",
      ],
      [
        "move:dbjump",
        "move:rew",
        "move:rec",
      ],
      [
        "move:dbjump",
        "move:fdm",
      ],
      [
        "move:dbjump",
        "move:fdm",
        "move:button",
      ],
      [
        "move:dbjump",
        "move:fdm",
        "move:rew",
      ],
      [
        "move:dbjump",
        "move:fdm",
        "move:rec",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "6-4",
    "requires": [
      [
        "upg:retryHolder#3",
      ],
    ],
    "receive": [
      "level:7-1",
      "flag:beat 6-4",
    ],
  },
  {
    "room": "7-1",
    "requires": [
      ["move:dbjump", "move:button", "move:fdm", "upg:retryHolder#4"],
      ["move:dbjump", "move:button", "move:pause", "upg:retryHolder#4"],
      ["move:dbjump", "move:button", "move:rec", "upg:retryHolder#4"],
      ["move:dbjump", "move:button", "move:slow", "upg:retryHolder#4"],
      ["move:dbjump", "move:button", "move:rew", "upg:retryHolder#4"],
    ],
    "receive": [
      "level:7-2",
      "flag:beat 7-1",
    ],
  },
  {
    "room": "7-1",
    "requires": [
      [
        "move:dbjump",
        "sweeper:t3",
        "move:button",
        "move:fdm",
      ],
      [
        "move:dbjump",
        "sweeper:t3",
        "move:button",
        "move:pause",
      ],
      [
        "move:dbjump",
        "sweeper:t3",
        "move:button",
        "move:rec",
      ],
      [
        "move:dbjump",
        "sweeper:t3",
        "move:button",
        "move:slow",
      ],
      [
        "move:dbjump",
        "sweeper:t3",
        "move:button",
        "move:rew",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "7-1",
    "requires": [
      [
        "move:dbjump",
        "move:button",
        "move:fdm",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:pause",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:rec",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:slow",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:rew",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "7-1",
    "requires": [
      [
        "move:dbjump",
        "move:button",
        "move:fdm",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:pause",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:rec",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:slow",
      ],
      [
        "move:dbjump",
        "move:button",
        "move:rew",
      ],
    ],
    "receive": [
      "cat:blue",
    ],
  },
  {
    "room": "7-1",
    "requires": [
      [
        "move:button",
        "move:dbjump",
        "move:fdm",
      ],
      [
        "move:button",
        "move:dbjump",
        "move:pause",
      ],
      [
        "move:button",
        "move:dbjump",
        "move:rec",
      ],
      [
        "move:button",
        "move:dbjump",
        "move:slow",
      ],
      [
        "move:button",
        "move:dbjump",
        "move:rew",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "7-2",
    "requires": [
      ["move:dbjump", "move:rew", "move:pause", "upg:retryHolder#4"],
      ["move:dbjump", "move:rew", "move:pause", "upg:retryHolder#4"],
      ["move:dbjump", "move:fdm", "move:pause", "upg:retryHolder#4"],
    ],
    "receive": [
      "level:7-3",
      "level:7-shop",
      "flag:beat 7-2",
    ],
  },
  {
    "room": "7-2",
    "requires": [
      [
        "move:pause",
      ],
      [
        "move:dbjump",
        "sweeper:t2",
        "move:rew",
      ],
      [
        "move:dbjump",
        "sweeper:t2",
        "move:pause",
      ],
      [
        "move:dbjump",
        "sweeper:t2",
        "move:fdm",
      ],
      [
        "move:dbjump",
        "sweeper:t3",
        "move:rew",
      ],
      [
        "move:dbjump",
        "sweeper:t3",
        "move:pause",
      ],
      [
        "move:dbjump",
        "sweeper:t3",
        "move:fdm",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "7-2",
    "requires": [
      [
        "move:rew",
        "move:pause",
        "move:ff",
      ],
      [
        "move:dbjump",
        "move:fdm",
        "move:ff",
        "move:pause",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "7-2",
    "requires": [
      [
        "move:rew",
        "move:pause",
        "move:dbjump",
      ],
      [
        "move:rew",
        "move:pause",
        "move:dbjump",
      ],
      [
        "move:dbjump",
        "move:fdm",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "7-2",
    "requires": [
      [
        "move:dbjump",
        "move:rew",
        "move:pause",
      ],
      [
        "move:dbjump",
        "move:rew",
        "move:pause",
      ],
      [
        "move:dbjump",
        "move:fdm",
      ],
    ],
    "receive": [
      "cat:blue",
    ],
  },
  {
    "room": "7-3",
    "requires": [
      ["move:button", "move:rew", "sweeper:t3", "upg:retryHolder#4"],
      [
        "move:dbjump",
        "move:fdm",
        "move:button", # did it once without button but can't make the jump again
        "upg:retryHolder#4",
      ],
      ["move:button", "move:pause", "sweeper:t3", "upg:retryHolder#4"],
      ["move:dbjump", "move:pause", "move:fdm", "move:button", "upg:retryHolder#4"],
    ],
    "receive": [
      "level:7-4",
      "flag:beat 7-3",
    ],
  },
  {
    "room": "7-3",
    "requires": [
      [
        "move:button",
        "move:rew",
        "sweeper:t3",
      ],
      [
        "move:dbjump",
        "move:rew",
        "sweeper:t3",
        "move:fdm",
      ],
      [
        "move:button",
        "sweeper:t3",
        "move:pause",
      ],
      [
        "move:dbjump",
        "sweeper:t3",
        "move:pause",
        "move:fdm",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "7-3",
    "requires": [
      [
        "move:button",
        "move:rew",
        "move:dbjump",
      ],
      [
        "move:dbjump",
        "move:rew",
        "move:fdm",
        "move:button",
      ],
      [
        "move:button",
        "move:pause",
        "move:dbjump",
      ],
      [
        "move:dbjump",
        "move:pause",
        "move:fdm",
        "move:button",
      ],
      [
        "move:button",
        "move:rew",
        "sweeper:t3",
      ],
      [
        "move:dbjump",
        "move:rew",
        "move:fdm",
        "move:button",
      ],
      [
        "move:button",
        "move:pause",
        "sweeper:t3",
      ],
      [
        "move:dbjump",
        "move:pause",
        "move:fdm",
        "move:button",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "7-3",
    "requires": [
      [
        "move:button",
        "move:rew",
      ],
      [
        "move:dbjump",
        "move:rew",
        "move:fdm",
      ],
      [
        "move:button",
        "move:pause",
      ],
      [
        "move:dbjump",
        "move:pause",
        "move:fdm",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "7-3",
    "requires": [
      [
        "move:button",
        "move:rew",
      ],
      [
        "move:dbjump",
        "move:rew",
        "move:fdm",
      ],
      [
        "move:button",
        "move:pause",
      ],
      [
        "move:dbjump",
        "move:pause",
        "move:fdm",
      ],
    ],
    "receive": [
      "cat:blue",
    ],
  },
  {
    "room": "7-4",
    "requires": [
      ["upg:retryHolder#4"],
    ],
    "receive": [
      "level:8-1",
      "flag:beat 7-4",
    ],
  },
  {
    "room": "8-1",
    "requires": [
      ["upg:retryHolder#3", "move:fdm", "move:dbjump", "move:button", "move:pause", "upg:retryHolder#5"],
      ["upg:retryHolder#3", "move:ff", "move:dbjump", "move:button", "move:pause", "upg:retryHolder#5"],
      ["upg:retryHolder#3", "move:target", "move:dbjump", "move:button", "move:pause", "upg:retryHolder#5"],
      ["upg:retryHolder#3", "move:fdm", "move:dbjump", "move:button", "move:ff", "upg:retryHolder#5"],
      ["upg:retryHolder#3", "move:ff", "move:dbjump", "move:button", "upg:retryHolder#5"],
      ["upg:retryHolder#3", "move:dbjump", "move:target", "move:button", "move:ff", "upg:retryHolder#5"],
    ],
    "receive": [
      "level:8-2",
      "flag:beat 8-1",
    ],
  },
  {
    "room": "8-1",
    "requires": [
      [],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "8-1",
    "requires": [
      [
        "move:button",
        "move:pause",
      ],
      [
        "move:button",
        "move:slow",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "8-1",
    "requires": [
      [
        "upg:retryHolder#3",
        "move:fdm",
        "move:dbjump",
        "move:button",
        "move:dbjump",
      ],
      [
        "upg:retryHolder#3",
        "move:ff",
        "move:button",
        "move:dbjump",
      ],
      [
        "upg:retryHolder#3",
        "move:target",
        "move:button",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "8-2",
    "requires": [
      ["upg:retryHolder#3", "move:button", "move:dbjump", "upg:retryHolder#5"],
      ["upg:retryHolder#3", "move:dbjump", "move:ff", "move:dbjump", "upg:retryHolder#5"],
    ],
    "receive": [
      "level:8-3",
      "level:8-shop",
      "flag:beat 8-2",
    ],
  },
  {
    "room": "8-2",
    "requires": [
      [
        "upg:retryHolder#3",
        "move:button",
        "move:pause",
      ],
      [
        "upg:retryHolder#3",
        "move:dbjump",
        "move:pause",
        "move:ff",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "8-2",
    "requires": [
      [
        "upg:retryHolder#3",
        "move:button",
        "move:pause",
        "move:ff",
      ],
      [
        "upg:retryHolder#3",
        "move:dbjump",
        "move:pause",
        "move:ff",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "8-2",
    "requires": [
      [
        "upg:retryHolder#3",
        "move:dbjump",
        "move:ff",
      ],
      [
        "upg:retryHolder#3",
        "move:dbjump",
        "sweeper:flame",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "8-3",
    "requires": [
      ["upg:retryHolder#3", "move:pause", "move:rec", "upg:retryHolder#5"],
      ["upg:retryHolder#3", "move:fdm", "move:rec", "move:dbjump", "upg:retryHolder#5"],
      ["upg:retryHolder#3", "move:pause", "move:ff", "upg:retryHolder#5"],
      ["upg:retryHolder#3", "move:fdm", "move:ff", "move:dbjump", "upg:retryHolder#5"],
    ],
    "receive": [
      "level:8-4",
      "flag:beat 8-3",
    ],
  },
  {
    "room": "8-3",
    "requires": [
      [
        "upg:retryHolder#3",
        "move:fdm",
        "move:dbjump",
      ],
      [
        "upg:retryHolder#3",
        "move:pause",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:red",
    ],
  },
  {
    "room": "8-3",
    "requires": [
      [
        "upg:retryHolder#3",
        "move:pause",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:gold",
    ],
  },
  {
    "room": "8-3",
    "requires": [
      [
        "upg:retryHolder#3",
        "move:pause",
        "move:dbjump",
      ],
    ],
    "receive": [
      "cat:silver",
    ],
  },
  {
    "room": "8-4",
    "requires": [
      ["upg:retryHolder#5"],
    ],
    "receive": [
      # "level:9-1",
      "flag:beat 8-4",
    ],
  },
  {
    "room": "1-shop",
    "requires": [
      [],
    ],
    "receive": [
      "upg:retryHolder",
      "upg:timeHolder",
      "canget:sweeper:t2",
    ],
  },
  {
    "room": "2-shop",
    "requires": [
      [],
    ],
    "receive": [
      "upg:retryHolder",
      "upg:timeHolder",
      "canget:sweeper:t2",
      "trash:bomb",
    ],
  },
  {
    "room": "3-shop",
    "requires": [
      [],
    ],
    "receive": [
      "upg:retryHolder",
      "upg:timeHolder",
      "upg:moreTrash",
      "canget:sweeper:t2",
      "canget:sweeper:sand", # 1
      "trash:bomb",
    ],
  },
  {
    "room": "4-shop",
    "requires": [
      [],
    ],
    "receive": [
      "upg:retryHolder",
      "upg:timeHolder",
      "canget:sweeper:t2",
      "canget:sweeper:t3",
      "canget:sweeper:flame", # 2
      "trash:bomb",
      "trash:superbomb",
    ],
  },
  {
    "room": "5-shop",
    "requires": [
      [],
    ],
    "receive": [
      "upg:retryHolder",
      "upg:timeHolder",
      "canget:sweeper:t2",
      "canget:sweeper:sand", # 1
      "trash:bomb",
      "trash:superbomb",
    ],
  },
  {
    "room": "6-shop",
    "requires": [
      [],
    ],
    "receive": [
      "upg:retryHolder",
      "upg:timeHolder",
      "canget:sweeper:t2",
      "canget:sweeper:t3",
      "canget:sweeper:flame", # 2
      "canget:sweeper:water", # 2
      "trash:bomb",
      "trash:superbomb",
    ],
  },
  {
    "room": "7-shop",
    "requires": [
      [],
    ],
    "receive": [
      "upg:timeHolder",
      "canget:sweeper:t3",
      "canget:sweeper:flame", # 2
      "trash:bomb",
      "trash:superbomb",
      "trash:spikeBullet",
    ],
  },
  {
    "room": "8-shop",
    "requires": [
      [],
    ],
    "receive": [
      "canget:sweeper:t2",
      "canget:sweeper:t3",
      "canget:sweeper:flame", # 2
      "canget:sweeper:water", # 2
      "canget:sweeper:sand", # 1
      "trash:bomb",
      "trash:superbomb",
      "trash:spikeBullet",
    ],
  },
  {
    "room": "null-shop",
    "requires": [
      [
        "canget:sweeper:t2",
      ],
    ],
    "receive": [
      "sweeper:t2",
    ],
  },
  {
    "room": "null-shop",
    "requires": [
      [
        "canget:sweeper:t3",
      ],
    ],
    "receive": [
      "sweeper:t3",
    ],
  },
  {
    "room": "null-shop",
    "requires": [
      [
        "canget:sweeper:flame", # 2
      ],
    ],
    "receive": [
      "sweeper:flame", # 2
    ],
  },
  {
    "room": "null-shop",
    "requires": [
      [
        "canget:sweeper:water", # 2
      ],
    ],
    "receive": [
      "sweeper:water", # 2
    ],
  },
  {
    "room": "null-shop",
    "requires": [
      [
        "canget:sweeper:sand", # 1
      ],
    ],
    "receive": [
      "sweeper:sand", # 1
    ],
  },
  # {
  #   "room": "9-1",
  #   "requires": [
  #     [
  # ],
  #   ],
  #   "receive": [
  #     "flag:beat 8-4",
  #   ],
  # },
]
