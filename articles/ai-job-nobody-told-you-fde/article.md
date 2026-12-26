# The AI Job Nobody Told You About: Forward Deployed Engineer, and the 7 Free Courses I'd Start With

## Headline options

1. **The AI Job Nobody Told You About: Forward Deployed Engineer, and the 7 Free Courses I'd Start With**
2. AI Is Ending Jobs? Postings for This One Rose More Than 1,000%
3. Prompting Is Just One Skill: What Forward Deployed Engineers Actually Do, and What They're Paid
4. Powerful AI Models, Confused Businesses: The Job That Fills the Gap
5. Stop Asking What the Future Looks Like With AI. Build With It.

**Chosen headline:** The AI Job Nobody Told You About: Forward Deployed Engineer, and the 7 Free Courses I'd Start With
**Tags:** Artificial Intelligence · Career Advice · Software Engineering · AI Agents · Technology
**Subtitle:** Everyone says AI is ending jobs. Postings for this one rose more than 1,000%. What a Forward Deployed Engineer does, what it pays, and seven free courses to start.

![Gul holding a microphone beside the headline "The AI job nobody told you about", with "AI Careers 2027", "+1,000% job demand", "7 free courses", "Forward Deployed Engineer" and @techwithgul.ai](https://guljabeen.github.io/TWG-AgentKit/articles/ai-job-nobody-told-you-fde/images/01-cover.jpg)
*The +1,000% is the rise in job postings for the role, from Lightcast data reported by Fortune.*

Everyone keeps saying AI is ending jobs. But there's one AI job that's in serious demand right now, and anyone who's willing to learn its skills can go for it. It's called **Forward Deployed Engineer**, or FDE.

Job postings for FDEs rose more than 1,000% between January and August 2026, compared with the same months of 2025, according to Lightcast data reported by Fortune. Tech job postings overall grew 13%.

And yet, whenever I go to workshops, most people tell me the same thing: "I'm learning prompting." "I know how to write a good prompt."

I genuinely don't get it.

This article is the long version of my reel. It covers what you actually need to learn (more than prompting), what an FDE does, what companies pay, the seven free courses I shortlisted, and how to turn those courses into proof. Every company salary band here comes from that company's own job listing, re-checked on 25 and 26 December 2026. Listings change, so check before you rely on a number.

Watch for the reel on my Instagram, @techwithgul.ai:

https://www.instagram.com/techwithgul.ai/

---

## TL;DR

- **The job:** AI models are powerful, but many businesses don't know how to get results from them. An FDE closes that gap: works with the customer, understands the business, builds AI agents, integrates them into the existing systems, deploys them and measures the impact. Engineer, consultant and problem solver in one.
- **The demand:** postings up more than 1,000% against 13% for tech overall (FDE: January–August 2026 vs 2025; tech: year over year; Lightcast via Fortune). Landed's live tracker showed 2,577 open FDE roles at 1,074 companies on 25 December 2026, and 23% of them were remote.
- **The skills:** prompting is one of them. Agents, MCP, harness engineering, context engineering and building AI-native are the rest. Anthropic's own listing asks FDEs to deliver "MCP servers, sub-agents, and agent skills".
- **The pay, honestly:** Anthropic advertises $280,000–$320,000 base for its US FDE role, for people with 4+ years of experience. The median advertised FDE salary is more than $188,000. Fewer than a quarter of roles are remote.
- **The path:** seven free courses on Claude Academy, then real projects you deploy and put on GitHub.

---

## Prompting is just one skill

In the reel I said prompt engineering is "kind of dead". The footnote: Anthropic's own FDE listing still asks for "advanced prompt engineering", as one item in a list of four. What's dying is prompting as your only skill. On its own, it isn't a career. AI engineering is so much bigger than that.

Beyond writing a good prompt, you need to understand:

- **AI agents.** An agent takes a goal, uses tools and works through the steps on its own. You need to know what your agents actually do: which tools they call, what they decide, and where they go wrong.
- **MCP (Model Context Protocol).** A standard way to connect a model to tools and data: a database, a CRM, a Google Sheet. You build the connection once as an "MCP server", and any MCP-compatible AI app can use it.
- **Harness engineering.** The code around the model that turns it into an agent you can trust: the loop it runs in, the tools it's allowed to use, the permissions, the checks and the retries.
- **Context engineering.** Deciding what goes into the model's context, so the agent knows what it should pick up and where to pick it up from. Anthropic has a good engineering post on it (linked at the end).
- **Building AI-native.** Building with frontier models from day one, and using AI coding agents in your own work.

---

## What a Forward Deployed Engineer actually does

Think about the models you already use from OpenAI and Anthropic. They're very powerful models. But many businesses don't know how to use them to solve their own problems. They don't know how to get output from these models that actually helps them.

That's the gap. And that's where you come in.

![Still from my reel: "There is a gap." AI models (OpenAI, Anthropic, very powerful) on one side, businesses with real problems on the other, and "You · FDE" closing the gap](https://guljabeen.github.io/TWG-AgentKit/articles/ai-job-nobody-told-you-fde/images/02-the-gap.jpg)
*Powerful models on one side, real business problems on the other. The FDE closes the gap.*

As an FDE, you:

1. **Work directly with customers.**
2. **Understand their business.**
3. **Build AI agents.**
4. **Integrate them into the existing systems.**
5. **Deploy them.**
6. **Measure their actual impact.**

You're an engineer, a consultant and a problem solver, all in one.

Anthropic's listing describes the same thing in its own words: an FDE "embeds directly with our most strategic customers to drive transformational AI adoption", and one of the duties is: "Work within customer systems to build production applications with Claude models…" Landed, a jobs site that tracks these roles, describes the flip like this: "A product engineer builds one feature for thousands of customers. An FDE flips it: they sit with one customer, learn the messy workflow and build whatever it takes to make the platform work there."

A typical engagement, as Landed sketches it (an illustration, not a real case), runs in four steps:

1. **Discovery.** Sit with the team that does the work and find the real bottleneck. In Landed's example, claim denials take nine days to resolve and nobody trusts the data.
2. **Prototype in days.** Connect the real data, put an AI agent on the boring part, and demo it on live records.
3. **Production in weeks.** Test it against past cases (2,000 in Landed's example), add a review queue for edge cases, monitoring, and someone on call.
4. **Expand.** The connector you hacked together becomes a product feature, and the customer asks for three more departments.

The role itself isn't new: the title has been around for more than a decade. What's new is that every company that bought AI now needs someone who can make it work inside its own messy processes. That's exactly why companies are looking for these people.

---

## What the listing asks for

Rumours about what AI companies want are everywhere. Listings are better evidence. This is Anthropic's US "Forward Deployed Engineer" listing, word for word, re-checked on 26 December 2026.

**What you deliver:** "Deliver technical artifacts for customers like MCP servers, sub-agents, and agent skills that will be used in production workflows."

**What experience they want:** "Production experience with LLMs including advanced prompt engineering, agent development, evaluation frameworks, and deployment at scale."

**Who they want:** "4+ years of experience in a technical, customer facing role… Former technical founders are also encouraged to apply." The listing also asks for strong Python and for strong communication skills "to conduct discovery with customers", and it encourages people to apply even if they don't meet every qualification.

**The rest of the vocabulary, in plain language:**

- **Sub-agent.** A helper agent that the main agent hands a focused task to, so the main conversation stays clean.
- **Agent skill.** A packaged folder of instructions, scripts and files that teaches the AI to do one task your way, every time.
- **Evals.** Test cases with known right answers that you run your AI system against. This is how you prove "it actually works" without hand-waving.
- **Deployment at scale.** Real users, real permissions, logs, monitoring and a plan for when it breaks.

---

## The numbers

Hear these numbers and you'll be like: wow.

![Still from my reel: "The demand." All tech job postings +13%; Forward Deployed Engineer postings more than +1,000%, Jan–Aug 2026 vs the same months of 2025](https://guljabeen.github.io/TWG-AgentKit/articles/ai-job-nobody-told-you-fde/images/03-the-demand.jpg)
*Lightcast data, reported by Fortune on 3 September 2026. Tech postings are year over year.*

Landed's tracker, updated 25 December 2026, showed 2,577 open FDE roles at 1,074 companies.

The advertised US base salary bands, each from the company's own listing, re-checked on 25 December 2026 (Anthropic again on the 26th):

- **Anthropic**, Forward Deployed Engineer (New York, San Francisco, Seattle): **$280,000–$320,000**.
- **OpenAI**, Forward Deployed Engineer (San Francisco, New York, Seattle): **$185,000–$300,000**, plus equity.
- **Databricks**, AI Engineer – Forward Deployed Engineering (AI FDE) (United States): **$182,000–$250,208**.
- **Scale AI**, Frontier Agents Engineer (Forward Deployed Engineering), San Francisco: **$180,000–$225,000**.
- **Palantir**, Forward Deployed Software Engineer (New York): **$135,000–$200,000**.

![Still from my reel: Anthropic's Forward Deployed Engineer listing, "Annual Salary $280,000 - $320,000 USD", up to $320,000 a year in the US, 4+ years of experience, US-based role](https://guljabeen.github.io/TWG-AgentKit/articles/ai-job-nobody-told-you-fde/images/04-the-pay.jpg)
*Typed from Anthropic's public job listing. $320,000 is the top of one US band, for 4+ years of experience.*

Now the honest part, because a salary headline without context is just bait:

- **$320,000 is the top of a US band, for experienced people.** Anthropic asks for 4+ years. Landed notes that most FDE postings target 3+ years, and of the 300 roles on its 20 December list, only 10 were internships or entry level.
- **The median is lower.** Lightcast puts the median advertised FDE salary at "more than $188,000", against roughly $145,000 for traditional software engineers.
- **Remote is the exception.** 23% of the roles on Landed's tracker are remote: fewer than a quarter.
- **Outside the US, it varies.** Anthropic's London FDE listing shows £225,000–£255,000; its Munich, Paris and Tokyo listings show no band. Landed, citing Levels.fyi, puts India's median FDE total pay at ₹17.6 lakh (October 2026). I found no source naming Pakistan, so I won't pretend to know that number.
- **Doors for early-career people do exist.** Anthropic is hiring an "Associate Applied AI, Rotational Program" in San Francisco ($190,000, applications close 3 January 2027). Palantir lists commercial new-grad and internship FDE roles.

Advertised ranges aren't offers. Use them to understand what the skills are worth, then go and build the skills.

---

## Here's the interesting part: the courses are free

The same company that advertises the $320,000 role offers free courses covering many of the skills you need, on **Claude Academy** (it used to be called Anthropic Academy). Its own tagline: "Free courses on Claude and AI, from Anthropic." Go to academy.claude.com and you'll find a long list of courses. These are the seven I shortlisted for you.

![Still from my reel: "7 free courses · my shortlist" from Claude Academy: AI capabilities and limitations, AI Fluency for builders, Claude Platform 101, Claude Code 101, Claude Code in action, Build an MCP server, Introduction to agent skills](https://guljabeen.github.io/TWG-AgentKit/articles/ai-job-nobody-told-you-fde/images/05-seven-courses.jpg)
*My shortlist of seven free Claude Academy courses, in the order I'd take them.*

### The seven, in order

**Phase 1: understand the model.**

1. **AI capabilities and limitations** (13 lessons, 3.5 hours). The course page: "Learn why AI gets some things right and others wrong, so you know when to trust an answer and how to fix a bad one." https://academy.claude.com/courses/ai-capabilities-and-limitations
2. **AI Fluency for builders** (9 lessons, 3 hours). "Build with AI from a customer problem to a shipped product you can stand behind." On the catalogue page it's listed as "For builders", inside the "AI Fluency, for your world" box. https://academy.claude.com/courses/ai-fluency-for-builders

**Phase 2: build with it.**

3. **Claude Platform 101** (13 lessons, 1.5 hours). "Build Claude into your product, from your first API call to an agent that works on its own." https://academy.claude.com/courses/claude-platform-101
4. **Claude Code 101** (12 lessons, 1.5 hours). "Use Claude Code on your codebase, so tasks that took an afternoon can fit in one session." https://academy.claude.com/courses/claude-code-101
5. **Claude Code in action** (9 lessons, 1 hour). "Set up Claude Code so it can work for hours on its own, and learn how to check the result." https://academy.claude.com/courses/claude-code-in-action

**Phase 3: the listing's deliverables.**

6. **Build an MCP server** (13 lessons, 2.5 hours). "Connect Claude to an API so that Claude can look up information and take actions for you and your team." It replaces Introduction to Model Context Protocol, whose page now says "This course is retiring soon." https://academy.claude.com/courses/build-an-mcp-server
7. **Introduction to agent skills** (6 lessons, 1 hour). "Use skills to teach Claude Code how you want a task done, so you only need to explain it once." https://academy.claude.com/courses/introduction-to-agent-skills

That's about 14 hours of listed lessons in total.

Before you start: all seven are free to take, but coding along needs some paid tools. Claude Platform 101 needs Claude Console credit and an API key, and Claude Code 101 needs a paid Claude plan or an API key. Claude Code in action and Introduction to agent skills use Claude Code too. Budget a small amount for API credits, or watch first and build later.

### When you want more depth

From Claude Academy: **Introduction to subagents** (sub-agents, the one listed deliverable the seven don't cover), **Introduction to evals**, **Give Claude the right context** (getting the right files in front of Claude and keeping long agent tasks on budget), **Tool use with the Messages API**, **Building with the Claude API**, **The AI-native SDLC playbook** and **Deploying Claude Enterprise with confidence: The five decisions that shape your rollout** (the rollout decisions an FDE helps a customer make).

From outside Anthropic: DeepLearning.AI's short courses made with Anthropic (**MCP: Build Rich-Context AI Apps with Anthropic** and **Claude Code: A Highly Agentic Coding Assistant**), Andrew Ng's **Agentic AI**, the free **Hugging Face AI Agents Course**, and Microsoft's free **AI Agents for Beginners** on GitHub.

---

## Don't just collect certificates. Build.

Courses are the syllabus, not the proof. After the courses, build real-world projects, deploy them and put them on GitHub, so people can see that you've done real work in the world of agents.

![Still from my reel: "Don't collect. Build." Build a real-world project, Deploy: put it live, GitHub: push it where people can see it, with a repo card "you / my-first-agent, live, deployed" and "proof you've done real work with agents"](https://guljabeen.github.io/TWG-AgentKit/articles/ai-job-nobody-told-you-fde/images/06-dont-collect-build.jpg)
*Build it, deploy it, and put it where people can see it.*

The listing asks for "experience shipping production applications", so here's how to get some without waiting for someone to hire you.

### Step 1: find one real problem (the discovery part)

Find one person with a boring, repeated task: a shop owner reconciling orders, a clinic receptionist sorting appointment requests, a teacher marking the same questions. Sit with them for an hour. Write one page: what they do today, how long it takes, and what "fixed" would look like.

Use dummy or anonymised data from here on. Never paste a real customer's private data into a public chatbot, and never push keys or personal data to GitHub.

### Step 2: expose their data as an MCP server

Here's the smallest useful shape, using the official MCP Python SDK, version 2 (`pip install "mcp[cli]"`, Python 3.11+). `load_orders()` is your own function that reads their (anonymised) sheet:

```python
from mcp.server import MCPServer

mcp = MCPServer("shop-orders")

@mcp.tool()
def orders_for_day(date: str) -> list[dict]:
    """Return every order placed on a date (YYYY-MM-DD)."""
    return [row for row in load_orders() if row["date"] == date]

if __name__ == "__main__":
    mcp.run()
```

Any MCP-compatible client can now call `orders_for_day`. That's one of the three deliverables in the listing, built.

### Step 3: package the task as an agent skill

A skill is a folder with a `SKILL.md` file: a name, a description that tells the AI when to use it, and the steps.

```markdown
---
name: daily-order-summary
description: Writes the shop's end-of-day order summary from the orders data. Use when the owner asks for today's summary or totals.
---

# Daily order summary

1. Call the orders_for_day tool with today's date.
2. Group orders by product; total the quantities and the money.
3. Flag any order with a missing phone number.
4. Write at most five lines, in the owner's own mix of Urdu and English.
```

That's a second deliverable from the listing.

### Step 4: write evals before you call it done

Pick 20–30 past days where you know the right totals. Run your system on each and compare:

```python
cases = [
    {"date": "2026-12-01", "expected_total": 14250},
    {"date": "2026-12-02", "expected_total": 9800},
    # ...20-30 cases
]

passed = 0
for case in cases:
    result = summarise_day(case["date"])  # your agent + skill
    if result["total"] == case["expected_total"]:
        passed += 1
    else:
        print("FAIL", case["date"], result["total"], "!=", case["expected_total"])

print(f"{passed}/{len(cases)} passed")
```

Put the score in your README. "It worked when I tried it" isn't evidence; 27 of 30 is.

### Step 5: deploy it where they already work, and measure

Run it where the owner already looks: a shared sheet, an email at closing time, a simple web page. Measure before and after: minutes saved per day, mistakes caught.

### Step 6: write it up like an FDE

Write the README a customer would want: the problem, one architecture diagram, what you tried, what failed, the eval score, what you'd do next. Record a five-minute screen walkthrough. FDEs explain their work for a living, so show that you can.

Do this three times (the one-client project, an MCP server plus skill on a public dataset, and a polished write-up) and you'll have more proof than a folder of certificates.

---

## An 8-week checklist

- **Week 1:** AI capabilities and limitations. Write a one-page "what LLMs can't do" note in your own words.
- **Week 2:** AI Fluency for builders. Pick your real person and write the one-page problem statement.
- **Week 3:** Claude Platform 101. A tiny script that calls the API and uses one tool.
- **Week 4:** Claude Code 101 and Claude Code in action. Build the first version of your one-client project with an AI coding agent, and ship it to them.
- **Week 5:** Build an MCP server. Start the MCP server on a public dataset.
- **Week 6:** Introduction to agent skills, plus Introduction to subagents and Introduction to evals. Finish it with a skill and 20–30 evals.
- **Week 7:** Write-ups, diagrams, screen videos. Pin all three projects on GitHub.
- **Week 8:** Practise interviews and start applying.

---

## Common mistakes

- **Collecting certificates instead of shipping.** A certificate says you watched. A deployed project says you can do the job.
- **Only learning prompting.** It's one item of four in the experience line.
- **Demos on clean toy data.** The job is messy real systems. Use realistic, anonymised data.
- **Skipping evals.** If you can't show a score, you can't show it works.
- **Ignoring communication.** Discovery, write-ups and explaining trade-offs to a customer are half the job.
- **Chasing the headline number.** $320,000 is the top of a US band for experienced engineers. Aim for the skills. Pay varies a lot by country and seniority.

## FAQ

**Do I need a computer science degree?** Anthropic's listing sets the minimum as a "Bachelor's degree or an equivalent combination of education, training, and/or experience". Experience and shipped work count.

**Is this just consulting with a better title?** Partly, and that's the point: you're an engineer and a consultant at once. The difference is that an FDE builds and ships the system, not just the slide deck.

**I'm in Pakistan. Is this realistic?** Remote roles exist but are fewer than a quarter of listings, and most top bands are US-only. The realistic path is to build proof by doing this work for real local businesses, then apply to remote roles and to companies that hire across time zones. Also search adjacent titles: Applied AI Engineer, AI Deployment Engineer, Solutions Engineer (AI).

**Where do I find the roles?** Landed's live FDE hub, and each company's own careers page. Search "forward deployed".

---

## You have a brain. Use it.

This is where we are. Do your own research. Think critically. Know whether your agent is moving in the right direction or the wrong one.

And stop asking what the future looks like with AI. Build with it. That's the real game.

If you want the seven courses in order with links, plus what to put on your GitHub, comment **FDE** on my reel on Instagram (@techwithgul.ai) and I'll send it to you.

*I'm Gul, Director of AI Engineering at Hyly AI and founder of Tech With Gul, helping you understand AI and use it responsibly. Salaries here are advertised ranges from public listings, not offers or career advice for your specific situation.*

---

## References

**Primary sources**
- Anthropic, Forward Deployed Engineer (US): https://job-boards.greenhouse.io/anthropic/jobs/5302966008
- Anthropic, Forward Deployed Engineer (London): https://job-boards.greenhouse.io/anthropic/jobs/5423029008
- Anthropic, Associate Applied AI, Rotational Program: https://job-boards.greenhouse.io/anthropic/jobs/5446014008
- OpenAI, Forward Deployed Engineer (FDE) - SF: https://jobs.ashbyhq.com/openai/967f94aa-1706-4dba-ac89-bfbc2c38b688
- Databricks, AI Engineer – Forward Deployed Engineering (AI FDE): https://job-boards.greenhouse.io/databricks/jobs/8410762002
- Scale AI, Frontier Agents Engineer (Forward Deployed Engineering): https://job-boards.greenhouse.io/scaleai/jobs/4694861005
- Palantir, Forward Deployed Software Engineer (New York): https://jobs.lever.co/palantir/dab396d4-2f14-4796-aac0-0d82883dccf0
- Claude Academy: https://academy.claude.com/courses
- Introduction to subagents: https://academy.claude.com/courses/introduction-to-subagents
- Introduction to evals: https://academy.claude.com/courses/introduction-to-evals
- MCP documentation: https://modelcontextprotocol.io/docs/getting-started/intro

**Reporting and data**
- Fortune, 3 September 2026 (Lightcast data): https://fortune.com/2026/09/03/forward-deployed-engineers-fast-growing-six-figure-silicon-valley-job-integrate-ai-with-customers-tech-careers-palantir/
- Landed, Forward Deployed Engineer role hub (live): https://www.landed.jobs/roles/forward-deployed-engineer

**Further reading**
- Anthropic, "Building effective agents": https://www.anthropic.com/engineering/building-effective-agents
- Anthropic, "Effective context engineering for AI agents": https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- PostHog, "WTF is a forward deployed engineer?": https://posthog.com/blog/forward-deployed-engineer
- Hugging Face AI Agents Course: https://huggingface.co/learn/agents-course/unit0/introduction
- DeepLearning.AI, MCP with Anthropic: https://www.deeplearning.ai/short-courses/mcp-build-rich-context-ai-apps-with-anthropic/
- Microsoft, AI Agents for Beginners: https://github.com/microsoft/ai-agents-for-beginners
