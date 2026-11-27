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
      "level:level1-1",
    ],
  },
  {
    "room": "level1-1",
    "requires": [
      [],
    ],
    "receive": [
      "level:level1-2",
      "flag:beat level1-1",
    ],
  },
  {
    "room": "level1-2",
    "requires": [
      [],
    ],
    "receive": [
      "level:level1-3",
      "flag:beat level1-2",
    ],
  },
  {
    "room": "level1-3",
    "requires": [
      [],
    ],
    "receive": [
      "level:level1-4",
      "flag:beat level1-3",
    ],
  },
  {
    "room": "level1-4",
    "requires": [
      [],
    ],
    "receive": [
      "level:level2-1",
      "flag:beat level1-4",
    ],
  },
  {
    "room": "level2-1",
    "requires": [
      [],
    ],
    "receive": [
      "level:level2-2",
      "flag:beat level2-1",
    ],
  },
  {
    "room": "level2-2",
    "requires": [
      [],
    ],
    "receive": [
      "level:level2-3",
      "flag:beat level2-2",
    ],
  },
  {
    "room": "level2-3",
    "requires": [
      [],
    ],
    "receive": [
      "level:level2-4",
      "flag:beat level2-3",
    ],
  },
  {
    "room": "level2-4",
    "requires": [
      [],
    ],
    "receive": [
      "level:level3-1",
      "flag:beat level2-4",
    ],
  },
  {
    "room": "level3-1",
    "requires": [
      [],
    ],
    "receive": [
      "level:level3-2",
      "flag:beat level3-1",
    ],
  },
  {
    "room": "level3-2",
    "requires": [
      [],
    ],
    "receive": [
      "level:level3-3",
      "flag:beat level3-2",
    ],
  },
  {
    "room": "level3-3",
    "requires": [
      [],
    ],
    "receive": [
      "level:level3-4",
      "flag:beat level3-3",
    ],
  },
  {
    "room": "level3-4",
    "requires": [
      [],
    ],
    "receive": [
      "level:level4-1",
      "flag:beat level3-4",
    ],
  },
  {
    "room": "level4-1",
    "requires": [
      [],
    ],
    "receive": [
      "level:level4-2",
      "flag:beat level4-1",
    ],
  },
  {
    "room": "level4-2",
    "requires": [
      [],
    ],
    "receive": [
      "level:level4-3",
      "flag:beat level4-2",
    ],
  },
  {
    "room": "level4-3",
    "requires": [
      [],
    ],
    "receive": [
      "level:level4-4",
      "flag:beat level4-3",
    ],
  },
  {
    "room": "level4-4",
    "requires": [
      [],
    ],
    "receive": [
      "level:level5-1",
      "flag:beat level4-4",
    ],
  },
  {
    "room": "level5-1",
    "requires": [
      [],
    ],
    "receive": [
      "level:level5-2",
      "flag:beat level5-1",
    ],
  },
  {
    "room": "level5-2",
    "requires": [
      [],
    ],
    "receive": [
      "level:level5-3",
      "flag:beat level5-2",
    ],
  },
  {
    "room": "level5-3",
    "requires": [
      [],
    ],
    "receive": [
      "level:level5-4",
      "flag:beat level5-3",
    ],
  },
  {
    "room": "level5-4",
    "requires": [
      [],
    ],
    "receive": [
      "level:level6-1",
      "flag:beat level5-4",
    ],
  },
  {
    "room": "level6-1",
    "requires": [
      [],
    ],
    "receive": [
      "level:level6-2",
      "flag:beat level6-1",
    ],
  },
  {
    "room": "level6-2",
    "requires": [
      [],
    ],
    "receive": [
      "level:level6-3",
      "flag:beat level6-2",
    ],
  },
  {
    "room": "level6-3",
    "requires": [
      [],
    ],
    "receive": [
      "level:level6-4",
      "flag:beat level6-3",
    ],
  },
  {
    "room": "level6-4",
    "requires": [
      [],
    ],
    "receive": [
      "level:level7-1",
      "flag:beat level6-4",
    ],
  },
  {
    "room": "level7-1",
    "requires": [
      [],
    ],
    "receive": [
      "level:level7-2",
      "flag:beat level7-1",
    ],
  },
  {
    "room": "level7-2",
    "requires": [
      [],
    ],
    "receive": [
      "level:level7-3",
      "flag:beat level7-2",
    ],
  },
  {
    "room": "level7-3",
    "requires": [
      [],
    ],
    "receive": [
      "level:level7-4",
      "flag:beat level7-3",
    ],
  },
  {
    "room": "level7-4",
    "requires": [
      [],
    ],
    "receive": [
      "level:level8-1",
      "flag:beat level7-4",
    ],
  },
  {
    "room": "level8-1",
    "requires": [
      [],
    ],
    "receive": [
      "level:level8-2",
      "flag:beat level8-1",
    ],
  },
  {
    "room": "level8-2",
    "requires": [
      [],
    ],
    "receive": [
      "level:level8-3",
      "flag:beat level8-2",
    ],
  },
  {
    "room": "level8-3",
    "requires": [
      [],
    ],
    "receive": [
      "level:level8-4",
      "flag:beat level8-3",
    ],
  },
  {
    "room": "level8-4",
    "requires": [
      [],
    ],
    "receive": [
      # "level:level9-1",
      "flag:beat level8-4",
    ],
  },
  # {
  #   "room": "level9-1",
  #   "requires": [
  #     [],
  #   ],
  #   "receive": [
  #     "flag:beat level8-4",
  #   ],
  # },
]
