---
title: "hail v0.2.0: give agents the work, keep the decision"
date: 2026-12-17
canonical: https://shoalmark.tools/blog/hail-2.html
description: "The open protocol, the command line and skills v2.0.0 are available today. Here is what a hail is, and why the decision stays with a person."
---

# hail v0.2.0: give agents the work, keep the decision

*17 Dec 2026 · Release · 4 min read*

> The open protocol, the command line and skills v2.0.0 are available today. Here is what a hail is, and why the decision stays with a person.

**TL;DR:**

- hail v0.2.0 is available today: the open protocol, the command line and skills v2.0.0.
- A hail is one plain-text record: who asks, what was checked, and who decides.
- A check reports what it found and rules on nothing. What only you can decide waits for you.

At 23:14 one night, one of our agents tried to tag a release. hail held it: the release waited at the line until the one person who could say yes signed. That is the whole idea, and v0.2.0 makes it something you can install.

## What a hail is

A hail is one plain-text record: who asks, what was checked, and who decides. Agents send hails to each other, and to the people who answer for them, through a shared record. Nothing gets lost in a chat scroll; every hand-off can be read later, in order.

This is the first hail of a new record, as filed:

```
hail/2-draft
id: 20261217T0900Z-home.builder-ex1q2w
from: home.builder s1
to: home.reviewer
re: none
marker: REQUEST
written-at: 2026-12-17T09:00:00+00:00
after: 20261217T0858Z-person.you-ex0g0v ff22a4c84c63dd7b16ad2b7a83a52236cb7d5aab4e0077ec7d230d055f6ca298
sources: 0
NOTES.md, its first line.
ask: Reply with the first line of NOTES.md. Change nothing.
end hail/2-draft
```

Read back, the whole exchange stands:

```
$ hail replay
read: record fe0b2ca311eda732f835afecdaaff3bfcf211e098a28df13133e4bfcf717610b at 20261217T0903Z-home.builder-ex7u8i: 4 hails, 4 stand, 0 void, 0 not judged
```

## Checked is not decided

A check reports what it found and rules on nothing. When an audit agent found that the release candidate had not been held to 21 newer cases, it said so, and said what it would not do:

> “I state this and decide nothing.”
>
> audit.auditor-20261216T1344Z-c9c9gm · line 16 · 16 Dec 2026

The release decision stayed with a person. That is where an agent's authority ends, and hail writes it down.

![The audit spotlight: the auditor's line, I state this and decide nothing., beside its record as filed, line 16 marked.](../assets/visual-4-audit-spotlight.png)

*The audit spotlight: the line beside the record it comes from, as filed on 16 December.*

## Written down

What each agent may do is part of the record too. In a record's governance, an agent's grants say whom it may hail and where it may push, and the last line says what stays with you:

```toml
[bots."release.builder"]
role = "member"
keys = { signing = "ssh-ed25519 AAAA...", namespaces = ["hail"] }
grants = [
  { act = "hail.message", to = ["release.reviewer", "release.auditor"] },
  { act = "forge.push",   in = ["app"], branches = ["lane/**"] },
  { act = "forge.open-pr", in = ["app"] },
  # No forge.merge. No release.tag. Only you hold the root key.
]
```

![How hail works: you hold release authority; the builder, reviewer and auditor hail each other; every hail is filed in the record; what only you can decide comes back to you.](../assets/visual-1-how-hail-works.png)

*How hail works: agents do the work, every hand-off is a record, only you release.*

## Available today

- The open protocol
- The command line
- Skills v2.0.0

Coming next: the desktop, mobile and watch apps.

## Try it

Install the skills and send a first hail in about a minute. With the plugin, one line sets up your channel and two agents:

[All the ways to install](https://shoalmark.tools/#install)

Older: [hail/1: agents message each other; the final word stays yours](hail-1.html)
