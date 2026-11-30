# Randomly changes BSky bio (+profile pic) automatically
# This program has minimal error handling
# Requires Python 3.13

from datetime import datetime, time
from zoneinfo import ZoneInfo
from atproto import Client, models
from random import choice
import sys
import json
import os


# Sets timezone, saves a timestamp of when execution started
easternTime = ZoneInfo("America/New_York")
currentTime = datetime.now(easternTime)
timestamp = currentTime.strftime("%Y-%m-%d, %H:%M")
today = currentTime.strftime("%Y-%m-%d")

with open("settings.json", "r", encoding="utf-8") as file:
  settings = json.load(file)

# Immediately quits if told to
if not settings["active"]:
  with open("log.txt", "a", encoding="utf-8") as file:
    file.write(f"\n\n[{timestamp}]\n")

    file.write("Program disabled. No changes made.")
  sys.exit()

# "Manual" run type bypasses standard once-per-day limit
runType = "Automatic"
if len(sys.argv) > 1 and sys.argv[1].lower() == "manual":
  runType = "Manual"


forms = {}

with open("history.json", "r", encoding="utf-8") as file:
  history = json.load(file)

# Checks if date is different from last auto-run, and time is appropriate. Quits if run is invalid
if runType == "Automatic":
  if currentTime.time() < time(1, 30) or history["lastUpdateTime"] == today:
    with open("log.txt", "a", encoding="utf-8") as file:
      file.write(f"\n\n[{timestamp}]\n")

      file.write("Attempted to auto-run outside the permitted time or when bio had already been changed today. No changes made.")
    sys.exit()


# Grabs all forms and puts them in a dictionary with their indexes. The if-statment prevents the currently selected form from being added
with open("forms.txt", "r", encoding="utf-8") as file:
  for x in file:
    i, n = x.strip().split(": ", 1)
    if i != history["lastRoll"]:
      forms[i] = n

# Picks a random index, then sets 'form' to the string associated with that index
index = choice(list(forms.keys()))
form = forms[index]


# If profile pic changing is also enabled, determines which image in which subfolder to use
imagePath = None
if settings["changeProfilePic"]:
  imageFolder = os.path.join("Images", settings["imageSet"])

  imageFile = next(
    (file for file in os.listdir(imageFolder)
      if file.startswith(index + "_")),
    None
  )

  if imageFile:
    imagePath = os.path.join(imageFolder, imageFile)


# Creates a string with of the full new bio text, with the placeholder in bio.txt swapped out
with open("bio.txt", "r", encoding="utf-8") as file:
  bio = file.read()

newBio = bio.replace("{PLACEHOLDER}", form)


"""
This section is all commented out so it doesn't run until it's ready :3

# Connects to Bluesky's API and logs in. Uses GitHub Secrets to store username and password
client = Client()
client.login(os.getenv("BSKY_USERNAME"), os.getenv("BSKY_APP_PASSWORD"))

profileRecord = client.app.bsky.actor.profile.get(
  client.me.did,
  "self"
)

# The part that actually changes the bio and pfp...
profile = profileRecord.value

profile.description = newBio

if settings["changeProfilePic"]:
  with open(imagePath, "rb") as file:
    avatarBlob = client.upload_blob(file.read()).blob

  profile.avatar = avatarBlob

# ...and then pushes those changes back to Bluesky
client.com.atproto.repo.put_record(
  models.ComAtprotoRepoPutRecord.Data(
    repo = client.me.did,
    collection = models.ids.AppBskyActorProfile,
    rkey = "self",
    swap_record = profileRecord.cid,
    record = profile
  )
)
"""


# Writes result to log
with open("log.txt", "a", encoding="utf-8") as file:
  file.write(f"\n\n[{timestamp}]\n")

  file.write(f"Execution Type: {runType}\n")

  file.write(f"Form Chosen: {index} - {form}\n")

  if settings["changeProfilePic"]:
    file.write(f"Image Chosen: {imagePath}\n")
  else:
    file.write("Image Chosen: None (Avatar Changing Disabled)")

# Updates info for json, lastUpdateTime is skipped for manual runs to avoid interfering with automatic ones
# (If you really need to know when it happened, check the log file)
history["lastRoll"] = index
if runType == "Automatic":
  history["lastUpdateTime"] = today

with open("history.json", "w", encoding="utf-8") as file:
  json.dump(history, file, indent=2)
