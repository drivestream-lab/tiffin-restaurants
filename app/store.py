restaurants: dict[str, dict] = {}  # id -> {"name", "phone", "opens", "closes", "menu"}
tablets: dict[str, list[str]] = {}  # restaurant id -> order ids waiting for an answer
