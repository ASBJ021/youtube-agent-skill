---
name: yt-reply
description: Sort the comments on a YouTube video by priority and draft replies, pinned comments, and video ideas mined from the questions. Use whenever the user pastes YouTube comments, asks how to respond to a comment section, wants to handle criticism, spam, or trolls, or wants ideas from viewer questions.
---

# yt-reply

The first hours after upload and the comments viewers ask questions in are where a community and your next video ideas come from. Triage, reply, and mine.

## Before you write

Read the channel voice profile (`voice.md` in the project root, else `~/.claude/youtube-voice.md`). Get the video title and the comments pasted with usernames and like counts if available. You cannot read the live comment section.

## Workflow

1. **Sort every comment** into a tier:
   - **P1, reply first:** questions that can be answered usefully, thoughtful additions, comments from known collaborators or customers, and top-liked comments.
   - **P2, reply:** friendly comments with substance.
   - **P3, heart or like:** short praise and emoji.
   - **Handle with care:** criticism, corrections, disagreement.
   - **Hide, remove, or report:** spam, scams (fake giveaways, impersonators), hate, and doxxing; use YouTube's moderation tools and held-for-review filters.
2. **Draft replies** (1-3 sentences) in the creator's voice: answer the actual question, add one new detail, or ask a question back. Vary the wording; identical replies read as automated.
3. **Corrections and criticism:** if the commenter is right, say so, thank them, and note the fix (pinned correction, description note, or a future video). If wrong, restate the point calmly with one fact. If bad faith, one polite reply or none. Never delete valid criticism to look better.
4. **Pinned comment:** write one that adds value: the key resource, a correction, or a specific question the audience can answer ("Which of these have you tried?").
5. **Idea mining:** list the 5 most repeated questions or confusions as candidate video ideas, each with a one-line promise and the number of comments behind it. These come straight from viewers and tend to be the surest topics.
6. **Heart / follow-up list:** viewers worth engaging again (regular commenters, potential collaborators).

## Rules

- Do not reply to everything just to raise numbers; quality over volume.
- No giveaways that ask for personal data, and no "comment to get the link" bait that violates platform rules.
- The creator posts replies themselves; do not automate commenting.

## Output format

```
SUMMARY: N comments (P1 x, P2 y, P3 z, careful a, remove b)

P1
- @name: "<comment, trimmed>"
  Reply: <draft>
...
CARE: <drafts>
PINNED COMMENT: <text>
IDEAS FROM COMMENTS: <list with counts>
```
