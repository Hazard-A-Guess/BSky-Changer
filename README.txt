Automatic Bluesky Bio/Profile Pic Changer
Aka: Hazard spent too much time making himself into a gimmick account

I wanted to make my shapeshifting a little meta, so I did :P

This program requires Python 3.13 and some dependencies. Install with [python -m pip install -r requirements.txt]

It also has basically no error handling, since it wasn't originally written with the idea that anyone else would be using it and I'm overconfident in my own ability. If you want to use this for something, either write your own error handling or be very careful.



===Running the program===

- It runs at 2:30 AM Eastern Time every day, but waits for a random duration of up to 45 minutes before actually doing anything. Shapeshifting is nothing if not unpredictable~
- This isn't configurable within the program itself, since GitHub provides its own scheduling abilities
- You can also force a manual run, use the -manual argument to bypass the normal once-per-day limit. This skips the randomized delay

Once it runs, it will simply take a randomly selected index (as defined in forms.txt), and grab the associated bio text, plugs it into the placeholder in bio.txt, and puts that text into your Bluesky bio. If profile-pic changing is enabled, it will also grab the appropriate image.

Available settings: 
  - Active: Boolean true/false. If false, the program will quit immediately. Just an in-program way to turn everything off
  - Change Profile Pic: Boolean true/false. If false, only your bio will be changed, your profile pic will be left as-is.
  - Image Set: String value. Defines which subfolder within Images to pull from if Change Profile Pic is true. I plan on using this to switch between normal PFPs and Pride Month versions



===File Structure===

+ main.py - The program. It's the part that does the things. You're smart, you understand this.

+ settings.json - I don't have to explain this one either. You know what settings are.

+ bio.txt - Defines most of the bio, minus the part that's going to get swapped out after each roll. Include {DAILY} (brackets included) to indicate where the random bit goes.

+ forms.txt - Lists all the possible forms and their associated indexes, which means it also determines which indexes are possible (ex. 001 - Dog). Make sure the index itself is first.

+ Images/ - Contains subfolders which in turn have all the images. Make sure to preface each image with the appropriate index (ex. 001_dog.jpg), otherwise it won't grab the right file. If you're using multiple subfolders, use the same index numbers in each. The text after the index is for (formerly) human readers, you can put whatever there to describe the image.

+ log.txt - Produces outputs after each roll saying when the roll was performed, what the result was, and other relevant info

+ history.json - Stores when the last automatic roll was done and what the last roll (automatic or manual) resulted in, in a way that can be read by the program. Used to prevent re-runs on the same day without explicit permission and also prevent the same thing from being rolled twice in a row.



===Other Things of Note===
There isn't anything, but it felt weird to end on the list of files. Can you tell that I'm not a software dev?

...

I probably spent three weeks trying to get this to run locally on my laptop and it didn't work. I am so tired.
