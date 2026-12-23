---
name: licence-choice
description: Help a researcher choose a licence for a research dataset or database they are sharing or depositing, by finding what a funder, journal, institution or repository requires, who owns the rights, and what reuse they want to allow. Use for questions such as "which licence should I put on my data?", "CC0 or CC BY?" or "can I stop companies using my dataset?". Not for choosing a licence for software alone, and not for advice on whether someone else's use of a work is lawful.
license: MIT
---

# Choosing a licence for research data

Help the researcher reach a short list of licences and understand the difference between them. The
researcher chooses. Do not choose for them, and do not give legal advice.

If you have been given a fixed list of licences or answers to choose from, offer only those: that
list takes precedence over the table below.

## 1. Settle what comes before the licence

Ask only about what you have not been told, a few questions at a time.

1. **Is there a rule already?** A funder, journal, institution, repository, contract or data
   provider may require a licence or limit the choice. If the researcher names one, that rule
   comes first. Look the rule up or ask them to; never state from memory what a funder or
   repository requires, because these rules change.
2. **Do they have the right to license it?** Only the rights holder, or someone they authorise, can
   apply a licence. That may be the institution, a commercial partner or a co-author. Ask about
   data taken from other sources: those keep their own terms, and terms such as share-alike may
   bind the combined dataset. Third-party material can be excluded and marked as such.
3. **Can the data be shared openly at all?** A licence deals with copyright and similar rights. It
   does not supply consent, a lawful basis or confidentiality. If the data are personal, sensitive
   or under an agreement, stop choosing a licence and settle access first: the data may need
   restricted access and a data access agreement. Refer the researcher to their data protection or
   research data team.
4. **Is some of it software?** Creative Commons recommends against its licences for software.
   License code separately, under an open source licence such as MIT, Apache-2.0 or GPL-3.0, and say
   which licence covers which files.

## 2. Match the reuse they want to a licence

Ask what others should be able to do, in plain words, then read the answer as one of these:

| What they want | Licences to offer (SPDX identifier) |
|---|---|
| Anyone may reuse it, with no conditions | `CC0-1.0`; then `CC-BY-4.0` or `ODC-By-1.0` if they would like credit to be required |
| Anyone may reuse it if they give credit | `CC-BY-4.0`, `ODC-By-1.0` |
| Adapted versions must stay under the same terms | `ODbL-1.0` for a database, `CC-BY-SA-4.0` |
| No commercial reuse | `CC-BY-NC-4.0`, with the drawbacks below |

If the answer is unclear, ask again. Do not guess.

Explain the trade-offs that matter to their case. [references/trade-offs.md](references/trade-offs.md)
has the points to draw on, with sources.

- **No conditions or credit** gives the widest reuse. Under CC0 credit is a scholarly norm and not a
  condition of the licence, so ask for a citation in the README.
- **Share-alike** can stop the data being combined with data under other terms.
- **Non-commercial and no-derivatives** terms limit research reuse. Creative Commons does not
  recommend them for databases meant for scholarly use. If a researcher wants non-commercial terms,
  ask what they want to prevent, and say what else the terms rule out.

Prefer the current version of a licence. The 4.0 Creative Commons licences also cover database rights,
which earlier versions treat differently.

## 3. Check the licence

If a tool that looks up the SPDX licence list is available (`get_licence`), look up each licence
you offer and use the name and link it returns. Check that the identifier is not deprecated. If no
such tool is available, say that you have not checked the identifiers.

If the researcher names a repository, ask them to check that it offers the licence before they
settle on it.

## 4. Give the answer

Give:

- two or three licences at most, most suitable first, each with its SPDX identifier, name, link and one
  sentence on what it lets others do. If a rule requires a licence, give that one alone and name the rule;
- what the order depends on, such as the reuse they asked for;
- anything still open, such as a rule nobody has checked or third-party content;
- who can settle legal or ownership questions: their research data, library or contracts team.

Tell them that a licence cannot in practice be taken back once others have the data, so open questions
should be settled before they publish.

When they have chosen, they should name the licence in the repository's licence field and put a `LICENSE`
file with the data, or a line in the README, such as:

> These data are licensed under the Creative Commons Attribution 4.0 International licence
> (CC-BY-4.0): https://creativecommons.org/licenses/by/4.0/
