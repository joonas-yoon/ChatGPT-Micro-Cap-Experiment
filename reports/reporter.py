import os

# current directory
CWD = os.path.dirname(os.path.abspath(__file__))


class Reporter:
    def __init__(self):
        self.logs = []
        self.output_file = None

    def set_output_file(self, filename: str):
        if not filename.endswith('.txt'):
            filename += '.txt'
        self.output_file = os.path.join(CWD, filename)

    def append(self, message: str):
        self.logs.append(message)

    # print and add to logs from all args
    def print(self, *args):
        message = ' '.join(str(arg) for arg in args)
        print(message)
        self.append(message)

    def save(self, filepath: str = None):
        path = filepath or self.output_file
        if not path:
            raise ValueError("Output file name not set.")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        print("Saving report to", os.path.relpath(path))
        with open(path, 'w', encoding='utf-8') as f:
            for log in self.logs:
                f.write(log + '\n')
