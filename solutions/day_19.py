from pathlib import Path


def minimum_errors(sent, received):
    sent_length = len(sent)
    received_length = len(received)
    furthest = {1: 0}

    for errors in range(received_length + 1):
        for diagonal in range(-errors, errors + 1, 2):
            if diagonal == -errors or (
                diagonal != errors
                and furthest[diagonal - 1] < furthest[diagonal + 1]
            ):
                sent_index = furthest[diagonal + 1]
            else:
                sent_index = furthest[diagonal - 1] + 1

            received_index = sent_index - diagonal

            while (
                sent_index < sent_length
                and received_index < received_length
                and sent[sent_index] == received[received_index]
            ):
                sent_index += 1
                received_index += 1

            if received_index == received_length:
                return errors

            furthest[diagonal] = sent_index


with (Path(__file__).resolve().parents[1] / 'inputs' / 'day_19.txt').open() as file:
    sent = file.readline().strip()
    received = file.readline().strip()

print(minimum_errors(sent, received))
