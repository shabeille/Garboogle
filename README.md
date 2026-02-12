Garboogle
==
A fun little program I made in March 2025 during my CS lessons at school.

Backstory
---
I recall the reason I made this was to amass a lot of flags on my school's IT systems. Why? I don't know. I'm weird as 
fuck I guess. Actually, it was because I wanted to have the most flags on the school systems out of anyone. This was 
because, at the time, I was second place. In first place was the head of CS at my school. I wanted to beat him. 

I remember showing it to my head of CS (because he was practically my friend) to ask him how many flags this program 
would get. He saw the first line and immediately said "that's a flag." Apparently importing webbrowser raised a flag on 
my school IT systems.

This isn't quite the same as the original - I modified it a little bit to implement OOP and just generally polished the 
code a little bit. It's still not perfect as there remains a lot that I could improve.

Usage
-
`python main.py [iterations]`  
There are no dependencies.

You can add custom search engines to the `engines.json` file.

### Flags:
* `-v --verbose`
* `--infinite` for it to never stop
* `-e --engine` to specify the search engine. Must be a valid key from `engines.json`
* `-i --interval` to specify the number of seconds between each search request. Quite necessary if you don't want to get rate limited

Quirks
-
* For *some* reason, using the Bing search engine... only outputs search results in Chinese? I have no fucking clue why but it's funny as shit to me
* On Linux (not sure if this happens on Windows, but I don't recall it happening when I ran it on the school computers), something causes a constant stream of Warnings to be output to the console every time the program searches something, even if the verbose flag is off. This is probably a very easy fix but I can't be bothered.