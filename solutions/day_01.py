from pathlib import Path


def main():
    input_path = Path(__file__).resolve().parents[1] / 'inputs' / 'day_01.txt'
    with input_path.open(encoding='utf-8') as input_file:
        values = iter(input_file.read().split())

    threshold = int(next(values))
    print(sum(float(temperature) < threshold for temperature in values))


if __name__ == '__main__':
    main()
