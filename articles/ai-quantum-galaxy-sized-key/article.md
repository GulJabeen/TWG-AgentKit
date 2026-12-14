# 4 Maths Papers, 1 Galaxy-Sized Key: What AI Really Found in Post-Quantum Encryption

## Headline options

1. Did Claude Just Break Quantum-Proof Encryption? The Galaxy-Sized Key, Explained
2. Claude Found a Way to Open the New Lock. The Key Is the Size of a Galaxy.
3. **4 Maths Papers, 1 Galaxy-Sized Key: What AI Really Found in Post-Quantum Encryption**
4. "Encryption Is Broken" Is Wrong. Here's What Actually Happened (and Why It Still Matters)
5. Harvest Now, Decrypt Later: Why AI Just Sped Up the Race to Post-Quantum Encryption

**Chosen headline:** 4 Maths Papers, 1 Galaxy-Sized Key: What AI Really Found in Post-Quantum Encryption
**Tags:** Artificial Intelligence · Cybersecurity · Quantum Computing · Cryptography · Claude
**Subtitle:** An unreleased Claude model found a theoretical attack on the maths behind the new post-quantum encryption standard. But the attack would need a quantum computer with billions of logical qubits. Here's what actually happened, what didn't, and a two-minute check to see if your browser is already post-quantum.

![Cover: the QUANTUM reel cover, a galaxy-sized key next to Gul](https://guljabeen.github.io/TWG-AgentKit/articles/ai-quantum-galaxy-sized-key/images/00-cover.jpg)
*From my QUANTUM reel. The galaxy-sized key is a metaphor for computing resources, not a measurement.*

Your private data is encrypted today. But what guarantees that nobody will be able to read it ten years from now?

At the start of December, headlines answered that question with panic: AI had found a crack in quantum-proof encryption. One even claimed Claude had "defeated" two of the new encryption standards (Anthropic claimed no such thing).

I use Claude almost every day, so this one hit close. Every quote below is checked word for word against the primary sources: Anthropic's README and post, the experts' write-ups, the joint statement and Cloudflare's two posts. The real story is stranger and more interesting than the headline, and it doesn't end with "your passwords are broken".

**The short version:** Claude found a way to open the new lock on paper, but the key is the size of a galaxy. Deployed post-quantum encryption has **not** been practically broken, and nothing was hacked. Still, the experts' advice after a crack in post-quantum encryption was to move to post-quantum encryption *faster*. Here's why.

*General information, not security advice. For your own systems, ask your IT or security team.*

---

## TL;DR: the version you can tell a friend

- **The fear:** "harvest now, decrypt later". Someone can record your encrypted traffic today and wait for a quantum computer that can open it. So the world started moving to **post-quantum encryption**, new maths designed to withstand quantum computers.
- **30 November 2026:** Anthropic published four maths papers. An unreleased Claude model found a **theoretical** quantum attack on the lattice maths behind the new standard (**ML-KEM**).
- **The catch:** the attack needs **at least billions of logical qubits**. Today's quantum computers have **thousands** of qubits. At real key sizes it's *slower* than attacks we already knew. The paper's own title calls it **"galactic"**.
- **5 December 2026:** OpenAI and Anthropic said researchers at both labs, while testing unreleased models, had **separately** found weaknesses in some of the cryptography that protects the internet. Those aren't in the new post-quantum standards, aren't linked to the papers, and "aren't an immediate threat to the public". The methods aren't being published.
- **The reaction:** Cloudflare moved its "fully post-quantum" target from **2029 to 2027**. AI didn't break encryption, but it changed the speed of the maths around it.

---

## The fear that started it: harvest now, decrypt later

Most of the internet's key exchange today, the step where your phone and your bank agree on a secret key, uses maths called **RSA** and **elliptic curves**. Ordinary computers can't break them. A big enough quantum computer could, using a method known since 1994.

That machine doesn't exist yet. So why worry now?

Because data can wait. Cloudflare puts it in one sentence:

> "Someone can record encrypted traffic today and store it until they find a way to break it, so traffic that has to stay private for years needs post-quantum encryption now."

![Harvest now, decrypt later: encrypted messages between you and your bank are recorded into an archive; years pass, the archive stays locked, until a future quantum computer](https://guljabeen.github.io/TWG-AgentKit/articles/ai-quantum-galaxy-sized-key/images/01-harvest-now-decrypt-later.jpg)
*Harvest now, decrypt later. A concept illustration; no real interception is shown.*

Think of your medical records, a company's contracts, or a family's private messages. If they need to stay secret for twenty years, today's encryption isn't good enough, even if no quantum computer exists today.

## The new lock: post-quantum cryptography

So scientists designed new encryption built to withstand quantum computers. It's called **post-quantum cryptography**.

- The new standard for key exchange is **ML-KEM** (it grew out of an earlier design called Kyber). Its partner for digital signatures is **ML-DSA**.
- Both are built on **lattices**. Picture a grid of points, not in two or three dimensions but in hundreds. The puzzle is like solving a big set of equations where every answer has a small, deliberate error mixed in. Easy to create, extremely hard to undo.
- **It runs on ordinary computers.** You don't need a quantum computer to *use* it. Your phone and laptop probably already do.

It's spreading fast. Cloudflare reported that **73% of human traffic to Cloudflare** was post-quantum encrypted as of 1 December 2026. That's Cloudflare's own network, not the whole internet.

![Today's locks: RSA and elliptic curves, which a big enough future quantum computer could break. The new lock: ML-KEM, lattice maths, designed to resist known quantum attacks. Post-quantum cryptography: 73% of human traffic to Cloudflare is post-quantum encrypted](https://guljabeen.github.io/TWG-AgentKit/articles/ai-quantum-galaxy-sized-key/images/02-todays-locks-new-lock.jpg)
*Today's locks vs the new lock. The 73% is Cloudflare's own network (1 Dec 2026), not the whole internet.*

## Then AI arrived before the quantum computers did

Everyone was watching quantum hardware. The surprise came from AI.

On **30 November 2026**, Anthropic put four theoretical maths papers on GitHub, together with a machine-checked version of the proofs. The README says it plainly:

> "The results were discovered by an internal research Claude model. The formalization was written by AI models."

No human author is named anywhere; the byline is "Anthropic". The four papers are long (283, 114, 95 and 49 pages). The one that made headlines is the first: *"Galactic quasi-polynomial quantum algorithms for integral and module lattices."*

In plain words: it describes a **quantum** method that, in theory, attacks the kind of lattice maths underneath ML-KEM and ML-DSA faster than any method known before. But it only gets faster when the numbers become astronomically large.

![30 November 2026: 4 mathematical research papers. "The results were discovered by an internal research Claude model." A theoretical attack on the new lock's maths](https://guljabeen.github.io/TWG-AgentKit/articles/ai-quantum-galaxy-sized-key/images/03-four-papers-theoretical-attack.jpg)
*The four papers, quoted from Anthropic's README on GitHub. An unreleased model, not a product you can use.*

## The lock, and the galaxy-sized key

Here's the analogy from my reel.

Imagine scientists built an extremely secure lock. Claude found a mathematical way to open it. On paper.

![An extremely secure lock. Claude's maths: a way to open it, on paper](https://guljabeen.github.io/TWG-AgentKit/articles/ai-quantum-galaxy-sized-key/images/04-secure-lock-key.jpg)
*The lock is the new standard's maths. The key exists only on paper.*

But how big is the key? **The size of a galaxy.**

That's a metaphor, but not a made-up one. It comes from the paper's own title word, **"galactic"**. In computer science, a galactic algorithm is one that's only fast on inputs so huge they never occur in real life. Cloudflare's version: running it on the key sizes actually in use "would require more resources than are available in our galaxy."

![The galaxy-sized key: visual metaphor for computational resources, not a literal measurement](https://guljabeen.github.io/TWG-AgentKit/articles/ai-quantum-galaxy-sized-key/images/05-galaxy-sized-key.jpg)
*A visual metaphor for computing resources, not a literal measurement.*

### Why it can't run today: billions vs thousands

Cloudflare's write-up gives the numbers. The attack needs **"at least billions of logical quantum bits (qubits) for a straightforward implementation."** Today's quantum computers have **"of the order of thousands of qubits."**

Those two numbers aren't even in the same unit, and the difference makes the gap bigger, not smaller:

- **A physical qubit** is the actual piece of hardware on the chip. Physical qubits are noisy and make errors. Today's machines are counted in these.
- **A logical qubit** is a reliable qubit built by combining *many* physical qubits with error correction.

So "billions of logical qubits" means far more than billions of physical ones. It isn't a case of a bit more hardware; the gap is many orders of magnitude.

![Why it can't run today: billions of logical qubits needed vs thousands of physical qubits today, on a log scale. Not the same unit: one error-corrected logical qubit is built from many physical qubits, so the real gap is even bigger](https://guljabeen.github.io/TWG-AgentKit/articles/ai-quantum-galaxy-sized-key/images/06-billions-vs-thousands.jpg)
*Each step on the scale is ×10. Numbers from Cloudflare's "Post-quantum cryptography is still safe" (1 Dec 2026).*

### And even then, it's slower

At the key sizes we actually use, the new attack isn't just impractical. It's *worse* than the old ways:

- Cloudflare: attacking ML-KEM or ML-DSA with it "would be orders of magnitude slower than with the best known classical (non-quantum) attacks."
- Anthropic: "For real-world key sizes, the method is still dramatically slower than the methods that already exist. We tested whether it could be extended to pose a practical threat to widely-deployed security schemes—it could not."
- And no new classical attack either: the Cryptography Incident Review Group (CIRG), 21 cryptographers writing in a personal capacity, found "no improvement in classical (non-quantum) attacks on any mainstream lattice cryptosystems."

![Theoretical attack ≠ practical break. Deployed systems: still locked. "For real-world key sizes, the method is still dramatically slower than the methods that already exist." Anthropic, 30 Nov 2026](https://guljabeen.github.io/TWG-AgentKit/articles/ai-quantum-galaxy-sized-key/images/07-theoretical-not-practical.jpg)
*Theoretical attack ≠ practical break. Quoted from Anthropic's post on X, 30 Nov 2026.*

So, practically, the new encryption hasn't been broken.

## Three words the headlines mixed up

This is the part to remember the next time you see "AI cracks encryption":

1. **A theoretical improvement** means that on paper, a method gets faster as the problem gets bigger. ✅ This is what the paper shows.
2. **A practical attack** is a method that can actually be run against keys in use today, on machines that exist. ❌ Not this. Anthropic tested it and says it "could not" be made practical.
3. **A breach** means someone's real data was read or stolen. ❌ Not this either. Cloudflare: "This research is purely theoretical, and does not impact the security of deployed cryptosystems."

It still matters, though. Anthropic itself says the results "lower our long-term confidence in structured lattices", and the quantum computing theorist Scott Aaronson called it "a major development in cryptanalysis, but not an imminent danger to current encryption." Both sentences are true at once.

## The twist: five days later

On **5 December 2026**, OpenAI and Anthropic published a joint statement, and the story changed shape:

> "In recent months, while testing unreleased models, researchers at OpenAI and Anthropic separately found weaknesses in some of the cryptography that protects the internet. The weaknesses are in the underlying mathematics and have always existed."

What the statement confirms:

- **Not the new standards.** The findings "do not affect [the] post-quantum standards and they aren't an immediate threat to the public." The new standards "rely on different math principles that do not share the same weaknesses."
- **Not the papers.** The weaknesses are "unrelated to Anthropic's recent papers on lattice cryptography." These are two separate things.
- **Both companies are moving faster.** They're bringing their own migration forward to "the first half of 2027", and adding safeguards so their models don't help "develop new attacks on widely used cryptography."

What it doesn't say:

- **Which cryptography is affected.** It isn't named, so anyone online who claims to know is guessing.
- **How it was found.** "We have restricted access to these findings, tightened security around our most capable models, and are not publishing our methods or exact discovery timelines."

![What the joint statement says: found while testing unreleased models; not in the new standards and no immediate threat, they say; methods withheld. Separate research, unrelated to Anthropic's recent papers on lattice cryptography](https://guljabeen.github.io/TWG-AgentKit/articles/ai-quantum-galaxy-sized-key/images/08-joint-statement.jpg)
*The 5 December joint statement, quoted. It's a separate announcement from the 30 November papers.*

One more detail worth knowing: the statement says *researchers* found these weaknesses *while testing* unreleased models. That's a little more careful than "the AI found them".

## Why Cloudflare sped up anyway

If nothing is practically broken, why move faster? Cloudflare answered that on 3 December, when it moved its "fully post-quantum" target from **2029 to 2027**:

> "When we started upgrading to post-quantum cryptography in 2016, the reason was quantum computers. AI-accelerated research has given us a second reason, and a reason to move faster."

It cites more than one reason for the change, so this wasn't only about Anthropic's papers. But the sentence captures the whole story: the threat didn't arrive, but the *pace* of the maths did.

![Cloudflare post-quantum migration accelerated: fully post-quantum moved from 2029 to 2027. "AI-accelerated research has given us a second reason, and a reason to move faster."](https://guljabeen.github.io/TWG-AgentKit/articles/ai-quantum-galaxy-sized-key/images/09-cloudflare-2027.jpg)
*Cloudflare, "Project Quantum Leap", 3 Dec 2026. One of its reasons, in its own words.*

## What this story actually teaches

We were waiting for quantum computers to become powerful. AI changed the speed of mathematical research before that happened.

Aaronson put it in one line: "we now live in an unprecedented time where decades of mathematical research happen in weeks." That's his observation, not a measured speed-up, but it explains why cryptographers are paying attention to a result they all agree is impractical.

![Waiting for big quantum computers: hardware still of the order of thousands of qubits. AI-assisted mathematics: AI explores the maths, humans verify it. "...we now live in an unprecedented time where decades of mathematical research happen in weeks." Scott Aaronson, 30 Nov 2026](https://guljabeen.github.io/TWG-AgentKit/articles/ai-quantum-galaxy-sized-key/images/10-ai-assisted-maths.jpg)
*Hardware is moving slowly; the maths is moving fast. Aaronson's line is an observation, not a measured speed-up.*

Today the key is the size of a galaxy. How small could future research make it? Nobody knows. Aaronson's own warning is that "astronomical constants can be and often are astronomically improved." But nobody can promise that this one will shrink, either.

![Today: galaxy-sized. Tomorrow: ? The attack is theoretical. The speed of research is real.](https://guljabeen.github.io/TWG-AgentKit/articles/ai-quantum-galaxy-sized-key/images/11-today-galaxy-tomorrow.jpg)
*Nobody knows how small the key gets, or whether it will.*

That's my takeaway. AI isn't only speeding up technology; it's also raising the urgency of protecting it.

## Step by step: is your browser already post-quantum? (2 minutes)

Everything below only *looks* at your own connection. Nothing changes your settings. These checks were run on 14 December 2026.

**1. Update your browser.** Post-quantum key exchange is on by default in recent versions, per Cloudflare's support list:

- **Chrome and Edge:** version 131 or newer
- **Firefox:** 132 or newer on desktop, 145 or newer on Android
- **Safari:** 26 or newer (iOS 26 and macOS Tahoe 26)
- **Brave:** 1.73.86 or newer · **Opera:** 116 or newer

In Chrome, open the ⋮ menu → Help → About Google Chrome. For most people, updating is the whole fix.

**2. Open Cloudflare's test page.** Visit **pq.cloudflareresearch.com** in the browser you want to test. It checks your connection and lists the post-quantum key agreements Cloudflare supports. `X25519MLKEM768` is the one marked "recommended". It works on phones too.

**3. Look at any website yourself (desktop Chrome).**

1. Open the site you care about: your email, your bank, your company's site.
2. Open DevTools with **F12** (Mac: **Cmd + Option + I**).
3. Open the Command menu with **Ctrl + Shift + P** (Mac: **Cmd + Shift + P**), type **privacy**, and choose **Show privacy and security**. (Older versions call this tab **Security**.)
4. Reload the page, then click the site's address in the **Security** section.
5. Under **Connection**, find the key exchange (labels vary by Chrome version).

What you might see:

- **`X25519MLKEM768`:** a post-quantum *hybrid*, an old lock (X25519, elliptic curves) and the new lock (ML-KEM) together. An attacker would have to break both.
- **`X25519` or `P-256` on its own:** classical only. It's safe against today's computers, but not yet on the new lock.
- **TLS 1.2:** classical only, because post-quantum key exchange needs TLS 1.3.

**4. For developers: check a site from the terminal.** This needs OpenSSL 3.5 or newer (the built-in `openssl` on a Mac is LibreSSL and won't work; `brew install openssl@3` does). It makes a normal connection, the same one a browser makes:

```bash
openssl s_client -connect cloudflare.com:443 -servername cloudflare.com \
  -groups X25519MLKEM768:X25519:P-256 -brief </dev/null
```

Look for this line in the output:

```
Negotiated TLS1.3 group: X25519MLKEM768
```

When checked on 14 December 2026, cloudflare.com, google.com and wikipedia.org all answered `X25519MLKEM768`. Swap in your own domain to check your site.

**Before you read too much into it:**

- **It's one connection only:** your browser to that site, right now. Another device or network can give a different answer.
- **Not seeing ML-KEM doesn't mean you've been hacked.** It means that connection uses classical key exchange, which is still safe against today's computers. For your bank or a work site, a fair question for their support team is: "Do you have a post-quantum migration plan?"
- **A hybrid key exchange isn't everything.** It protects the key exchange; the certificate that proves who the website is still uses classical maths. Cloudflare says the same about its own traffic.

## A checklist: what to do (and not do)

**If you're an individual:**

- Keep your browser, phone and apps updated. That's how post-quantum key exchange reaches you.
- You don't need a "quantum-proof" app, VPN or plugin because of this story. If someone in your DMs is selling one, ignore them.
- Before you share an "encryption is broken" post, check whether it's describing a theoretical improvement, a practical attack or a breach.

**If you run a team, a website or a company:**

- Keep moving to post-quantum, and use **hybrid** setups. Anthropic: "We recommend continuing the transition to post-quantum cryptography, using hybrid setups and agile systems that can be switched quickly if flaws are found in any given method."
- Build **agile** systems where one algorithm can be swapped quickly. CIRG recommends the same.
- Put data that must stay secret for years first, because of harvest-now-decrypt-later.
- Make sure TLS 1.3 is on, and talk to your security team before changing anything in production.

## Common mistakes I keep seeing

- **"Claude broke the internet."** It didn't. The attack is theoretical, and at real key sizes it's slower than existing attacks.
- **"Post-quantum encryption has been cracked."** It hasn't been practically broken. Every primary source says so: Anthropic, CIRG, Cloudflare and the joint statement.
- **"The 5 December weaknesses are the same as the papers."** They're separate, the statement says so, and they're not in the new post-quantum standards.
- **"Billions of qubits isn't that far off."** They're billions of *logical* qubits, each built from many physical ones, against today's thousands of physical qubits.
- **"It's only theory, so ignore it."** Cryptographers aren't ignoring it. Big numbers can shrink, and the pace of AI-assisted research is the real news.
- **"We know which cryptography the labs found weaknesses in."** Nobody outside the labs does; it hasn't been disclosed.

## What we know vs what we don't

**What we know:**

- **The papers:** Anthropic published four lattice maths papers on 30 Nov 2026, and an internal Claude model found the results.
- **What paper 1 is:** a *theoretical* quantum attack on the maths under ML-KEM and ML-DSA. It needs at least billions of logical qubits, and at deployed key sizes it's slower than attacks that already existed.
- **No breach:** no deployed system was broken and no data was stolen.
- **The joint statement:** on 5 Dec, OpenAI and Anthropic said researchers at both labs, while testing unreleased models, separately found weaknesses in some internet cryptography, unrelated to the papers and not in the new post-quantum standards.
- **Cloudflare:** moved its target from 2029 to 2027; 73% of human traffic to Cloudflare was post-quantum encrypted on 1 Dec.

**What we don't know:**

- **Who the human researchers are.** None are named.
- **Whether the "galactic" cost can be brought down,** and how fast.
- **When, or if,** a quantum computer that size will exist.
- **Which cryptography** the 5 December findings affect, and how they were found.
- **The post-quantum share of the internet as a whole.**

---

**Want the complete research?** Comment **QUANTUM** on my reel and I'll send you the guide: the whole story in plain words, the four papers explained, physical vs logical qubits, and the two-minute browser check, step by step.

If this helped, follow me here and on Instagram (@techwithgul.ai) for AI explained simply, and subscribe to my newsletter, **Weekly AI Signal**, for one clear AI story every week.

*I'm Gul, Director of AI Engineering and founder of Tech With Gul, helping you understand AI and use it responsibly.*

*General information, not security advice. For your own systems, ask your IT or security team.*

---

## References

- Anthropic, four papers and README on GitHub, 30 Nov 2026: https://github.com/anthropics/formal-math/tree/main/lattices
- Anthropic on X, 30 Nov 2026: https://x.com/AnthropicAI/status/2127538548119339339
- CIRG, "Initial Assessment of Anthropic's Findings on Lattice Cryptography", 30 Nov 2026: https://cirg.org/statements/1/
- Cloudflare, "Post-quantum cryptography is still safe", 1 Dec 2026: https://blog.cloudflare.com/pq-is-still-safe/
- Cloudflare, "Project Quantum Leap: Cloudflare will be fully post-quantum in 2027", 3 Dec 2026: https://blog.cloudflare.com/project-quantum-leap/
- OpenAI and Anthropic, "Joint statement from OpenAI and Anthropic on recent advances in cryptography", 5 Dec 2026: https://openai.com/index/joint-statement-recent-advances-cryptography/
- Scott Aaronson, "Now It Can Be Told", *Shtetl-Optimized*, 30 Nov 2026: https://scottaaronson.blog/?p=10405

### Further reading and tools

- Cloudflare's post-quantum test page: https://pq.cloudflareresearch.com/
- Cloudflare docs, post-quantum support by browser: https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/
- Chrome DevTools, "Privacy and security panel": https://developer.chrome.com/docs/devtools/security
- NVIDIA, "What Is Quantum Error Correction?" (physical vs logical qubits): https://www.nvidia.com/en-us/glossary/quantum-error-correction/
- Vinod Vaikuntanathan (MIT) on X, 29 Nov 2026: https://x.com/Vinod_MIT/status/2127039884200468856
- Shafi Goldwasser, *Fortune*, 4 Dec 2026: https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/

*Images: graphics from my QUANTUM reel. The lock, key, galaxy and archive drawings are illustrations. All quotes checked against the sources above on 13 December 2026; the browser and terminal checks were run on 14 December 2026.*
