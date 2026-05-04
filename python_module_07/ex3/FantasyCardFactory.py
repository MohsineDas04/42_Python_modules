from ex0.Card import Card
from ex3.CardFactory import CardFactory
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.Deck import Deck
from ex1.ArtifactCard import ArtifactCard
from random import choice


class FantasyCardFactory(CardFactory):
    def __init__(self):
        self.creature_templates = {
            "dragon": {
                "name": "Fire Dragon",
                "cost": 5,
                "rarity": "Legendary",
                "att": 7,
                "hp": 5,
            },
            "doblin": {
                "name": "Goblin Warrior",
                "cost": 2,
                "rarity": "Common",
                "att": 2,
                "hp": 1,
            },
        }
        self.spell_templates = {
            "fire": {
                "name": "Fireball",
                "cost": 3,
                "rarity": "Rare",
                "effect": "damage",
            },
            "ice": {
                "name": "Black Ice",
                "cost": 3,
                "rarity": "common",
                "effect": "damage",
            },
            "lightning": {
                "name": "Blinkstrike",
                "cost": 5,
                "rarity": "Very rare",
                "effect": "damage",
            },
        }
        self.artifact_templates = {
            "ring": {
                "name": "Punchy ring",
                "cost": 8,
                "rarity": "rare",
                "durability": 8,
                "effect": "breaks the unbreakable",
            },
            "staff": {
                "name": "Health banker",
                "cost": 5,
                "rarity": "common",
                "durability": 10,
                "effect": "heals faster by x2",
            },
            "crystal": {
                "name": "Crystal wall",
                "cost": 8,
                "rarity": "rare",
                "durability": 5,
                "effect": "protects from strong attacks and reduces damage",
            },
        }

    def create_creature(self, name_or_power: str | int | None = None) -> Card:
        if not name_or_power:
            raise ValueError("name_or_power parameter is required")
        name_or_power = str(name_or_power).lower()
        name = self.creature_templates[name_or_power]["name"]
        cost = self.creature_templates[name_or_power]["cost"]
        rarity = self.creature_templates[name_or_power]["rarity"]
        att = self.creature_templates[name_or_power]["att"]
        hp = self.creature_templates[name_or_power]["hp"]
        return CreatureCard(name, cost, rarity, att, hp)

    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        if not name_or_power:
            raise ValueError("name_or_power parameter is required")
        name_or_power = str(name_or_power).lower()
        name = self.artifact_templates[name_or_power]["name"]
        cost = self.artifact_templates[name_or_power]["cost"]
        rarity = self.artifact_templates[name_or_power]["rarity"]
        dur = self.artifact_templates[name_or_power]["durability"]
        effect = self.artifact_templates[name_or_power]["effect"]
        return ArtifactCard(name, cost, rarity, dur, effect)

    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        if not name_or_power:
            raise ValueError("name_or_power parameter is required")
        name_or_power = str(name_or_power).lower()
        name = self.spell_templates[name_or_power]["name"]
        cost = self.spell_templates[name_or_power]["cost"]
        rarity = self.spell_templates[name_or_power]["rarity"]
        effect = self.spell_templates[name_or_power]["effect"]
        return SpellCard(name, cost, rarity, effect)

    def get_supported_types(self) -> dict:
        return {
            "creatures": list(self.creature_templates.keys()),
            "spells": list(self.spell_templates.keys()),
            "artifacts": list(self.artifact_templates.keys()),
        }

    def create_themed_deck(self, size: int) -> dict:
        new_deck = Deck()
        c_keys = list(self.creature_templates.keys())
        s_keys = list(self.spell_templates.keys())
        a_keys = list(self.artifact_templates.keys())

        for i in range(size):
            if i % 3 == 0:
                cr = choice(c_keys)

                new_deck.add_card(self.create_creature(cr))
            if i % 3 == 1:
                sr = choice(s_keys)

                new_deck.add_card(self.create_spell(sr))
            if i % 3 == 2:
                ar = choice(a_keys)

                new_deck.add_card(self.create_artifact(ar))

        return {
            "deck_object": new_deck,
            "theme": "Fantasy",
            "count": len(new_deck.cards),
        }
