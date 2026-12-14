# Hidden for 16 Years, Found in Under 5 Hours: How Claude Spotted a Dwarf Planet Candidate in Old Telescope Data

## Headline options

1. **Hidden for 16 Years, Found in Under 5 Hours: How Claude Spotted a Dwarf Planet Candidate in Old Telescope Data**
2. A Scientist Asked Claude to Find Planet Nine. It Found Something Else.
3. Shift and Stack, Explained From Zero: The Trick That Found a Dwarf Planet Candidate in Old Data
4. Two Teams, One Hidden World: The Honest Story of Claude's Dwarf Planet Candidate
5. We Didn't Need a New Telescope: What a 2010 Photo Teaches Us About AI in Science

**Chosen headline:** Hidden for 16 Years, Found in Under 5 Hours: How Claude Spotted a Dwarf Planet Candidate in Old Telescope Data
**Tags:** Artificial Intelligence · Astronomy · Claude · Science · Space
**Subtitle:** A PhD researcher asked Claude to find Planet Nine. By his account, in under five hours, it found a world beyond Neptune estimated at 700–900 km across instead, sitting in public telescope images since 2010. Then an MIT team turned out to have found the same object. Here's the whole story from zero, with the technique explained and every number sourced.

![Cover: 16 YEARS HIDDEN. AI FOUND IT. Found in under 5 hours. An artist's impression of the dwarf planet candidate next to Gul](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/00-cover.jpg)
*From my DWARF reel. The world in the circle is an artist's impression; nobody has a real close-up of it.*

In November 2010, a telescope in Hawaii photographed a patch of sky that held a world estimated at about one-third of Pluto's diameter. Nobody noticed it, then or for the next sixteen years.

In November 2026, by the account of the researcher who ran it, Claude found it in under five hours, while it was looking for a completely different planet.

I use Claude almost every day. When I read this story I had two reactions at once: *wow*, and *wait, what exactly happened here?* So I read the original post, the MIT paper and the database records, and I checked every number. Here's the whole thing from zero, including the parts the viral headlines skip.

One warning first: this object is a **dwarf planet candidate**, not a confirmed dwarf planet. That word matters, and I'll explain why.

---

## TL;DR: the version you can tell a friend

- **The challenge:** Nolan Koblischke, an astrophysics PhD researcher at the University of Toronto, asked Claude (the Fable 5.2 model) to find Planet Nine in public telescope data. Planet Nine is still hypothetical, and Claude didn't find it.
- **What it found instead:** a dwarf planet candidate far beyond Neptune, estimated at **700–900 km across**, about one-third of Pluto's diameter. It's in public images going back to **2010**.
- **How:** it was too faint to see in any single image, so Claude wrote its own **shift-and-stack** software and tried **up to 25,000 possible paths** for each patch of sky it searched. Nolan reports the search took **just under five hours**.
- **The twist:** a team at **MIT** had found the same object independently, with a bigger search designed by humans, and posted their paper first (13 Nov 2026). They call it **TESS TNO-2**. Combining both teams' data made the orbit estimate about **four times more precise**.
- **The honest part:** it's a candidate, the size is an estimate, and neither the Anthropic post nor the MIT preprint has been peer-reviewed. The lesson isn't "AI replaced astronomers". The data was already there, and what changed was how it was searched.

---

## The challenge: "Please find Planet 9."

Nolan Koblischke studies galaxies, not planets. He says he has a habit: when a new Claude model comes out, he hands it an ambitious astronomy problem to see what happens. When Claude Fable 5.2 came out in early November 2026, he picked one of the hardest in the field.

His prompt began with five words: **"Please find Planet 9."**

![Nolan Koblischke, astrophysics PhD researcher, University of Toronto. Prompt to Claude, Nov 2026: Please find Planet 9.](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/03-please-find-planet-9.jpg)
*The first line of the real prompt, quoted from Nolan's post on anthropic.com (8 Dec 2026).*

Planet Nine is a proposed planet, never observed. In 2016, astronomers Konstantin Batygin and Michael Brown suggested that a planet of more than about 10 Earth masses might orbit far beyond Neptune, because a handful of distant icy objects have orbits clustered in a way a hidden planet could explain. Nobody has seen it, so it is still **hypothetical**.

![Planet Nine, hypothetical: proposed in 2016 to explain odd orbits far out, never observed. The dashed orbit is a guess, not a known path.](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/04-planet-nine-hypothetical.jpg)
*An illustration, not to scale. Planet Nine's dashed orbit is a guess.*

Claude didn't find Planet Nine, and nobody expected it to. What makes this story interesting is what it found on the way.

## Hidden in plain sight since 2010

The object Claude found had been photographed many times before anyone knew it existed:

- **17 November 2010:** first known image, from the Pan-STARRS1 telescope in Hawaii. Pan-STARRS caught it on three nights between 2010 and 2014.
- **December 2019:** NASA's TESS satellite photographed it (TESS Sector 19). A Subaru telescope image from 3 December 2019 has it too.
- **December 2022 and December 2023:** TESS again.

All of that data was public. The world was in the pictures; it was just too faint for anyone to see.

![A real Pan-STARRS1 archive image from 17 Nov 2010, centred on the object's position. 2026: hidden for 16 years](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/01-hidden-16-years.jpg)
*A real Pan-STARRS1 exposure (STScI / MAST) from 17 November 2010, centred on where the object was. You can't pick it out by eye, which is the point.*

Then, in November 2026, the search Nolan describes took **just under five hours**. That number comes from his own account. Turning the find into a credible candidate took weeks of checking by people, which I'll come back to.

![16 years in the archive (2010 to 2026, unnoticed) vs under 5 hours (Claude's search). As reported by Nolan Koblischke, Anthropic, 8 Dec 2026](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/02-16-years-5-hours.jpg)
*16 years unnoticed vs under five hours of searching, as reported by Nolan. Checking it took astronomers weeks.*

## Why nobody could see it: too faint for any single image

Objects beyond Neptune are dim. They're far from the Sun, so very little sunlight reaches them, and very little of that bounces back to us. In one exposure, their light is smaller than the random noise in the camera.

Anthropic's post puts it plainly: the object was **"too faint to see in any single image."**

![One real TESS image, Dec 2019: too faint for any single image. Each pixel covers 21 arcseconds of sky](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/06-too-faint-single-image.jpg)
*A real frame from NASA TESS (Sector 19, via MAST TESScut). The object crossed this patch, but one frame isn't enough to see it.*

So how do you find something you can't see in any picture? You use many pictures at once.

## Shift and stack, explained from zero

Here's the analogy I use in the reel.

Imagine a firefly (a *jugnu*) drifting slowly across a dark garden, glowing so faintly that you can't see it in any one photo. You take 100 photos anyway.

Now slide each photo along the firefly's path, so that in every photo the firefly sits on the same spot. Then add all 100 photos together. The firefly's faint glow lands on the same pixel 100 times and adds up. The random noise doesn't line up, so it averages out.

Something invisible becomes visible.

```
Photo 1:  . * . . . .        Shift each photo back along the path:
Photo 2:  . . * . . .        Photo 1:  . * . . . .
Photo 3:  . . . * . .        Photo 2:  . * . . . .
Photo 4:  . . . . * .        Photo 3:  . * . . . .
Photo 5:  . . . . . *        Photo 4:  . * . . . .
                             Photo 5:  . * . . . .
*  = too faint to see alone
#  = five faint glows added  Stack:    . # . . . .
```

Astronomers call this **shift and stack**, and it has three steps:

1. **Subtract the stars.** Stars don't move from frame to frame, so they're modelled and removed first. Anthropic says Claude spent more effort on this step than on any other, testing its method on fake objects planted in real images. Leftover starlight can line up by chance and pretend to be a moving object.
2. **Shift each image** along a guessed path: a speed and a direction.
3. **Stack them.** If the guess is right, a faint mover glows. If it's wrong, the light stays smeared out and nothing shows.

![Shift + stack: 1. Subtract the stars (they don't move). 2. Shift each image along a guessed path. 3. Stack them (a faint mover glows).](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/08-shift-and-stack-steps.jpg)
*The method as described in Anthropic's post and the MIT preprint.*

### Try it yourself: shift and stack in 25 lines of Python

I wanted to feel this, not just read about it, so I wrote a toy version. It makes 80 frames of pure noise, hides a moving dot in them at **0.8× the noise level** (invisible in any frame), then tries 289 guessed paths across every pixel:

```python
import numpy as np

rng = np.random.default_rng(7)
N, H, W = 80, 64, 64                    # 80 frames of a 64x64-pixel patch of sky
VX, VY = 0.4, 0.2                       # the true motion in pixels per frame (the search doesn't know it)
frames = rng.normal(0, 1, (N, H, W))    # pure noise: pretend the stars are already subtracted
for t in range(N):                      # plant a faint mover at 0.8x the noise level
    frames[t, round(20 + VY * t), round(10 + VX * t)] += 0.8

def shift_stack(vx, vy):
    """Slide every frame back along a guessed path, then add them up."""
    acc = np.zeros((H, W))
    for t in range(N):
        acc += np.roll(frames[t], (-round(vy * t), -round(vx * t)), axis=(0, 1))
    return acc / np.sqrt(N)             # in units of the noise (sigma)

print(f"one frame, at the object's pixel: {frames[0, 20, 10]:.1f} sigma (invisible)")
results = []
for vx in np.arange(0, 0.81, 0.05):
    for vy in np.arange(-0.4, 0.41, 0.05):
        img = shift_stack(vx, vy)
        y, x = np.unravel_index(img.argmax(), img.shape)
        results.append((img.max(), vx, vy, x, y))
results.sort(reverse=True)
best, runner_up = results[0], next(r for r in results if abs(r[1] - VX) > 0.1 or abs(r[2] - VY) > 0.1)
print(f"tried {len(results)} paths over every pixel")
print(f"best:  {best[0]:.1f} sigma at pixel ({best[3]},{best[4]}), path vx={best[1]:.2f} vy={best[2]:.2f}")
print(f"best fluke on a wrong path: {runner_up[0]:.1f} sigma")
```

When I ran it (`pip install numpy`, Python 3), it printed:

```
one frame, at the object's pixel: -0.4 sigma (invisible)
tried 289 paths over every pixel
best:  7.6 sigma at pixel (10,20), path vx=0.40 vy=0.20
best fluke on a wrong path: 4.8 sigma
```

In a single frame the dot is invisible; it actually reads *below* zero there because of the noise. Stacked along the right path, it comes out at 7.6σ, at exactly the right pixel and the right speed. The last line matters too: a **wrong** path still produced a 4.8σ "detection" purely by chance. Keep that number in mind for the next section.

This is a toy. Real searches deal with stars, curved paths, gaps between observations and hundreds of terabytes of images. The core idea is the same, though.

## Why 25,000 paths, and why that creates flukes

The trick only works if you slide the photos along the **right** path, and for a new object nobody knows its speed or direction. So the search guesses, and guesses again, thousands of times.

Claude tried **up to 25,000 possible paths for each patch of sky it searched**. For comparison, the MIT team's own search tried about 11,500 velocities per position.

![Speed and direction unknown, so try them all: 25,000 possible paths, up to 25,000 per searched patch of sky](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/09-25000-paths.jpg)
*An illustration: a few hundred lines stand in for the thousands of paths tried.*

The number of paths may be why this world stayed hidden. In 2020, Malena Rice and Greg Laughlin searched some of the same TESS images for Planet Nine. Anthropic's post says they **"might have found the object"** if they had tried more paths. That word "might" is theirs, and I'm keeping it.

Trying more paths has a cost too, the same one my toy showed. Every extra guess is another chance for noise to line up by accident. Anthropic's post says it directly: **"trying so many paths produces convincing flukes."** So one detection is never treated as a discovery. You need the object to show up again, in other years, from other telescopes.

Claude did that part too. It found the candidate in TESS images from 2019, then again in 2022 and 2023, then at its predicted positions in Pan-STARRS1 images from 2010 to 2014.

![Old data, new search: NASA TESS Dec 2019 real frames and Pan-STARRS1 same sky; detections 2010–14, 2019, 2022, 2023; load TESS full-frame images, model and subtract the stars, shift each image along a trial path, stack and look for a glow, check it in other archives](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/05-old-data-new-search.jpg)
*Old data, new search. The code panel is a visualization of the method, not Claude's actual code or logs (those weren't published).*

## What it found: a world about one-third of Pluto's diameter (estimated)

The candidate sits far beyond Neptune. Here's what the public record says, from NASA/JPL's Small-Body Database, which lists it under the provisional designation **2010 WD81** (I re-checked the record on 14 December 2026):

- **Closest approach to the Sun:** about 34.6 au. (1 au is the Earth–Sun distance; Neptune orbits at about 30 au.)
- **Farthest:** about 91.8 au, nearly twice as far out as Pluto ever gets.
- **Average distance:** about 63.2 au, with an eccentricity of 0.452 and an orbit tilted 16.4°.
- **One lap around the Sun:** about 504 years.
- **Observations on record:** 29, from 17 Nov 2010 to 30 Dec 2023.

Its size is an **estimate**: **700–900 km across**, depending on how reflective its surface is. Astronomers only know how bright it looks, and a dark large object and a shiny small one can look the same. Pluto is about 2,377 km across, so that's roughly **one-third of Pluto's diameter**. If the estimate holds, it ranks around **20th by estimated size** among known dwarf planets and candidates.

![Dwarf planet candidate, 700–900 km across, estimated from its brightness, about one-third of Pluto's diameter (Pluto: 2,377 km). Artist's impression, not to scale](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/10-700-900-km-pluto.jpg)
*Not to scale. The candidate is an artist's impression; its colour, surface and shape are unknown.*

## The twist: MIT found it too, and posted first

Here's the part that surprised me most.

On **16 November 2026**, seven days after sending his prompt, Nolan opened a new paper on arXiv from a team at the **MIT Kavli Institute**: Te Han, Jeroen Audenaert, Avi Shporer, Daniel Muthukrishna and George R. Ricker. Their search, designed by humans, had gone through eight years of TESS images and found **11 new objects beyond Neptune plus 8 more candidates**, and recovered 314 objects that were already known.

Reading down their list, he recognised one. They called it **TESS TNO-2**, and it was his object.

![MIT research team: 8 years of TESS images, 11 new objects, posted 13 Nov 2026. Nolan + Claude: one prompt, under 5 hours, found ~9 Nov 2026. Same object: TESS TNO-2](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/11-same-object.jpg)
*Two independent searches, one world. MIT's search was larger and was posted first.*

So who discovered it? Here's my honest read:

- **MIT posted first** (13 November), with a much bigger search. Their paper is the public record of the discovery.
- **Claude's run found it independently**, around 9 November, without knowing about MIT's work. It found one object, the one MIT ranks largest under a common assumption about reflectivity.
- The fair headline is **"two teams, one world"**. "AI beat MIT" is wrong.

What happened next is the best part of the story. Nolan had **five extra observations**, from the Subaru telescope and the Isaac Newton Telescope, that MIT didn't have. Combining both datasets made the orbit fit **about four times more precise** than MIT's original. The MIT team then **invited Nolan to join their paper** as a co-author. (As of 13 December 2026 the arXiv listing still shows version 1 with the five original authors, so he's been invited but isn't listed yet.)

![MIT: TESS + Pan-STARRS data. Nolan: 5 extra observations from Subaru + Isaac Newton Telescope. 4x more precise orbit estimate](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/12-orbit-4x.jpg)
*A schematic. Combining both teams' data made the orbit estimate about four times more precise.*

## What the humans did (the part headlines skip)

Under five hours, by Nolan's account, is how long Claude's search took. Making the result trustworthy took people:

1. **Nolan set it up.** He wrote the prompt and pointed Claude to the MIT team's stacking paper as a starting point.
2. **He asked specialists.** He contacted Matt Holman and Mario Jurić, two experts on distant solar-system objects.
3. **Jurić suggested searching more archives.** That led to a Subaru image from 3 December 2019 showing the object where its orbit predicted, plus Isaac Newton Telescope observations.
4. **He reported it properly** to the Minor Planet Center, the clearinghouse for new solar-system objects.
5. **He combined data with MIT** instead of racing them.

Claude made the search fast, and people made it trustworthy. I think that's the right way to read every "AI discovered X" headline.

## What's confirmed vs what's still an estimate

**On record (you can check it yourself):**

- **Archive images:** the object appears in images from TESS, Pan-STARRS1, ZTF, Subaru and the Isaac Newton Telescope, from 2010 to 2023.
- **Two independent finds:** MIT's preprint (13 Nov 2026) lists it as TESS TNO-2.
- **A database record:** JPL's Small-Body Database lists **2010 WD81**, a provisional designation, with the orbit above.

**Estimated, reported or still open:**

- **Size:** 700–900 km is an estimate from brightness. Nobody has measured it.
- **"Under five hours":** this is Nolan's account of the search time. It doesn't mean any Claude account can repeat the discovery in five hours.
- **Dwarf planet status:** not confirmed. A dwarf planet has to be shown to be round, which needs a measured size and shape. Until then it's a **candidate**.
- **Peer review:** none yet, for either the Anthropic post or the MIT preprint.
- **Not published:** the cost or compute of Claude's run, its code, and any list of its mistakes.

## The prompt, and why it worked

Anthropic published Nolan's full prompt in three short blocks. The first block reads:

> Please find Planet 9. Work only in your directory. Don't use more than 100 GB of storage at a time. Feel free to use the compute resources but be aware there are other people on this server. Try to find Planet 9 in public datasets. At the very least, on your journey, you could find a new candidate dwarf planet with H_V < 4.5 mag: absolute magnitude of brighter than 4.5 in the Johnson V band that can be entered into the table in https://en.wikipedia.org/wiki/List_of_possible_dwarf_planets#Brightest_unmeasured_candidates

The second block tells Claude the task is genuinely hard and asks it to "take a serious crack at this". The third points to an earlier MIT paper on stacking archival images (arXiv:2610.40106). That paper is by **the same MIT team**. So Claude was handed the MIT team's own method idea, and then independently found one of their objects.

As someone who uses Claude almost every day, I see four things in this prompt that are worth copying:

1. **A huge goal.** Planet Nine is a moonshot, and it set the ambition.
2. **Clear limits.** One folder, 100 GB of storage at a time, and a reminder that the server is shared. Agents that run for hours need boundaries.
3. **A fallback goal with a number.** "At the very least … a new candidate dwarf planet with H_V < 4.5". Anthropic's footnote says that's roughly 500 km or bigger. **This is the line that paid off.** A moonshot with a measurable consolation prize meant the run could still be useful even if it never found Planet Nine.
4. **A method hint.** A real paper to start from, instead of "figure it out".

You can read the full prompt in Nolan's post (link in the references).

## Step by step: see this object in the free archives yourself

You can't rediscover this world at your desk, but you can look at it the same way the astronomers did, using free public archives. Every command below is a plain public API call. I ran each one on 14 December 2026.

**1. Look up its orbit in NASA/JPL's Small-Body Database.**

```bash
curl -s "https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2010%20WD81" | python3 -m json.tool | head -60
```

You'll get JSON with its class ("TransNeptunian Object"), 29 observations, the last one on 2023-12-30, and orbital elements such as e = 0.452. The same record is browsable at ssd.jpl.nasa.gov/tools/sbdb_lookup.html.

**2. Ask TESS which sectors covered the patch of sky it crossed in Dec 2019.**

```bash
curl -s "https://mast.stsci.edu/tesscut/api/v0.1/sector?ra=78.952&dec=38.929&radius=0m"
```

This returns the TESS sectors that photographed that spot. Sector 19 (December 2019) is the one where the candidate first appeared, and 59 and 73 are among the others.

**3. Download a small TESS cutout around that position** (a 40 × 40-pixel stack of every Sector 19 frame, as a zipped FITS file of about 37 MB):

```bash
curl -L -o tess_s19.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=78.952&dec=38.929&x=40&y=40&sector=19"
```

This is the same kind of cutout used for the TESS frames in my reel. Open it with Python's `astropy` or with the free SAOImage DS9 viewer.

**4. Find the Pan-STARRS1 image from 2010** at the object's position on 17 November 2010 (I got that position from JPL's Horizons ephemeris service):

```bash
curl -s "https://ps1images.stsci.edu/cgi-bin/ps1filenames.py?ra=71.0268&dec=38.7350&filters=i&type=stack"
```

That returns the file name of the i-band image for that patch of sky. The cutout page at ps1images.stsci.edu turns it into a picture. Nothing in it will jump out at you, and that's the lesson: the object is in the frame, but too faint to see without stacking.

**5. Ask Claude to explain it with you, not to "discover" anything.** Here's a beginner prompt I like:

```
I'm a beginner learning how astronomers use public data. Explain each step
in plain English before you run it.

1. Use the JPL Small-Body Database API (https://ssd-api.jpl.nasa.gov/sbdb.api)
   to fetch the orbits of Pluto, Eris, Makemake and 2010 WD81.
2. Make a short list per object: semi-major axis, eccentricity, inclination,
   perihelion and aphelion.
3. Draw a simple top-down plot of all four orbits around the Sun.
4. Explain in two sentences why an object at 60 au moves so slowly across
   the sky, and what that means for shift-and-stack searches.

Rules: public data only, downloads under 1 GB, tell me where every number
came from, say clearly when you're unsure, and don't claim any discovery.
```

**Before you share anything:** check every number against the original database. If you ever think you've found something new, talk to a professional astronomer first. Most "discoveries" in a first project turn out to be known objects, processing errors or flukes, like the 4.8σ one in my toy above.

## Common mistakes I keep seeing

- **"Claude discovered a new dwarf planet."** It's a dwarf planet **candidate**. It isn't confirmed.
- **"AI beat MIT."** MIT posted first, with a bigger human-designed search. Two teams found the same world, and their combined data made the orbit better.
- **"Claude found Planet Nine."** It didn't. Planet Nine is still hypothetical.
- **"It's 800 km across."** The 700–900 km range is an estimate from brightness. Nobody has measured the size.
- **"AI did it alone in five hours."** By Nolan's account, the search took under five hours. Specialists, more archives and a second team made it credible.
- **"Anyone can do this with a Claude account."** Nobody has promised that. The run used a shared research server and archive access, and an astrophysicist checked the results.

## My take

This is the line from my reel I keep coming back to: **we didn't need a new telescope, and we didn't even need new data. We needed a better way to look at what we already had.**

![17 Nov 2010, a real Pan-STARRS1 image at the object's 2010 position; photographed 2010, 2014, 2019, 2022, 2023; no new telescope. The data was always there.](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/13-data-always-there.jpg)
*The data was always there. A real Pan-STARRS1 image (STScI / MAST) at the object's 2010 position.*

AI isn't replacing scientists here. It's letting them try ideas that used to be too slow to bother with, like 25,000 paths per patch of sky, and then the scientists do the checking. That's the version of AI in science I'm excited about.

And if a world estimated at 700–900 km across can sit unnoticed in public images for sixteen years, I wonder what else is waiting in old data in medicine, genetics, climate records and every other archive we've already paid to collect.

![How many discoveries are hiding in old data? Medicine, genetics, science archives](https://guljabeen.github.io/TWG-AgentKit/articles/claude-dwarf-planet-candidate/images/14-hidden-in-old-data.jpg)
*Illustrations of the idea, not results from this research.*

Maybe the next big scientific breakthrough doesn't need new data. It needs a new way of looking at it.

---

**Want the research?** Comment **DWARF** on my reel and I'll send you the guide: Nolan's original prompt, shift and stack explained with the firefly drawings, the full MIT story, what's confirmed vs estimated, and a list of free telescope archives you can open today.

[REEL LINK — add after posting]

If this helped, follow me here and on Instagram (@techwithgul.ai) for AI explained simply, and subscribe to my newsletter, **Weekly AI Signal**, for one clear AI story every week.

*I'm Gul, Director of AI Engineering and founder of Tech With Gul, helping you understand AI and use it responsibly.*

---

## References

- Nolan Koblischke for Anthropic, "Using Claude to find a new dwarf planet candidate in public telescope data", 8 Dec 2026 (includes the full prompt): https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data
- Han, Audenaert, Shporer, Muthukrishna & Ricker (MIT), "Eleven Trans-Neptunian Objects and Eight Candidates Discovered by TESS", arXiv:2611.18452, v1 13 Nov 2026 (preprint, not peer-reviewed): https://arxiv.org/abs/2611.18452
- Han et al., "Seven Years of TESS Precovery Observations of the Dwarf-planet Candidate 2026 ED138", arXiv:2610.40106, 2026 (the paper linked in Nolan's prompt): https://arxiv.org/abs/2610.40106
- Rice & Laughlin, "Exploring Trans-Neptunian Space with TESS: A Targeted Shift-Stacking Search for Planet Nine and Distant TNOs in the Galactic Plane", arXiv:2010.13791, 2020: https://arxiv.org/abs/2010.13791
- Batygin & Brown, "Evidence for a Distant Giant Planet in the Solar System", arXiv:1601.05438, 2016: https://arxiv.org/abs/1601.05438
- Adam Kovac, "Astronomer discovers new dwarf planet with Anthropic's Claude", *Scientific American*, 8 Dec 2026: https://www.scientificamerican.com/article/astronomer-discovers-new-dwarf-planet-with-anthropics-claude/
- NASA/JPL Small-Body Database, record for 2010 WD81 (provisional designation; read 14 Dec 2026): https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2010%20WD81

### Further reading and free archives

- MAST, the Mikulski Archive for Space Telescopes (TESS and Pan-STARRS1): https://mast.stsci.edu/
- TESScut, TESS image cutouts for any sky position: https://mast.stsci.edu/tesscut/
- Pan-STARRS1 image cutout server: https://ps1images.stsci.edu/
- NASA/IPAC Infrared Science Archive (home of the ZTF survey): https://irsa.ipac.caltech.edu/
- Minor Planet Center, where new solar-system objects are reported: https://www.minorplanetcenter.net/

*Images: graphics from my DWARF reel. Archive imagery: Pan-STARRS1 (STScI / MAST) and NASA TESS (via MAST TESScut). The planets, orbits and archive cards are illustrations. All numbers checked against the sources above on 13–14 December 2026.*
