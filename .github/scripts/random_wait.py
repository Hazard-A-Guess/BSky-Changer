# Selects and waits for a random target time between 2:30 and 3:15 AM
# Seperate from main.py since so manually run instances don't have the delay even without the 'manual' argument

from datetime import datetime, time, timedelta, timezone
from random import choice
from time import sleep
from zoneinfo import ZoneInfo



# Defines the start and end of the valid window, and the timezone. I would've called the first var just "timezone" but datetime already uses that term
targetTimezone = ZoneInfo("America/New_York")
start = time(2, 30)
end = time(3, 15)



# Gets local times in the requested window
# Normally I'd skip daylight savings filtering for something like this, but of course I chose a timeframe that's right in the middle of when it happens, so I need to do round-trip filtering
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

    target = choice(validTargets)
    waitTime = max(0, (target - now).total_seconds())

    print(f"Current time: {now:%Y-%m-%d %I:%M:%S %p %Z}")
    print(f"Target time: {target:%Y-%m-%d %I:%M %p %Z}")

    if waitTime:
        print(f"Waiting {waitTime / 60:.1f} minutes")
        sleep(waitTime)
        print("Waiting finished, executing.")
    else:
        print("Target time passed, executing immediately.")

if __name__ == "__main__":
    main()
