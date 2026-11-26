# Checks whether a randomly selected daily execution time has passed.
# Seperate from main.py since so manually run instances don't have the delay even without the 'manual' argument

from datetime import datetime, time, timedelta, timezone
from hashlib import sha256
from zoneinfo import ZoneInfo


# Defines the start and end of the valid window, and the timezone. I would've called the first var just "timezone" but datetime already uses that term
targetTimezone = ZoneInfo("America/New_York")
start = time(1, 15)
end = time(2, 30)


# Gets local times in the requested window
# Uses round-trip filtering, since otherwise the target time might pick a 
def getValidTargets(day):
    todayStart = datetime.combine(day, start)
    todayEnd = datetime.combine(day, end)
    targets = []
    candidate = todayStart

    while candidate <= todayEnd:
        withTimezone = candidate.replace(tzinfo=targetTimezone)
        roundTrip = withTimezone.astimezone(timezone.utc).astimezone(targetTimezone)

        if roundTrip.replace(tzinfo=None) == candidate:
            targets.append(withTimezone)

        candidate += timedelta(minutes=1)

    return targets


def main():
    now = datetime.now(targetTimezone)
    validTargets = getValidTargets(now.date())

    # Uses the date to select the same target every time this script runs
    seed = now.date().isoformat().encode()
    index = int.from_bytes(sha256(seed).digest(), "big") % len(validTargets)
    target = validTargets[index]

    # Compares UTC times to handle daylight saving transitions correctly
    targetPassed = now.astimezone(timezone.utc) >= target.astimezone(timezone.utc)

    print(f"Current time: {now:%Y-%m-%d %I:%M:%S %p %Z}")
    print(f"Target time: {target:%Y-%m-%d %I:%M %p %Z}")

    if targetPassed:
        print("Target reached. Starting BSKy Changer.")
        result = "true"
    else:
        print("Target not reached. Skipping this check.")
        result = "false"

    with open(__import__("os").environ["GITHUB_OUTPUT"], "a") as output:
        output.write(f"run={result}\n")


if __name__ == "__main__":
    main()
