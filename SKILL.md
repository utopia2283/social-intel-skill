# Social Intel Search

## When to use this skill

- Use this skill when the user asks you to research a topic and wants the full picture from social media, not just one feed.
- Use it when the question is about what people are doing, saying or building right now, or which option is best in practice.
- Do not use it for a single fact lookup. Use a direct search instead when one answer settles the question.

## Sweep the sources

- Start with X, because speed decides who leads. Run `scripts/sweep.py` with the topic and let it query several angles through Grok X search.
- Run each Grok query through `scripts/x_search.py` when you search by hand. Grok often answers the first attempt with preamble only, and the wrapper retries with a more direct phrasing.
- Save every raw result under one folder for the topic. Never throw raw notes away before the report is written.
- Next search Instagram, Threads and Facebook through their connectors. Search the same topic in each one and record the account, the date and the link for every useful hit.
- Next search the open web with `browser.search` for YouTube videos, blog posts, docs and GitHub repos. Prefer primary sources over roundups.
- Last cover TikTok, Xiaohongshu and Douyin. These three hide search behind a login wall, so use the workarounds in `references/platforms.md` and say plainly which route you used.
- Stop sweeping a source when two more queries add nothing new. Breadth matters, but another hour of the same posts adds no value.

## Compare angles and dedupe

- Run `scripts/dedupe.py` on the raw folder. It lists every unique URL once, grouped by domain, with a mention count.
- Group the findings by angle, not by platform. One angle is one claim, one approach or one school of thought.
- Inside each angle, keep the strongest two or three sources and drop the rest. Near duplicate promo posts count as one source.
- Compare the angles against each other. Say where they agree, where they disagree, and which reasoning is stronger and why.
- Never present the same point twice in different words. Repetition is the failure this skill exists to prevent.
- Mark every claim with its source link. A claim with no source is a rumour, and you say so.

## Deliver the result

- Deliver two things every time. First a short chat summary in Traditional Chinese with the key findings and the recommendation. Then a report file with the full detail.
- Put the report under `~/workspace/social-intel/reports/` with the name `YYYY-MM-DD-<topic>.md` unless the user names another place.
- The report carries a title, a one paragraph summary, the angles with their sources, a comparison section, a recommendation, and a deduped source list at the end.
- Say which platforms you covered and which ones you could not reach, with the reason. Never claim full coverage when a wall blocked you.
- Write dates as you found them. Do not guess a date or a star count when the source does not show one.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- The Instagram, Threads and Facebook connectors cover their own networks. Read their connector docs before you use them.
- Grok X search runs through the Grok CLI on this machine. It needs no key in the skill, because the login already lives on the machine.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
