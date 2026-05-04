from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Optional


class DataStream(ABC):
    def __init__(self, stream_id: str) -> None:
        self.stream_id = stream_id

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        pass

    def filter_data(
        self, data_batch: List[Any], criteria: Optional[str] = None
    ) -> List[Any]:
        if not criteria:
            return data_batch
        filtered_result = []
        try:
            op = criteria[0]
            limit = float(criteria[1:])
            for val in data_batch:
                if isinstance(val, (int, float)):
                    if op == "=" and val == limit:
                        filtered_result.append(val)
                    elif op == "<" and val < limit:
                        filtered_result.append(val)
                    elif op == ">" and val > limit:
                        filtered_result.append(val)
        except Exception as e:
            print(f"Filter error, exactly a {type(e).__name__}: {e}")
            return []
        return filtered_result

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return {"stream_id": self.stream_id}


class SensorStream(DataStream):
    def process_batch(self, data_batch: List[Any]) -> str:
        try:
            count = len(data_batch)
            av = 0.0
            if count > 0:
                av = sum(data_batch) / count
            return (
                f"Sensor analysis: {count} readings processed, "
                f"avg temp: {av}°C"
            )
        except Exception as e:
            return f"Error: {e}"


class TransactionStream(DataStream):
    def process_batch(self, data_batch: List[int]) -> str:
        try:
            count = len(data_batch)
            net_flow = sum(data_batch)

            return (
                f"Transaction analysis: {count} operations, "
                f"net flow: {net_flow:+d} units"
            )
        except Exception as e:
            return f"Error: {e}"


class EventStream(DataStream):
    def process_batch(self, data_batch: List[str]) -> str:
        count = len(data_batch)
        errors = data_batch.count("error")
        return f"Event analysis: {count} events, {errors} error detected"


class StreamProcessor:
    def __init__(self) -> None:
        self.streams: Dict[str, DataStream] = {}

    def add_stream(self, stream: DataStream) -> None:
        self.streams[stream.stream_id] = stream

    def process_stream(self, stream_id: str, data: List[Any]) -> Optional[str]:
        if stream_id in self.streams:
            return self.streams[stream_id].process_batch(data)
        return None


if __name__ == "__main__":
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")
    processor = StreamProcessor()

    print("Initializing Sensor Stream...")
    print("Stream ID: SENSOR_001, Type: Environmental Data")
    sensor = SensorStream("SENSOR_001")
    processor.add_stream(sensor)

    sensor_data = [22.5, 65, 1013]

    print(
        f"Processing sensor batch: [temp:{sensor_data[0]},"
        f" humidity:{sensor_data[1]}, pressure:{sensor_data[2]}]"
    )
    print(processor.process_stream("SENSOR_001", sensor_data))
    print()

    print("Initializing Transaction Stream...")
    print("Stream ID: TRANS_001, Type: Financial Data")
    trans = TransactionStream("TRANS_001")
    processor.add_stream(trans)

    trans_data = [100, -150, 75]
    print(
        "Processing transaction batch:"
        f"[buy:{abs(trans_data[0])},"
        f"sell:{abs(trans_data[1])}, buy:{abs(trans_data[2])}]"
    )
    print(processor.process_stream("TRANS_001", trans_data))
    print()

    print("Initializing Event Stream...")
    print("Stream ID: EVENT_001, Type: System Events")
    event = EventStream("EVENT_001")
    processor.add_stream(event)

    event_data = ["login", "error", "logout"]
    print(f"Processing event batch: {event_data}")
    print(processor.process_stream("EVENT_001", event_data))
    print()

    print("=== Polymorphic Stream Processing ===")
    print("Processing mixed stream types through unified interface...\n")

    print("Batch 1 Results:")
    print(f"- Sensor data: {len(sensor_data)} readings processed")
    print(f"- Transaction data: {len(trans_data)} operations processed")
    print(f"- Event data: {len(event_data)} events processed")

    print("\nStream filtering active: High-priority data only")

    filtered_results = sensor.filter_data(sensor_data, ">50")
    large_data = trans.filter_data(trans_data, ">75")
    print(
        f"Filtered results: {len(filtered_results)} critical sensor alerts,"
        f" {len(large_data)} large transaction"
    )

    print("\nAll streams processed successfully. Nexus throughput optimal.")
