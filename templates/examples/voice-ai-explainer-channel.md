# Channel voice profile (EXAMPLE, fictional channel)

A filled-in example so you can see the level of detail that works. "Loop & Latch" is invented.
Copy the structure, not the content.

## The channel
- Channel name and promise: Loop & Latch. Practical robot learning for engineers who want to get a real arm doing a real task
- Niche and sub-niche: robotics / robot learning / Sim2Real
- Viewer you picture: software or ML engineer, 25-40, knows Python, has never shipped on hardware, wants a concrete path
- Formats: 10-15 minute build-and-explain videos, 45-second Shorts clipped from them
- Typical length and rhythm: one long video every two weeks, two Shorts a week

## How you sound on camera
- Three adjectives: calm, dry, precise
- Pace: medium, about 150 words per minute
- Language and spelling: US English
- Catchphrases, intros, sign-offs: no channel intro; sign-off is "that's the loop", with the next video on screen
- Humor: understated, mostly at the expense of my own failed experiments

## Never
- "Smash that like button", "what's up guys", "welcome back to the channel"
- Claims about results I did not measure; thumbnails that show things not in the video
- Sponsors in robotics hardware I haven't used

## Real material
- Story 1: a grasping policy that worked perfectly in sim and failed in 3 seconds on the real arm; fixed it by randomizing friction, mass, and latency; real success 31% to 82% over 200 trials
- Story 2: a benchmark that was secretly leaking test objects into training
- Story 3: building a pick-and-place demo on a $300 arm in a weekend
- Opinion 1: sim photorealism is overrated for manipulation
- Opinion 2: always report failure rates, not just the best demo
- Opinion 3: start with a cheap arm before buying a lab robot
- Numbers: 200-trial evaluations; 2 years on real robots; 14 videos so far
- Gear and disclosures: $300 desktop arm (bought, not sponsored), one sponsor (a cloud GPU provider) which I always disclose in the first line of the description and via the paid-promotion setting

## Videos you are proud of
Title: "My simulator was perfect. The robot still failed in 3 seconds"
Opening: "This arm dropped every single cup. In simulation, the same policy never dropped one. Here's the one setting that explained the gap, and what we changed to get from 31 percent to 82 percent on the real arm."

Title: "I checked a famous robot benchmark. 12% of it was leaked."
Opening: "I found a problem with this benchmark. It took me one afternoon and 50 hand-labeled objects. If you've reported numbers on it, you'll want to see this."
