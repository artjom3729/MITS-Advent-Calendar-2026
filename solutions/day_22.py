from pathlib import Path

with (Path(__file__).resolve().parents[1] / 'inputs' / 'day_22.txt').open(encoding='utf-8') as file:
    pixels = file.readline().split(':', 1)[1].strip()
    max_deletions = int(file.readline().split(':', 1)[1])

pixel_count = len(pixels)

if max_deletions >= pixel_count:
    print(0)
else:
    dp = [[0] * (max_deletions + 1) for _ in range(pixel_count + 1)]

    for start in range(pixel_count - 1, -1, -1):
        for deletions in range(max_deletions + 1):
            if deletions >= pixel_count - start:
                continue

            best = 1 + dp[start + 1][deletions]

            if deletions > 0:
                best = min(best, dp[start + 1][deletions - 1])

            count = 0
            removed = 0

            for end in range(start, pixel_count):
                if pixels[end] == pixels[start]:
                    count += 1
                    length = 1 if count == 1 else 1 + len(str(count))
                    best = min(best, length + dp[end + 1][deletions - removed])
                else:
                    removed += 1
                    if removed > deletions:
                        break

            dp[start][deletions] = best

    print(dp[0][max_deletions])
