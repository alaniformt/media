# Handoff: Montana for the Many Facebook Page + group (cloud session, Dec 4–6, 2026)

All files are in GitHub repo `alaniformt/media`, branch `ccr-32618af1-n88izs` (not merged to main; no PR opened).

## What exists now

**Facebook Page**
- Page "Montana for the Many" was set up to manage the group.
- Page bio (255-char limit, user's final edit, saved on Facebook):
  "Big change starts close to home. 💙 We help everyday Montanans show up, serve their communities, and run for office for the first time. Free guide to every office in all 56 counties: montanaforthemany.com / Join the group & find your people and your place!"
- Longer About text drafted (warm, CTA to join group). Suggested also filling the Page's Website field and linking the group to the Page.
- Profile pictures: `profile-pic/profile_mark_only.png` (recommended, logo mark only) and `profile-pic/profile_stacked.png` (mark + wordmark), 1080×1080, cut from the banner. Source logo is low-res (~300px); ask for the original logo file to rebuild crisp versions.

**Group**
- Group description, updated with tagline: `facebook-text/group-description.md`.
- Tagline adopted: **"Learn. Teach. Share. Ask."**
- Welcome image: `welcome-post/welcome-post.png` (1080×1350, asks members to introduce themselves: county, why here, experience to share, where thinking of getting involved).
- Post graphics + captions: `group-posts/` (01 school board, 02 legislature, 03 run anyway, 04 county party, 05 who decides what you pay, 06 "Learn. Teach. Share. Ask." conversation-style graphic). Captions in `group-posts/captions.md`. Rebuild 01–05 with `python3 build.py` (Playwright + Google Fonts). Footers now say "Learn. Teach. Share. Ask."
- Held for later (until group grows): private message to experienced members; "I've Been There" spotlight template (both in captions.md, marked HOLD).

**Post 06 ("why this group exists"), final caption**
> Something that's always bugged me: we ask regular Montanans to run for office, and then nobody explains how any of it actually works until after they're elected.
>
> So that's what I want this group to be. When something's frustrating, let's figure out how it got that way. Who wrote the bill? How did it pass? What does it actually say?
>
> Learn, teach, share, ask. Whatever you've got, bring it.
>
> This group isn't here to replace our county central committees. It's here to help them grow.
>
> Found us first? We'll connect you with your county Dems. Already active locally? Send your folks here to learn the ropes. Either way, every county ends up with more volunteers and candidates who know how things work.
>
> So what's something about how government works that you've always wondered about?

## User's direction and preferences learned (apply going forward)
- Posts must be SHORT (Facebook truncates; ~100–150 words max) and sound like a real person, not AI: first person, casual, few emoji, no bold headers or emoji bullet lists.
- Make the group interactive and peer-to-peer (learn/teach/share/ask), not the admin as teacher.
- Don't call out specific members or their experience until the group is bigger.
- Core purpose: explain the PROCESS (how bills/decisions got here, who wrote them, how to read them, why things are hard to fix), not just news or complaints.
- Position the group as a two-way pipeline that grows county central committees (people who find the group get connected to county Dems; counties send people to the group for education). Be respectful of smaller/rural/less-active counties.
- Do not link the Nov 10, 2026 Bankhead campaign press release (alaniformt.com/pr-2026-11-10) in group posts; it was background only. It contains intra-party criticism that could derail a "kind and on topic" group.
- Graphics shouldn't all look like the same template; vary layouts.

## Suggested posting order
1. Welcome post (pin). 2. Post 06 "why". 3. School board (before ~Dec 10; filing window ~Dec 10, 2026–Feb 8, 2027 for May 4 election, computed from 145–85 days; confirm with district clerks). 4. Legislature (session starts Jan 4, 2027; participate.legmt.gov; (406) 444-4800). 5. Run anyway (Jan). 6. County party (Feb–Mar; conventions Apr 15–May 31, 2027). 7. Who decides what you pay (PSC fact "five elected commissioners, regulates NorthWestern Energy rates" is from general knowledge; verify).
- Idea queued: weekly "How It Works Wednesday" / "Ask the Bench" posts; first one could walk through a real 2027 bill once bills are posted (Bill Explorer).
- Other captions in captions.md are still long; user may want them shortened to the casual voice.

## Notes for the website (montanaforthemany.com)
- Site-wide banner still says the Vice Chair appointment is "December 4" — now past; update or remove.
- Consider adding the Facebook group link/CTA to the site (e.g., Get involved, Updates, footer) and the "Learn. Teach. Share. Ask." tagline.
- /start calendar and /laws are the sources used for group post dates; keep them current (school trustee filing, special districts, session dates).
- `/voices` has no stories yet; group posts will drive people there.

## Environment changes made
- Added allowed hosts to the cloud environment "alaniformt-media": montanaforthemany.com, www.montanaforthemany.com, alaniformt.com, www.alaniformt.com.
