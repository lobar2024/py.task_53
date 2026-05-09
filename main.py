from abc import ABC, abstractmethod

class DataProcessor(ABC):
    def process(self, data):
        data = self.read(data)
        data = self.transform(data)
        return self.save(data)

    @abstractmethod
    def read(self, data): pass

    @abstractmethod
    def transform(self, data): pass

    def save(self, data):
        print(f"  Saqlandi: {data}")
        return data

class CSVProcessor(DataProcessor):
    def read(self, data):
        print("  CSV o'qildi")
        return [row.split(",") for row in data.strip().split("\n")]

    def transform(self, data):
        return [[cell.strip() for cell in row] for row in data]

class JSONProcessor(DataProcessor):
    import json
    def read(self, data):
        print("  JSON o'qildi")
        import json; return json.loads(data)

    def transform(self, data):
        if isinstance(data, list):
            return [str(item).upper() for item in data]
        return data

if __name__ == "__main__":
    csv = CSVProcessor()
    csv.process("ali, 21\nvali, 22\nsoli, 19")

    import json
    jp = JSONProcessor()
    jp.process(json.dumps(["python", "java", "c++"]))
