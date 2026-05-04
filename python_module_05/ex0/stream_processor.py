from typing import Any, Type
from abc import ABC, abstractmethod


class DataProcessor(ABC):

    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    def format_output(self, result: str) -> str:
        return f"Output : {result}"


class NumericProcessor(DataProcessor):
    def process(self, data: Any) -> str:
        print(f"processing data: {data}")
        if not self.validate(data):
            return "Validation: Invalid data given !"
        else:
            print("Validation: Numeric data verified")
        lenn = len(data)
        res = sum(data)
        average = res / lenn
        formatted = super().format_output(
            f"Processed {lenn} numeric values, sum={res}, avg={average}"
        )
        return formatted

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            for n in data:
                if not type(n) is int:
                    return False
        else:
            return False
        return True


class TextProcessor(DataProcessor):
    def process(self, data: Any) -> str:
        print(f'processing data: "{data}"')
        if not self.validate(data):
            return "Validation: Invalid data given !"
        else:
            print("Validation: Text data verified")
        lenn = len(data)
        words = data.split()
        wlen = len(words)
        formatted = super().format_output(
            f"Processed text: {lenn} characters, {wlen} words"
        )
        return formatted

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        else:
            return False


class LogProcessor(DataProcessor):
    def process(self, data: Any) -> str:
        print(f'processing data: "{data}"')
        if not self.validate(data):
            return "Validation: Invalid data given !"
        else:
            print("Validation: Text data verified")
        level = data.rsplit(":")[0]
        message = data.rsplit(":")[1]
        type = "ALERT" if level == "ERROR" else "INFO"
        formatted = super().format_output(
            f"[{type}] " f"{level} level detected: {message}"
        )
        return formatted

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        else:
            return False


def numlist_tests() -> None:
    print("Initializing Numeric Processor...")
    ins = NumericProcessor()
    print(ins.process([1, 2, 3, 4, 5]))


def text_tests() -> None:
    print("\nInitializing Text Processor...")
    ins = TextProcessor()
    print(ins.process("Hello Nexus World"))


def log_tests() -> None:
    print("\nInitializing Log Processor...")
    ins = LogProcessor()
    print(ins.process("ERROR: Connection timeout"))


def pol_tests(parent: Type[DataProcessor], data: Any) -> str:
    ins = parent()
    return ins.process(data)


def run_pol():
    print("Processing multiple data types through same interface...\n")
    print("=========================================================")
    numeric = pol_tests(NumericProcessor, [1, 2, 3, 4, 5])
    print(numeric)
    print("=========================================================")
    textt = pol_tests(TextProcessor, "Hello Nexus World")
    print(textt)
    print("=========================================================")
    logg = pol_tests(LogProcessor, "INFO: System Ready")
    print(logg)
    print("=========================================================")


print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")
numlist_tests()
text_tests()
log_tests()
print("\n=== Polymorphic Processing Demo ===")
run_pol()
print("\nFoundation systems online. Nexus ready for advanced streams.")
