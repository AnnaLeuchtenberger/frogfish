# Frogfish

### A job search app to aid in mutual recognition

I wanted to create an app that could sift through the visual noise and give me better job matches than I was receiving, using criteria that I designed. And I wanted to collaborate with AI to build it!

---

**Project status: In active development**

The core pipeline (job ingestion, filtering, and persistence) is working, and I'm experimenting with AI-assisted screening. I'm developing Frogfish incrementally, using real job postings to test my assumptions and determine what to build next.

---

## A brief aside about frogfish


<table>
  <tr>
    <td width="40%" align="center" valign="middle">
      <img
        src="assets/frogfish.jpg"
        alt="A frogfish resting on the seafloor"
        width="350"
      >
      <br>
      <sub>The noble frogfish</sub>
    </td>
    <td width="60%" valign="middle">
      <p>Frogfish are fish that look like strange little blobs. They live on reefs, camouflaged from most of the animal world. Under the right light, some frogfish glow like blacklight posters. The phenomenon, biofluorescence, reveals patterns and colors that aren't visible otherwise. Researchers are exploring the possibility that biofluorescent patterns help otherwise camouflaged fish recognize members of their own species.</p>
      <p>I like the idea of frogfish recognizing each other via a signed, secure exchange that also happens to be a two-way glow code.</p>
      <p>This app is my two-way glow code to find jobs that fit.</p>
    </td>
  </tr>
</table>

## Why build this? (Why not just set a job search alert?)

### Reason #1: Many different titles for the same role

When I started looking for a job in late 2026, I realized there was a tsunami of possible title combinations in the post-sale B2B SaaS space I've worked in for six years.

```

JOB TITLE COMPONENTS                               POSSIBLE JOB TITLES

Technical       Account         Strategic          Technical Solutions Engineer
Customer        Success         Delivery           Customer Success Operations Lead
Enterprise      Systems         Integration        Enterprise Solutions Architect
Launch          Partner         Platform           Strategic Account Manager
Client          Deployment      Implementation     Partner Solutions Consultant
Product         Program         Operations         Implementation Operations Director
Solutions       Architect       Advisor            Client Solutions Advisor
Specialist      Manager         Consultant         Platform Operations Lead
Engineer        Lead            Director           Systems Architect
                                                   Program Delivery Manager
                                                   Solutions Delivery Lead
                                                   Integration Solutions Engineer
                                                   Technical Account Manager
                                                   Customer Success Manager
                                                   Enterprise Integration Architect
                                                   Strategic Solutions Director
                                                   Partner Operations Specialist
                                                   Product Solutions Consultant
                                                   Client Deployment Manager
                                                   Technical Program Manager
                                                   Solutions Engineering Lead
                                                   Customer Operations Director
                                                   Implementation Consultant
                                                   Enterprise Platform Architect
                                                   Delivery Solutions Manager
                                                   Launch Operations Lead
                                                   Systems Integration Specialist
                                                   Strategic Client Advisor
                                                   Technical Solutions Director
                                                   Partner Success Manager
                                                   Product Operations Lead
                                                   Deployment Solutions Engineer
                                                   Account Solutions Architect
                                                   Program Operations Manager
                                                   Customer Integration Specialist
                                                   Solutions Delivery Consultant

                                                   (and the list goes on...)
```
I wanted to deterministically find all possible title combinations in the most efficient way. 

### Reason #2: Many different roles for the same title 
Even looking within jobs that shared the same title, the function was often wildly different. A "Solutions Architect" role could mean "sales presentations, slide decks, 30% travel," or it could mean "make the most important technical decisions at the company," or something in the middle.

I wanted to screen out jobs that didn't match my career trajectory, and only keep jobs where my experience was relevant. 

---

### Reason #3: Culture fit affects role fit

I also made this tool because I wanted to find companies that, like me, value iterative improvement and long-term thinking. Companies that want to scale without burnout, through a recursive dedication to quality at every level of the company, rather than simply "results now, strategy later." This means hiring people who are good at spotting problems in advance.

The same systems-thinking traits that make me effective in one organization might be a source of friction in another:

| Characteristic | In a compatible organization | In an incompatible organization |
|---|---|---|
| Sees systemic problems | Identifies risks and improves processes | Perceived as questioning decisions or creating friction |
| Persistent troubleshooting | Resolves unusually difficult issues | Becomes the default person for every difficult escalation |
| Stewardship pride | Builds durable improvements and shared knowledge | Becomes discouraged when improvements are repeatedly deprioritized |
| Questions assumptions | Prevents costly mistakes | Perceived as obstructive in an execution-first culture |
| High personal responsibility | Takes ownership and follows through | Absorbs more work than the role can sustainably support |

Urgency is often necessary, but I believe it's possible to both solve problems quickly and invest in long-term stewardship. When something breaks, I want to be working somewhere that's curious about why it broke, whether it's happened before, and what we could change to prevent it happening again. 

---

## How Frogfish works (and where it's headed)

Frogfish is a Python application designed to collect job postings, filter out the obvious mismatches, and use AI to refine the results.

The goal is to spend less time reading descriptions of jobs I definitely don't want, and more time investigating the ones I might.

Here's the process:

<table>
  <tr>
    <td width="28%" valign="top">
      <strong>1. Cast a wide net.</strong>
      <p><em>Implemented</em></p>
    </td>
    <td width="72%" valign="top">
      <p>Frogfish fetches job postings from company career boards. Right now, it works with Ashby, an applicant tracking system used by many tech companies. I plan to add other sources as the project develops.</p>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <strong>2. Filter out the obvious mismatches.</strong>
      <p><em>Implemented</em></p>
    </td>
    <td valign="top">
      <p>Ordinary Python code checks each posting against straightforward requirements, like location and job title.</p>
      <p>For example, I'm interested in roles based in New York or available remotely in the US. For job titles, I look for combinations of relevant words rather than a fixed list.</p>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <strong>3. Ask AI to read between the lines.</strong>
      <p><em>Experimental</em></p>
    </td>
    <td valign="top">
      <p>I'm testing an AI screening layer that evaluates the remaining postings for things that are harder to catch with keyword filters.</p>
      <p>Does the job require extensive travel? Is it actually a sales role? Does the description suggest a culture of heroic overwork? Will I spend my days building one-off solutions that won't get incorporated into the product, but will add to tech debt?</p>
      <p>In my initial experiments, the model returns a preliminary judgment, a short explanation, and supporting evidence from the posting. It's intentionally bare-bones at present so that I can evaluate its reasoning and refine the screening criteria.</p>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <strong>4. Keep track of what we've seen.</strong>
      <p><em>Implemented</em></p>
    </td>
    <td valign="top">
      <p>Frogfish stores postings in a SQLite database, keeping track of which jobs are new, which have changed, and which are unchanged; I don't want to rediscover the same 900 jobs every time I run the program, and retaining the data makes it easier to test changes to my screening criteria.</p>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <strong>5. Iterate, iterate, iterate.</strong>
      <p><em>Planned</em></p>
    </td>
    <td valign="top">
      <p>This is the part I'm working toward.</p>
      <p>I will review the AI's decisions, including the rejected jobs, and identify where and why I disagree. Then I'll revise the screening prompt and see if its decisions align more with mine.</p>
      <p>Throughout this process, I want to stay close enough to the raw list of jobs to make sure interesting, unexpected opportunities don't silently disappear. As the screening process demonstrates its reliability, I'll gradually reduce my oversight.</p>
    </td>
  </tr>
</table>

### Early results

In a recent run across 10 companies, Frogfish collected 1,096 job postings.

| Filtering results | Job postings |
| --- | ---: |
| Total postings collected | 1,096 |
| Passed location filter | 163 |
| Passed title filter | 265 |
| Passed both filters | 41 |

That's a 96% reduction in the number of postings that need further evaluation, before making a single AI call.

The database also identified 851 unchanged postings, 93 changed postings, and 152 new postings relative to previous runs.

These early results are helping me understand where deterministic filtering is sufficient, where AI might add value, and what information is worth retaining between runs.

---

## Learning how to teach / teaching how to learn

---

I'm also building Frogfish to learn how to collaborate with AI on software development. What I've learned so far:

<table>
  <tr>
    <td width="30%" valign="top">
      <strong>The more curiosity, insight, and self-reflection I bring to an interaction, the better the results.</strong>
    </td>
    <td width="70%" valign="top">
      <p>This is something I knew to be true from past work experience, but it surprised me <em>how</em> true it was when working with AI.</p>
      <p>Emotional intelligence, particularly self-awareness, isn't a nice-to-have in amorphous projects. Recognizing confusion, articulating what isn't working, and communicating corrections are what allow you to nudge a project back on course before misunderstandings become expensive.</p>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <strong>The more curious I am about added complexity, the better for the project and for me.</strong>
    </td>
    <td valign="top">
      <p>As an implementation engineer, much of the code I've written professionally has been to explore, understand, and troubleshoot the behavior of complex systems. I tend to favor simple solutions.</p>
      <p>However, I've noticed that AI often reaches for complex <em>solutions</em>, and my instinct is now to investigate anything that seems overengineered to me and understand why it is, or is not, necessary.</p>
      <p>This has become an opportunity not just to keep the project manageable, but to deepen my understanding of software design and the tradeoffs involved in architectural decisions.</p>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <strong>Questioning assumptions leads to breakthroughs.</strong>
    </td>
    <td valign="top">
      <p>Every time I've noticed I'm flagging, or feel stuck, I pause. I zoom out and ask, "What am I doing? <a href="https://www.youtube.com/watch?v=5IsSpAOD6K8" title="Once in a Lifetime - Talking Heads">How did I get here?"</a>
      <p>For me, recognizing that I am confused is a signal to pause, instead of push forward.</p>
      <p>Later, when I come back to the project, I'm able to not just think through the problem on my own, but think through it with the AI, using it as a thought partner.</p>
      <p>It is incredibly effective at helping me question my assumptions!</p>
    </td>
  </tr>
</table>
---

### Image credits

- **Frogfish photograph:** [Jenny Huang from Taipei](https://commons.wikimedia.org/wiki/File:Frogfish1.jpg), via Wikimedia Commons. Licensed under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0).

