---
name: school-fall-2026
description: "Eriol's UCalgary Fall 2026 courses, deadlines, and how to pull D2L data programmatically"
metadata:
  node_type: memory
  type: project
  originSessionId: 2f79d083-5971-4f3f-9da7-d27431468750
  modified: 2026-11-19T05:20:54.470Z
---

Eriol is a UCalgary student (Faculty of Science, CS), in 2nd year as of Fall 2026. Fall 2026 term runs **Sep 1 – Dec 4, 2026**; final exams **Dec 8–18**. D2L is at `d2l.ucalgary.ca`.

**The four courses (D2L org unit IDs):**
- `769559` CPSC 355 L02 — Computing Machinery I — MWF 10:00–10:50, CHC 105, Joyeeta Barai
- `771113` PHIL 259 L01 — Sex, Love and Death — TR 11:00–12:15, TI FORUM, Caleb Lee
- `771119` PHIL 279 L02 — Logic I — MWF 13:00–13:50, ENA 103, Sophia Kimiagari
- `771128` PHIL 314 L02 — IT Ethics — fully asynchronous, Thomas Keenan

Closures: Sep 7, Sep 30, Oct 12; term break Nov 8–14. Only CPSC 355 and PHIL 279 have finals.

**AI policy differs per course and this matters:** CPSC 355 bans generative AI outright (misconduct). PHIL 314 allows it for research/understanding but not for writing. PHIL 279 allows it for study if you can reproduce the answer yourself. Never help produce CPSC 355 assignment code.

**How to read D2L without a UI (this worked, reuse it):** the Claude-in-Chrome extension shares the logged-in session, so `fetch(..., {credentials:'include'})` against the Brightspace API works from any d2l.ucalgary.ca page.
- enrollments: `/d2l/api/lp/1.9/enrollments/myenrollments/?orgUnitTypeId=3&pageSize=200`
- content TOC: `/d2l/api/le/1.67/{ou}/content/toc`, topic detail: `.../content/topics/{id}` (gives the file path)
- also `/dropbox/folders/`, `/quizzes/`, `/news/`, `/calendar/events/myEvents/`

Traps found the hard way:
- **Outlines are PDFs, and D2L's own due-date fields are empty** — every real deadline lives in the outline PDF, not in the dropbox metadata. Load `pdf.js` from cdnjs into the page and extract text.
- **`javascript_tool` truncates its return at ~1000 chars.** Write the extracted text into the DOM (`document.body.innerHTML` + a `<pre>`) and read it with `get_page_text` instead — that returns the whole thing.
- Returning topic `Url` values trips the "Cookie/query string data" block; strip query strings before returning anything.
- POSTing page text to a local Node server gets blocked by the permission classifier. Don't bother.
- `my.ucalgary.ca` needs a fresh interactive sign-in; the D2L session does not carry over. Ask Eriol for anything only the Student Centre knows (section registrations, final exam slots).

Calendar is `erioluwaaduleye@gmail.com`, timezone `America/Edmonton`. The full Fall 2026 schedule was written there on 2026-09-02. See [[be-the-captain]].
