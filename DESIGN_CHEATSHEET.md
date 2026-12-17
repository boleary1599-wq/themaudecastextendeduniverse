# MFIMDb Design Bible
Version 2 — consolidated 24 November 2026

## APPROVED VISUAL REFERENCE (24 November 2026)
The approved mock-up from this conversation is the **orange page with pale-blue, hand-drawn cartoon scroll/ribbon banners** reading “Inside MFIMDb”, “EPISODES”, “CHARACTERS”, “THEME PARK”, “THE MUSEUM”, “THE DATABASE”, “THE LORE” and a small “the MAUDE CAST” ribbon at the bottom. This is the reference for the **shape and lettering**, not a mandate to add unbuilt navigation destinations.

**Important:** The previous CSS-only ribbons on `inside.html` were considered *janky*. Do NOT use the earlier polygon/clip-path triangular tabs or lopsided rounded rectangle as the reference. The newer approved image has coherent curled ribbon ends, smoothly curved edges and convincing black outlines.

## Visual language
- **Background:** flat, rich burnt Maudecast orange, approximately `#c84600` (match original Maudecast artwork when available); avoid gradients, purple, corporate UI styling.
- **Banners:** pale cyan/light blue approximately `#addcde`; thick, confident, slightly imperfect **black cartoon outlines**, rounded folds and visibly curled end-tails. Organic and playful but **clean, aligned and intentional**.
- **Typography:** large, black, rounded, hand-lettered, uneven cartoon lettering like the Maudecast logo. Do not substitute formal serif or ordinary UI sans-serif headings. Maintain readability.
- **Body copy:** simple, high-contrast lettering, with sufficient spacing; can be white where it reads clearly on orange.
- **Layout:** SMALL ribbons floating in a LARGE FIELD OF ORANGE. Keep the orange negative space visually dominant, like the original Maudecast Episode 1 title-card screenshot. Desktop guideline: title ribbon at most ~760px wide, menu ribbons ~280px wide, three columns with generous horizontal and vertical gaps, and small bottom ribbon ~310px. Responsive on mobile; no clipping, overlaps or text overflow.
- **Authenticity:** should feel like it came from the original hand-drawn Maudecast opening art. Reference: the small pale-blue `the MAUDE CAST` ribbon in the original video image.
- **Do not** replace working website links with a static screenshot. Recreate the approved ribbon look with reusable SVG or equivalent scalable assets, with actual accessible HTML links and live text.

## Separate palette: Episode pages (approved 24 November 2026)
These colours apply to episode detail pages such as `episode-001.html`, NOT the orange `inside.html` menu:
- **Background:** Deep purple `#160f23`
- **Text:** Warm cream `#f7e6bf`
- **Links:** Golden yellow `#ffc451`
- **Episode cards/panels:** Darker purple with bright orange borders (current episode page uses `#251a33` panels and `#f47c24` accents).
- Preserve the embedded YouTube video, episode metadata, transcript and working navigation. The episode-page palette is deliberately distinct from the orange Maudecast interior.

## Implementation / QA
1. Inspect the existing GitHub page and approved artwork before changing it.
2. Use one reusable ribbon component/asset with controlled variations in width. Curl/fold geometry must remain attached and symmetric enough to look intentional.
3. Test desktop and narrow mobile widths; verify text remains inside ribbon and links remain clickable.
4. Preserve existing content, links, Museum entrance, wig-to-home navigation and episode archive.
5. Keep artwork and navigation separate: decorative visuals must not obscure interaction targets.
6. When asked to update the design, compare against the **approved ribbon mock-up**, not the earlier CSS version.
7. Do not claim a mock-up is live until the relevant GitHub commit is made and checked.

## Current site
Repository: `boleary1599-wq/themaudecastextendeduniverse`
Homepage: `index.html` (orange chair/hair opening)
Museum: `museum.html` (wig hotspot back to home, doors into `inside.html`)
Interior: `inside.html`
Episode 1: `episode-001.html`

## Publishing workflow
Connected GitHub can update text/HTML directly. For image assets, the earlier successful workflow used Google Drive as an intermediate step, GitHub blob/tree/commit, then GitHub Pages deployment. Keep the user's manual steps at zero when possible.

**Design status:** The approved ribbon direction is implemented as functional SVG/HTML navigation in `inside.html`. The ribbon scale was reduced on 24 November 2026 to leave generous orange negative space. Keep reviewing the live rendering against the approved visual reference.


## Locked episode master — episode-001.html
Use the approved reference implementation for every episode. Required order: header and title; metadata (episode number, duration, participants); concise introduction; embedded original YouTube video; six responsive clickable navigation boxes; six corresponding panels; return navigation.
1. Museum Story (#story-so-far)
2. Spectral Speculations (#maude-story)
3. Literary Essay (#literary-essay)
4. Mauditorium (#mauditorium)
5. Sponsor (#sponsor)
6. Full Transcript (#episode-transcript)

No redundant Watch on YouTube box; the embed is the viewing control. Preserve source links. Keep the Museum and Spectral panels independent with orange and gold borders respectively. Main column 920px; deep purple #160f23, cream #f7e6bf, gold links #ffc451, orange #f47c24 header/video/nav borders; dark purple panels; Georgia essay typography. Navigation boxes: dark purple fill, orange border, gold text, visible hover and keyboard focus, wrapping on narrow screens. Include accessible skip link, focus states and reduced-motion support. No clipping or overflow.
Transcript UI: one named heading per merged speaker turn, timed cue links seek embedded video, compact cue toggle, turn/cue count, TXT and JSON downloads, provisional notice and load-error fallback. Follow Editorial Bible for transcript content and attribution. Follow Continuity Bible for narrative evidence. Do not mark a page complete if any mandatory functionality is missing.

## Episode 2 status
episode-002.html is committed as an incomplete draft. Original video ID l0xsddmsFeg has been supplied; player verification and speaker-labelled transcript are pending; do not use it as a master template.

## Narrative density and compact continuity reference
Museum Story and Spectral Speculations should read like book chapters: combine closely related short paragraphs into substantial coherent passages, normally around 70–140 words where the material supports it. Keep thematic headings and natural breaks; do not pad or omit facts. The narrative remains at normal reading size. Character and continuity ledger entries use compact approximately 12.5–13px text, tight padding and two columns on desktop, one on narrow screens. Ledger headings are subordinate to narrative headings. Preserve readability and all existing evidence. Apply to Episode 1 master and all later episodes; literary essay typography remains unchanged.

## Cumulative recap versus current episode
In each of Museum Story and Spectral Speculations, separate The Story So Far (prior episodes only, maximum approximately 300 words per universe) from This Episode (unrestricted length; exhaustive current developments and micro-details). Episode 1 needs no prior recap. Keep the compact cumulative continuity ledger separately, without a word cap. Never sacrifice current episode evidence to meet the recap limit.

## Transcript reading mode — latest rule
Supersedes earlier visible timestamp requirements: display one clickable checkpoint approximately every five minutes (up to ten minutes where natural). Do not display line-by-line timestamps. Join consecutive caption fragments into readable prose within each named speaker turn. Show speaker names only when the speaker changes. Preserve every original cue and precise timestamp in the underlying TXT/JSON archive for research and future navigation. Do not discard dialogue.

## Episode 003 source
Original video supplied by user: https://www.youtube.com/watch?v=an8PUSgJlb4 (ID an8PUSgJlb4). Archive transcripts/maudecast_ep3.txt; final cue 50:34; page episode-003.html. Embed and caption reading edition committed; named attribution and playback verification pending.

## Episode 004 source
User-supplied original video: https://www.youtube.com/watch?v=rC5CrYN3ENE (ID rC5CrYN3ENE). Raw archive transcripts/maudecast_ep4.txt; final cue 1:02:28. Editorial page and named attribution pending. Video playback not independently verified.

## Episode 004 publication
Page episode-004.html committed with approved Museum Story, Spectral Speculations, The Pleasure of Being Right, compact ledgers, Mauditorium, sponsor status, video rC5CrYN3ENE and 459 caption cues through 1:02:28. Named attribution remains pending; do not describe this as complete. Episode 003 forward link and interior archive updated. Continuity: Kieran competition partner; Stamp 82, stranded 1.5 weeks; Sphinx dumped in local waterway causing flooding; Côte d’Ivoire pop-up and Turkish branch; Uncle Statman John, Stevie D Maude Star, Tom Stray Dog carrier pigeon, Face Forward Simpsons. Maude: Helen alliance, cartoon protest, David protest, mall with sons, retirement-home queue, ages and schooling unresolved. Distinguish conjecture from observed actions.

Episode 004 official title confirmed from original YouTube embed: Itchy and Scratchy and Maude (Maude Cast S1E4). Use official title, not analytical description.

## Speaker-turn boundary rule (25 November 2026)
When attributing dialogue, start a new named speaker at a natural sentence ending or completed thought wherever possible, rather than mechanically at an automatic caption boundary halfway through a sentence. Inspect the surrounding dialogue, split mixed-speaker captions at the actual conversational handover, and preserve every word and original cue in the archive. Genuine interruptions and unfinished sentences may remain where context supports them. Always use the best contextual named attribution; never use Unknown, Unidentified or blank speaker names. Record uncertainty in metadata. Review the finished reading edition for mid-sentence attribution errors before publication.

## Episode 005 source register
Original video supplied by user: https://www.youtube.com/watch?v=tzD6jFeaZ_w (ID tzD6jFeaZ_w). Archived source: transcripts/maudecast_ep5.txt; final cue 1:06:54. Exact title and upload metadata not independently verified; direct video fetch failed. Editorial page pending. For subsequent episodes attempt official channel catalogue discovery before requesting a link from the user; retain discovered video IDs permanently.

## Episode 005 publication and QA
Page episode-005.html committed; video tzD6jFeaZ_w; 498 cues, 130 provisional named blocks, original TXT and attributed JSON. Recaps 183 and 214 words; approved essay The Luxury of Losing Everything retained. Museum: CHAR-MC-YVES-KWAME (14:24–14:38, Côte d’Ivoire manager, message deferred); PLOT-MC-SPHINX prosecution (11:27–12:38); PLOT-MC-STAMP damages $250,000, six and a half days contradicts earlier 1.5 weeks (12:45–14:24); Statman 166 views, dislike, macaroni cheese playlist and kitchen fire (4:21–6:52); Stand by Your Flan (8:40–11:27); Gingham Poofs (1:03:23). Maude: invitation authorship hypothesis (17:36), pharmaceuticals/handedness unresolved (22:31–25:55), Nell shirt hypothesis (34:03), car and marshmallows (35:34), Bible seven cents (43:04), Mary Bailey reference (47:37), alcohol unresolved (49:44). Established MFIMDb mythology, not Simpsons canon: CHAR-MITCHELL-TURNBULL, CHAR-MAGDALENA-TURNBULL, CHAR-REX-TURNBULL, Marilyn Turnbull maiden name; Washington logging village, eight children, parental limb losses, Marilyn seven years as replacement leg, thorny vines, hiking, two additional legs (57:19–1:02:52). Attribution remains cue-level contextual approximation, not verified sentence-level; official title, cumulative Mauditorium, second exhaustive lore pass and live responsive/player testing outstanding. Do not mark complete.

## Mandatory transcript punctuation and readability — 26 November 2026
Before publication, edit every named speaking turn for natural sentence punctuation (full stops, commas, question marks, exclamation marks, apostrophes and appropriate quotation marks), sentence capitalisation, proper names and readable paragraph breaks. Do not mechanically punctuate at caption boundaries. Read across adjacent cues and speaker changes to identify complete thoughts, questions, interruptions and unfinished sentences. Preserve the speaker's wording, humour, hesitations and conversational rhythm; do not paraphrase or invent dialogue. Keep the original timed TXT untouched and retain original cues separately from the edited reading text. Inspect the finished reading edition for run-on sentences and missing punctuation. This is a mandatory publication gate and applies retrospectively to Episodes 001–005. A transcript with named speakers but unedited automatic-caption punctuation fails the gate.

### Episode 006 source registration
User-supplied original video: https://www.youtube.com/watch?v=xxo7nxfvssY (ID xxo7nxfvssY). Original transcript located in Library: Pasted text(20261115-092442).txt. Official title, complete transcript ingestion and editorial production pending. Intended page: episode-006.html.


## Episode 006 checkpoint audit — 26 November 2026
- Source video supplied: https://www.youtube.com/watch?v=xxo7nxfvssY ; archival raw captions `transcripts/maudecast_ep6.txt` end at 59:57. Preserve them unchanged.
- Previous conversation explicitly approved Episode 6 editorial sections: Museum Story, Spectral Speculations / Maude's Life, literary essay **The Woman Who Went to See Aerosmith**, cumulative continuity ledgers, Mauditorium, and the reference to Vivacious. The exact full text of that approved draft is not in this repository or accessible retrieved text; do **not** fabricate an identical reconstruction or overwrite it.
- Audit identified minor factual/speculation corrections, cumulative Mauditorium reconciliation, properly punctuated and naturally paragraphed speaker-attributed full transcript, and official YouTube title confirmation. These remain open, as does deployment and live QA.
- Raw captions themselves contain speech-recognition errors and lines with mixed speakers. Never split mechanically at caption boundaries, assert invented speaker identities, or claim the six-panel publication gate passed without an editorially verified reading edition.
- Episode 006 is **not published** as of this audit. Do not proceed to Episode 007; do not advertise a placeholder as the approved page.

### Episode 006 layout acceptance
Use episode-001.html as structural master, with the existing six panels, deep-purple episode palette, matching embedded video, 5–10 minute clickable transcript checkpoints, original TXT and attributed JSON and return links. Preserve the approved essay verbatim when recoverable; do not silently substitute new text.


### Mauditorium panel border — 28 November 2026
Use a 2px solid orange (#f47c24) outline around the entire Mauditorium panel, retaining its existing purple background, rounded corners, spacing and discovery-first content. CSS: `#mauditorium{border:2px solid #f47c24}`. Backdated to Episodes 1–8 and verified in repository. Live visual QA pending.


### Sponsor credit refinement — 28 November 2026
Sponsors use a restrained double gold outline, subtle purple radial gradient, centered individual bordered credit cards, larger Georgia sponsor names on their own lines, smaller italic existing slogans, a gold heading ornament and a small star below. No invented sponsor content. Applied to Episodes 1–8; repository readback verified, live visual QA pending.


### Metallic sponsor plaques — 28 November 2026
Supersedes the purple individual sponsor card treatment: each sponsor credit is a metallic gold plaque with a multi-stop reflective gradient, double gold bevel, inset highlight, shadow, dark engraved-style serif lettering and small diamond ornaments. Retain the purple outer panel and existing sponsor names and slogans. Backdated to Episodes 1–8 and verified in repository; live visual QA pending.


### Embossed sponsor lettering — 28 November 2026
Gold plaque sponsor names use heavy dark bronze serif lettering, subtle text stroke, increased tracking and layered highlight/shadow text effects for raised relief. Slogans retain a lighter highlight. Backdated to Episodes 1–8, repository verified; live visual QA pending.


### Deep relief sponsor lettering — 28 November 2026
Increase sponsor name size to clamp(1.5rem,4.5vw,2.1rem), use .65px dark bronze stroke and stepped extrusion shadows up to 4px with a bright upper highlight and cast shadow. This supersedes the subtler embossed treatment. Episodes 1–8 repository verified; live visual QA pending.


### Sponsor plaque lettering refinement — 28 November 2026
Retain deep relief and gold plaque styling, but reduce sponsor name size to clamp(1.35rem,4vw,1.85rem) and darken the lettering face to #291706. Applied to Episodes 1–8 and verified in repository; live visual QA pending.


### Sponsor plaque ornament removal — 28 November 2026
Remove the small diamond ornaments above and below each individual sponsor name. Keep the gold plaques, deep relief dark bronze lettering and outer panel styling unchanged. Applied to Episodes 1–8; repository verified, live visual QA pending.


### Episode 8 model and narrative-only character cards — 28 November 2026
Episode 008 (The Flandball Inheritance) is the approved model for future episode pages, superseding earlier page-model references where they conflict. Character continuity cards should read as in-universe descriptions of the character's established story so far, incorporating current episode developments where supported. If a character has no new activity, simply retain their relevant established story; never append editorial absence notices such as 'No new Episode 8 activity established' or 'No further individual action confirmed in this episode's ledger'. Do not invent activity. Preserve uncertainty about actual disputed events and keep audit notes in the internal ledger. Museum cards reviewed across Episodes 1–8 and corrected wherever needed. Model approval concerns editorial/design presentation, not outstanding transcript audio or live visual QA.


### Rolling cast and two-part compact cards — 28 November 2026
Supersedes the eight-character cap and static roster: select up to ten individual characters independently for each universe and each episode, ranked by narrative relevance in the current episode and preceding four episodes. Re-select each time; characters may drop out and return with their cumulative history intact. Each card uses compact **Previously** (all established history before this episode, compressed) and **This episode** (specific new developments, omit if none). Retain existing typography and compact two-column card footprint; no padding, invented developments or future spoilers. Keep one full-width places/things/themes card and exhaustive underlying character registry. Current-episode narrative must capture significant events and recurring developments from a full source pass, not just highlights. Episode 9 implementation and source audit remain outstanding.


### Separate universe casts — 28 November 2026
Museum character cards exclusively track Museum-world people; Spectral Speculations cards exclusively track Maude-world characters. Discussing a Maude-world character in Museum research does not make them Museum cast. Marilyn Goodman belongs only to Maude's world. Apply the rolling up-to-ten selection separately, with compact Previously / This episode entries; omit empty entries rather than fabricate. Episode 9 implementation committed and page readback verified (seven Museum and ten Maude cards; existing CSS unchanged). Full source relevance audit and rendered height verification remain pending.


### Unified character descriptions — latest override
Use one compact cumulative description per character, naturally incorporating current episode developments into established history. No Previously / This episode labels or separate entries within cards. Retain dynamic selection of up to ten per universe based on current and preceding four episodes, strict universe separation and existing compact styling. Episode 9 updated and repository verified; live visual QA pending.


### Character inactivity and flexible roster size — latest override
A character may drop out of the visible tracker after three consecutive episodes without a mention (including the current episode). Do not retain inactive characters merely to fill eight or ten boxes. No minimum card count; maximum ten per universe remains. Preserve their cumulative history in the underlying registry and restore it when they become relevant again. Maintain separate universes, approximately 30 words of readable prose where supported, and existing compact styling. This supersedes any requirement to fill the roster or retain characters solely because they appeared in the preceding four episodes. Episode-by-episode source audit required before retrospective removals.


### Dedicated diary panel — latest override
When new recovered diary material appears, insert The Diary of Maude Flanders immediately after Spectral Speculations and before Literary Essay. Use 50–100 words of episode-specific prose, retaining dates, page numbers, revelations and uncertainties. Treat the diary as speculative Maudecast mythology; no invented entries or empty panels. Keep diary-specific detail out of the Mauditorium featured discoveries where duplicated. Purple panel with gold border and heading. Retrofitted Episodes 7–9 using existing published episode narratives; repository verified, source/audio and live visual QA pending.


### Episode-specific sponsor credits — latest override
Sponsor plaques list only sponsors explicitly credited or introduced as sponsors in the current episode. Never roll over previous credits automatically; a passing reference does not qualify. Recurring sponsors must be independently supported by that episode's source. If none, use the existing no-sponsor convention. Preserve the approved gold plaque design. Audit Episodes 1–9 against their own transcripts before removing or adding credits.


### Transcript framing — 29 November 2026
All episode pages must frame the complete Full Transcript panel with a 2px solid orange (#f47c24) border, retaining existing panel spacing, content and controls. Retrofitted Episodes 1–9 and verified repository markup; live visual QA pending.


### Approved visual master — Episode 9, 29 November 2026
User approved the current Episode 9 layout (episode-009.html, content SHA 0a0fe9a685bc14da57428a079518e388d9bd22b2) as the visual template for subsequent episodes, superseding Episode 8 as visual reference. Preserve the existing header, video, section navigation, Museum Story, Spectral Speculations, diary when present (individual expanded entries and Canon Commentary), Literary Essay, Mauditorium, Sponsors, Full Transcript (2px orange border), The Canon Question (pale-blue border), and footer in that order. Preserve the purple/cream/gold/orange palette and existing responsive layout. Visual approval does not certify transcript attribution, punctuation, source accuracy or live/mobile QA; those remain separate checks. Do not copy Episode 9 content into future episodes.


### Shared ribbon navigation — 29 November 2026
User approved a compact version of the main interior pale-blue cartoon ribbon for episode and season review navigation. Shared `mf-ribbon-nav.js` reuses the exact SVG scroll paths from inside.html, with season and episode selectors and Previous / Museum / Next links; only catalogued pages are listed. Episodes 1–9 script references committed and readback verified. Existing page content retained. Season 1 review is linked in the catalogue but its HTML returned empty through the connector (including base64), so integration on that page remains outstanding; do not overwrite it. Live browser rendering and interaction tests outstanding. Future seasons extend the shared catalogue.


## Approved episode navigation — 2026-11-29
Supersedes earlier blue/shared-script ribbon design. Compact orange scroll (#ffa43b face, #df852e ends), black cartoon lettering using museum font stack, S. 1 and Ep. N selectors with no visible arrows or boxes. No Previous/Museum/Next links in ribbon. Static HTML below video before section navigation and again before footer. Episodes 1–9 repository readback verified; browser interaction and season review page remain unchecked. Episode 9 visual approved by user.


## Final approved episode heading — 2026-11-29
Supersedes below-video placement in preceding navigation rule. Episode 9 is the user-approved reference. Replace the episode kicker with the compact orange S. N / Ep. N selector ribbon, horizontally centered and straddling orange header/dark purple boundary. Center episode title and introductory In which… sentence; retain left-aligned reading sections and bottom ribbon. Retrofit episodes 1–9. Repository readback verified; live interaction and responsive alignment across all pages remain untested.


Season review navigation (2026-11-29): approved orange S. 1 / Review selector ribbon centered across the review header panel's upper border and repeated at the bottom. All existing review content and embedded artwork retained. Full blob readback verified; live visual alignment and interaction pending.


## Website audit checkpoint — 4 December 2026

Repository audit performed against the current `main` source and the latest GitHub Pages deployment.

### Verified
- Latest site commit at audit start: `80d3b263167077b9bb9c73e5a0ce8a19eec4f79f` (4 Dec 2026 12:47 UTC).
- GitHub Pages build/deployment for that commit completed successfully (run `47337513330`, conclusion `success`, 12:47:47 UTC).
- Root, museum entrance, interior menu, bookshop, Comedy Annex, episode pages 001–009, season 01 review, sitemap and design/continuity/editorial source files are present in the repository.
- The museum entrance links the wig hotspot back to the orange homepage and the door hotspot to `inside.html`; fallback text exists if the museum artwork fails to load.
- The interior links to Episodes, Museum, Bookshop and Comedy Annex. Characters, Theme Park, Database and Lore are explicitly marked Coming soon and are not falsely presented as working destinations.
- Bookshop contains two titles and four Amazon edition links, with cover image slots and the site's orange/cyan scroll visual language.
- The sitemap has now been updated to include `bookshop.html` and `showcase.html`; repository readback confirms both URLs are present. The Pages workflow for the final audit commit (`dfe2deeb543d9c6cee072b76a61e8e5876c016d1`) completed successfully (run `47338635450`, conclusion `success`, 12:55:09 UTC).

### Audit findings / next actions
1. **Public visual QA remains open.** The Pages workflow succeeded, but the live Pages URLs could not be independently rendered in this audit environment. Do not equate a successful build with a verified visual inspection. Check desktop and narrow mobile rendering, including the museum artwork, banner text, cover thumbnails and scroll labels.
2. **Sitemap update committed:** `bookshop.html` and `showcase.html` are now included in `sitemap.xml`. Verify the Pages deployment and live sitemap after the workflow completes.
3. **Bookshop:** confirm both cover images actually load in the live page and visually match the correct editions; verify each of the four Amazon destinations and marketplace-specific price/availability. Current source URLs and links are present, but remote image delivery and live destinations have not been independently checked.
4. **Episode archive:** only pages 001–009 exist at repository root. Do not create placeholder links for later episodes. Add new episode pages only after their own publication gates are met.
5. **Navigation:** retain the current Coming soon treatment for Characters, Theme Park, Database and Lore until real pages exist. The next meaningful development is to populate these from the cumulative continuity/canon records, not to turn them into empty shells.
6. **Visual consistency:** current source uses burnt-orange variants (`#d94700`, `#ff7900`) and generic system fallback typefaces. Compare the deployed result against the approved mock-up and exact original Maudecast artwork before adjusting colours or typography; do not make speculative cosmetic changes.

### Status
Source audit complete; the pre-audit Pages build succeeded, and the sitemap correction is committed and read back from `main`. The final Pages workflow completed successfully (run `47338635450`, conclusion `success`). Website is **not yet at full Bible standard** because live responsive/visual QA, remote cover validation and the next real archive destinations remain outstanding. Next execution step: verify the new deployment, then perform live asset/link checks and a visual desktop/mobile pass before changing layout.


## Characters index — implementation checkpoint (4 December 2026)

- New page: `characters.html`, linked from the Characters ribbon on `inside.html`.
- Searchable, client-side index with free-text search and universe filters; responsive two-column cards on desktop and one column on narrow screens.
- Reuses the orange Maudecast field, pale-blue ribbon artwork, black outlines, hand-lettered headings and hair-logo return link.
- 24 initial character records are separated into Maudecast Museum and Maude's world. Flawed Manders is treated as a rival operation, not a person, and is excluded. Cards expose relationships, evidence notes, aliases/uncertainties and links to indexed episode pages.
- `sitemap.xml` includes the new Characters page.
- The initial database is explicitly scoped to existing Episode 1–9 page files and the retained historical Bible evidence; Episode 6 remains provisional/unpublished. It is not represented as a complete 12-season archive extraction.
- Stable record IDs and evidence limitations are documented in `MFIMDB-CONTINUITY-GUIDE.md`.

**QA still required:** verify the latest Pages workflow, then test live search, universe filtering, episode links, keyboard operation, mobile card layout and visual alignment against the approved ribbon mock-up. Do not mark the page fully approved until those checks pass.


### Initial deployment verification — 4 December 2026
The final Characters-index source and Bible checkpoint commit `97ebe5fee13addd973711d892e02843b21527755` passed the GitHub Pages build/deployment workflow: run `47339701652`, conclusion `success`, completed 13:02:04 UTC. Repository readback confirms 24 unique character IDs, active search input and universe filter controls, the Characters link in `inside.html`, and the sitemap entry. Static source checks pass. Actual browser interaction, deployed visual inspection and responsive QA remain outstanding because the live page could not be rendered in the available inspection environment.



## Archive-wide Characters index expansion — 4 December 2026

- Public `characters.html` expanded from 24 to 89 working records: the original 24 plus 65 candidates extracted from the S12 cumulative THEN/NOW register after five overlaps were matched.
- The 65 new records are labelled `S12 register candidate — primary-source audit pending`. Their first appearance is intentionally not assigned; each links to the source register. This prevents a cumulative status list from being mistaken for episode-level evidence.
- The first group is now labelled Maudecast Universe to cover the Museum, WWP, Salt Circle, Space Heaven and Manyverse, not just Museum employees. Maude's world remains a separate universe/filter.
- Search includes the new candidates' names, register summaries, aliases (where supplied), relationships and evidence notes.
- `CHARACTER-EXTRACTION-LEDGER.md` inventories the 14 logical core volumes, separate S12 Volume 3 supplement, supporting character registers, source-quality cautions and next audit checkpoint.

**QA and provenance gate:** confirm the latest Pages deployment; test free-text search, universe filters, empty episode-reference handling, register-source links, keyboard access and mobile layout. The 65 provisional entries must remain visibly provisional until primary episode sources are reconciled. Next data pass: Seasons 1–3 with episode/page-level provenance.


## Season 1–3 audit micro-batch 1 — 4 December 2026
The working Characters index now has 91 records. Two provisional S3 Maude backstory candidates (Ruth and Ralph Tonks) were added with source links; Janis Hooublah is now the canonical display spelling based on repeated S1–S3 archive notes, with Hublar/Hubler variants unresolved. Marilyn Goodman and Helen Lovejoy have S1 as their earliest indexed archive mention. These records are clearly marked provisional where based on development notes rather than verified audio. Search/filter/source-link handling is retained.


### Deployment and roster verification — 4 December 2026
The expanded Characters page commit `73dfd9f47c4cdb29359f9678064f72240e51bfc6` passed GitHub Pages workflow run `47343834451` (build, deploy and report-build-status all successful). Repository readback confirms 91 unique stable IDs, 65 S12-register candidates with `first:null` and explicit provisional status, plus two S3 backstory candidates. Search, universe filters, source-register links and empty-episode handling are present in source. Browser interaction, visual/responsive QA and audio/page-level verification remain outstanding.


## S1–S3 primary archive audit — 4 December 2026
The public index now has 18 of 65 imported cumulative-register candidates anchored to S1–S3 primary archive material, with global episode links and source-PDF links. The updated records distinguish archive mentions from performed appearances and preserve unresolved aliases (Rod/Roc; Debbie 78/Hotpants Hooligan; Anton Weegibo/Weegiebo/Weegibag; Captain Shookblogs/Shookvlogs; Diane Sharpeye/Sharpey-Sharpeye; Erggun/Urgun/Hourgun Scuurp). Jacques Derrida is explicitly a quotation/reference, not a confirmed performed character. 47 candidates remain unanchored in this pass. Keep first-appearance labels as archive mentions, not screen appearances. Next: reconcile remaining 47 and broader S1–S3 episode cast lists before S4–S5.


## 5 December 2026 — user-directed priority pivot
Freeze encyclopedia extraction at 91 records, 60/65 imported candidates anchored or provisional; five register-only. No further exhaustive audit unless needed for publication. Prioritize newcomer viewing, books and original comedy showcase. Inside page now leads with three direct routes (Comedy Annex, Bookshop, official YouTube channel) and short introductory copy, retaining approved orange ribbons and existing museum links. Homepage retains wig entrance with discreet direct access links. Next improve showcase presentation and verify live mobile/desktop, book cover and purchase links. No claim of traffic or sales uplift. Source changes verified by readback; deployment pending.


## 5 December 2026 — Comedy Annex showcase
Rebuilt showcase.html in approved orange/cyan ribbon visual language; six existing Episode 100 excerpt links and time ranges preserved; clear newcomer introduction, collaborator LinkedIn and YouTube routes, responsive card layout. Source readback verified at 554831d1866489bb8b3e805789e164ae2593c108. Previous navigation deployment 47364029065 succeeded. Excerpts are timestamped links, not standalone clips; playback continues. No new showreel asset, visual browser QA or playback verification. Next prioritize actual playable standalone showreel and book cover verification rather than lore extraction.


## CA$H — Statman John mug promotion (12 December 2026)
CASH-002 public product: https://oleary1599-shop.fourthwall.com/products/statman-john-mug . Homepage quick link and interior existing-style ribbon added, commits ab891814c4910d2761ce0c19ee1744fdd69c8b4a and d2304f3d5f4a26afef4f5eb423aabe931cc6fdd6. Exact source readback and preservation verified; live rendering pending. Brendan approved the 'STATMAN JOHN HAS BEEN MUGGED' advert for project Facebook and Patreon; publication not verified. Personal Facebook excluded. Standing CA$H policy: zero expenditure; omit routine repetition.


## CA$H analytics checkpoint — 12 December 2026, 22:47 JST
Fourthwall dashboard directly read: Dec 6–12 orders 0, profit USD 0. Google Analytics property Fourthwall - oleary1599 connected; measurement ID G-ZLNMHJLZ45. User opened CASH-002 product page; screenshot then confirmed one active user in Japan in last 30 minutes, consistent with test visit. Visitor collection operational; purchase-event and conversion reporting not yet verified. Dashboard: https://admin.fourthwall.com/store/oleary1599/analytics/overview/ . Facebook and Patreon publication remain pending.


## Facebook launch — 12 December 2026
New dedicated Maudecast Facebook page created by Brendan, browser URL verified: https://www.facebook.com/themaudecastextendeduniverse/ . Supersedes prior assumption of an existing page. Personal Facebook excluded from promotion. CASH-002 approved advert publication pending.


## CASH-002 Facebook publication — 12 December 2026
User screenshot of Facebook Creator Dashboard Content Library confirms STATMAN JOHN HAS BEEN... published at 23:17 JST with mug thumbnail. Initial views, viewers, engagement and follows all zero. Page https://www.facebook.com/themaudecastextendeduniverse/ . Individual post permalink and full published text not independently verified. Patreon publication remains pending.


## Facebook website integration — 12 December 2026
Official Facebook page linked from homepage quick navigation and museum interior footer beside LinkedIn. Commits a1af44794502465b7b127f205318b8c46eb1ee77 and 08900359fee1b1a72d0a572da1223b31d7766fd9. Exact source readback and preservation of previous content verified. Live deployment and responsive rendering not yet checked. Next: Patreon promotion and original comedy clips.


## 17 December 2026 — CEO diary restoration override
Reproduce recovered Maude diary readings in first person as fully and faithfully as the source permits, rather than expanding them into summaries. No arbitrary word limit. Preserve voice, dates, page numbers and sign-offs; punctuation and securely supported recognition corrections only. Mark unclear wording with [unclear] or [unclear passage]; never invent missing text. Separate Canon Commentary from the entry; distinguish Maudecast mythology from Simpsons canon. Apply retrospectively to Season One (episodes 1–9). Preserve source transcripts and other panels. Working-transcript restorations remain provisional until audio checked. This supersedes summary and 50–100-word rules.
