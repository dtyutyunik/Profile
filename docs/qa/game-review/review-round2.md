# Round 2 — UX and design review

**This is a substantial improvement over round one.** The game now feels like a real indie title with its own identity, presented by a developer who cares about the experience. The connection to the portfolio is convincing, and the marketing proposition is considerably clearer.

I would keep the overall design direction. There are a few remaining issues before I would approve it for release, including one visible broken asset.

## 1. Overall assessment

| Area | Score | Verdict |
|---|---:|---|
| Five-second comprehension | 9/10 | Clear genre, premise and visual identity |
| Demo conversion | 8.5/10 | Compelling, accessible primary action |
| Mobile anticipation | 7/10 | Benefits are clear, excitement could be stronger |
| Visual design | 8.5/10 | Distinctive and polished |
| Portfolio consistency | 9.5/10 | Excellent continuity |
| Color palette | 9/10 | Cohesive and appropriate |
| Island arcade integration | 9/10 | Believable addition |
| Privacy page presentation | 9/10 | Professional and reassuring |
| Release readiness | 8/10 | Small but important fixes remain |

**Overall: 8.5/10.** Within reach of a 9+ without a redesign.

These scores reflect the supplied desktop screenshots. Mobile behavior, live interactions, video playback and production URLs remain unverified.

## 2. Does the visitor understand the game within five seconds?

**Yes.**

The hero now communicates four things almost immediately.

- **What it is** — a pixel-art metal detecting adventure.
- **What you do** — follow a signal, dig and discover something.
- **Why you might care** — unexpected discoveries and a family mystery.
- **How to try it** — a free demo on itch.io.

The strongest piece of copy on the entire page is:

> The beep gets faster. You dig. It's either a wedding ring or a bottle cap.

Keep this. It communicates the game's central pleasure, uncertainty, humor and personality in three short sentences. It makes me imagine playing.

The supporting line about six beaches and the great-uncle's mystery gives the experience a larger purpose.

The only remaining comprehension issue is that the hero illustration could initially suggest a narrative adventure or visual novel. The actual gameplay is a top-down exploration game. The eyebrow and gameplay CTA help bridge that gap, but I would give real gameplay slightly more prominence.

## 3. Does it make me want to play?

### Desktop — Yes

The primary CTA is prominent, the gold color communicates importance, and the offer has very little perceived risk.

The page also does a good job of gradually revealing depth.

1. Find treasure.
2. Return lost possessions or keep them.
3. Investigate a mystery.
4. Visit different cities.
5. Discover minigames.
6. Experience changing times of day.

That sequence makes the game feel considerably more substantial than a simple metal detecting simulator.

The **“A challenge in every city”** screenshot is particularly valuable. The footvolley scene demonstrates unexpected variety and visually interrupts an otherwise similar collection of beach screenshots.

### Mobile — Interested, but less convinced

The mobile proposition is genuinely attractive.

- First beach free
- One-time purchase
- No advertising
- Offline play
- No subscriptions
- No tracking

Those are strong selling points for a mobile game. However, the visual presentation currently gives them less importance than they deserve.

The phone version feels like a future distribution option. I would make it feel like a game specifically worth having on your phone.

You already have the material to do this through touch controls, vibration, left-handed mode and short beachcombing sessions.

I agree with the decision to skip a launch notification form. There is no need to introduce mailing-list infrastructure.

## 4. Does it look modern and fit the portfolio?

**Yes, particularly in the first viewport.**

The portfolio has a distinctive visual language, and the game page preserves enough of it to feel intentional.

| Portfolio element | Game page interpretation |
|---|---|
| Parchment background | Warm editorial sections |
| Forest green | Navigation, pricing and footer |
| Brass gold | Primary actions and accents |
| Georgia headings | Storytelling and section headings |
| Low-poly island | Pixel-art beach world |
| Destination-based navigation | Dedicated arcade identity |
| `dt.` monogram | Consistent authorship |

The transition from the quiet three-dimensional island to the saturated pixel-art beach works beautifully as a change in atmosphere.

The header is especially successful. The small `GAME DEV ARCADE` identity establishes that visitors have entered a particular part of Dmitriy's world.

### Where it still feels conventional

Below the hero, the page becomes somewhat predictable.

- Alternating full-width background colors.
- Six equally weighted feature cards.
- Four equally weighted benefit cards.
- Centered closing CTA.

These are effective patterns, but the lower half loses some of the personality established by the hero.

I would introduce one or two small, authentic game assets into the editorial sections. A pixel-art compass, collectible coin or detector signal would be enough.

Avoid adding elaborate scroll animations, another 3D scene or excessive decorative effects. The existing page has good restraint.

## 5. Does the palette work?

**Absolutely. Keep it.**

The warm parchment and deep forest green provide a sophisticated frame for the bright game artwork.

The combination works on three levels.

- The parchment evokes sand, postcards, old maps and travel journals.
- The forest green connects to the portfolio and provides visual rest.
- The brass gold connects directly to coins, treasure and discovery.

The dark green **“Free to start. Pay once.”** section is particularly effective. It creates a welcome change of rhythm after the screenshot grid and makes the monetization promise feel trustworthy.

The only color concern is the muted brown used for links on parchment in the privacy policy. I would measure its contrast and darken it if necessary.

I would not change the page to a predominantly blue tropical theme. There is already enough blue in the artwork.

## 6. Is the arcade believable on the island?

**Yes. The fifth building belongs there.**

The arcade succeeds because it follows the island's existing architectural rules while having its own personality.

What works particularly well:

- The striped awning connects it to the neighboring storefront.
- The colorful marquee distinguishes its purpose.
- The palm tree and coastal position reinforce the beach-game connection.
- The roofline and proportions feel consistent with the other buildings.
- The `05 Games` label follows the established interaction language.

The arcade also makes conceptual sense as a destination at the edge of the island. It feels like a place someone might discover after walking past the publisher and traveler buildings.

My only reservation is **visual crowding**. The arcade, travel pavilion, globe, neighboring roof and Games label compete within a small area. The arcade is slightly less immediately recognizable than Cinema.

A small adjustment to the label position and marquee visibility would finish it.

I would not move the entire building or enlarge the island.

## 7. Are the policy pages credible enough for Apple and Google?

### Privacy policy — Yes, visually and editorially

This is a very good presentation for an independent developer.

The strongest decisions are:

- Clearly identified game and developer.
- Visible effective date.
- Plain-language summary near the top.
- Comfortable reading width.
- Specific explanations of saved data and purchases.
- Separate treatment of website activity, surveys and email.
- Direct, visible contact information.
- No unnecessary legalistic language.

The dark green summary and contact blocks create a reassuring beginning and end to a long document.

### Store-review considerations

[Apple's App Review Guidelines, sections 1.5 and 5.1.1](https://developer.apple.com/app-store/review/guidelines/) require accessible contact information, an accessible privacy policy in the app and store metadata, and clear treatment of data retention and deletion.

[Google Play's User Data policy](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en) also requires disclosure of secure data handling procedures, developer identification, retention and deletion practices, and a publicly accessible privacy policy.

The supplied privacy page covers most of this well. I would strengthen the security and survey-retention language before submission.

One important distinction remains. The policy describes what the game does, but screenshots cannot establish whether the shipped builds, third-party dependencies and store privacy declarations match those statements.

**Support and Terms remain unreviewed.** Neither page appears in the supplied screenshots, so I cannot independently sign off on their content or presentation.

## 8. Prioritized fixes

### P0 — Fix before release

**1. Repair the broken app icon.**

The “A solo project” section visibly displays a broken image and exposed alternative text:

> The game's app icon: a compass.

This is the most obvious quality defect on the page. It is especially unfortunate in a section intended to establish the developer's credibility.

- Correct the image source, filename casing and deployment path.
- Use the actual app icon at 120 × 120 CSS pixels.
- Supply at least a 240 × 240 source.
- Preserve the existing rounded corners and shadow.
- Verify the image loads from the production URL.

**2. Clarify the available platforms and demo format.**

The privacy policy refers to a browser demo, while the hero associates the free demo with Windows and Mac. Visitors may be unsure whether they need to download anything.

Assuming the demo runs in the browser, use:

| Element | Replacement copy |
|---|---|
| Primary CTA | Play the free browser demo ↗ |
| Windows + Mac | Full game available on itch.io |
| iPhone + iPad | Coming to the App Store |
| Android | Coming to Google Play |

If the demo requires a download, use **“Download the free demo ↗”** instead and reconcile the privacy policy.

Keep the App Store review status out of customer-facing marketing copy.

**3. Complete the privacy and support readiness checks.**

Add a short **“How I protect your information”** subsection to the privacy policy, describing the security measures actually used for support correspondence and survey responses.

Also specify what happens to survey answers after the notification email is deleted. For example, if accurate:

> I delete your email address after sending the launch announcement. I retain survey answers without contact details to help guide future development.

On Support, ensure the first viewport includes the game name, a visible email address and a working contact action. Include purchase restoration instructions and save-file help.

### P1 — High-value improvements

**4. Make the mobile offer unambiguous in the hero.**

The current perks line can be interpreted as applying equally to desktop and mobile.

Replace it with:

> **On mobile:** First beach free · One-time unlock · No ads · Offline play

Increase its size slightly to approximately 14px and retain the gold color.

**5. Give mobile-specific gameplay its own selling sentence.**

In the dark green pricing section, immediately after the existing introductory paragraph, add:

> Sweep the sand with touch controls, feel the signal through optional vibration, and switch to left-handed mode whenever you like.

Then change the description beneath **“Plays offline”** to:

> Explore every beach without a connection after unlocking the World Tour.

Use that wording only if it accurately reflects offline purchase behavior.

**6. Make the gameplay video more inviting.**

The current native video controls cover a meaningful portion of the screenshot and the player initially looks like another static image.

- Use a poster frame showing an active discovery.
- Show a centered play affordance whenever the video is paused before first playback.
- Retain native controls during playback.
- Make “Watch gameplay” scroll directly to the player and initiate playback on user activation.
- Preserve the reduced-motion behavior.

The visitor should immediately understand that they can watch the game in action.

**7. Improve the feature grid's visual variety.**

Reorder the six cards as follows:

| First row | | |
|---|---|---|
| Detect and dig | A challenge in every city | Give things back |
| Follow the compass | Day, sunset, night | A world tour |

This brings the visually distinctive minigame into the first row and demonstrates the game's breadth earlier.

Keep the corrected 16:9 screenshots.

### P2 — Finishing touches

**8. Give the closing CTA a small piece of game identity.**

Place a genuine pixel-art collectible coin or compass, approximately 48–64px wide, centered above “One more shore?”

Keep the existing headline and button. The section has adequate breathing room for this addition.

**9. Improve the arcade's silhouette and label placement.**

Move the `05 Games` label approximately 20–30px upward or toward the right at the supplied desktop camera position, keeping it clear of the marquee.

Increase the marquee's local contrast slightly so the arcade reads more clearly from the overview camera.

Do not change the building's overall proportions.

**10. Check the bottom-of-page whitespace and link contrast.**

Both full-page captures show a substantial parchment area below the dark footer.

Determine whether this is a screenshot artifact or actual document overflow. If it exists in the rendered page, remove the excess height so the footer ends flush with the document.

Also measure the privacy page's gold-brown inline links against the parchment background. Target at least 4.5:1 contrast for normal-sized text.

## 9. What I would deliberately leave alone

- The hero headline and discovery-based copy.
- The pixel-art title treatment.
- The Georgia headings.
- The parchment, forest and brass palette.
- The simplified navigation.
- The upfront pricing explanation.
- The transparent AI disclosure.
- The safety callout.
- The absence of a mailing-list form.
- The island's overall composition.

These decisions are working. Another broad redesign would introduce unnecessary risk.

## Final verdict

**Design direction approved. Release approval withheld.**

The game page is attractive, understandable and commercially credible. It feels like a genuine extension of Dmitriy's personal world, and the game has enough independent personality to stand on its own.

The broken app icon is the clearest release blocker. Resolve it, reconcile the demo availability language, complete the privacy details, and verify the support experience.

I would not require another full visual redesign or a third comprehensive design round. A focused final QA pass should be sufficient.

SIGN-OFF: NO
