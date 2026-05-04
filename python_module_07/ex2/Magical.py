import abc


class Magical(abc.ABC):
    @abc.abstractmethod
    def cast_spell(self, spell_name: str, targets: list) -> dict: ...
    @abc.abstractmethod
    def channel_mana(self, amount: int) -> dict: ...
    @abc.abstractmethod
    def get_magic_stats(self) -> dict: ...
