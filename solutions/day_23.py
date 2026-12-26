from pathlib import Path

registers = dict.fromkeys("abcd", 0)

with (Path(__file__).resolve().parents[1] / 'inputs' / 'day_23.txt').open(encoding="utf-8") as file:
    program = [line.split() for line in file if line.strip()]

loop_ends = {
    instruction[2]: index
    for index, instruction in enumerate(program)
    if instruction[0] == "djnz"
}


def value(operand):
    if operand in registers:
        return registers[operand]
    return int(operand)


def execute(start, end):
    index = start

    while index < end:
        instruction = program[index]
        command = instruction[0]

        if command.endswith(":"):
            loop_end = loop_ends[command[:-1]]
            counter = program[loop_end][1]
            remaining = registers[counter]

            inner_counters = {
                line[1]
                for line in program[index + 1:loop_end]
                if line[0] == "djnz"
            }

            seen = {}

            while remaining:
                state = tuple(registers[name] for name in sorted(inner_counters))

                if state in seen:
                    previous_remaining, previous_registers = seen[state]
                    period = previous_remaining - remaining
                    repetitions = remaining // period

                    if repetitions:
                        for name in registers:
                            change = registers[name] - previous_registers[name]
                            registers[name] += change * repetitions

                        remaining -= period * repetitions
                        continue

                seen[state] = (remaining, registers.copy())
                execute(index + 1, loop_end)
                remaining -= 1

            registers[counter] = 0
            index = loop_end + 1
            continue

        _, register, operand = instruction

        if command == "set":
            registers[register] = int(operand)
        elif command == "add":
            registers[register] += value(operand)
        elif command == "sub":
            registers[register] -= value(operand)

        index += 1


execute(0, len(program))
print(registers["a"])
