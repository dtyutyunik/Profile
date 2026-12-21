## Overall verdict

**This is a strong indie game landing page with a distinctive identity.** It feels like a real commercial game made by an independent developer, and it belongs within your personal brand.

I would keep the visual direction. The biggest opportunities are in gameplay presentation, conversion, and release readiness.

| Category | Score |
|---|---:|
| First impression | 9/10 |
| Five-second clarity | 7.5/10 |
| Demo conversion potential | 8/10 |
| Mobile anticipation | 6/10 |
| Visual design | 8.5/10 |
| Portfolio consistency | 9/10 |
| Policy page credibility | 9/10 |
| **Overall** | **8.2/10** |

## 1. Does it communicate the game within five seconds?

**Mostly, yes.**

Within five seconds, I understand that this is a sunny, pixel-art treasure-hunting adventure with a free demo.

What I don't immediately understand is that metal detecting is the central gameplay mechanic, that there are six destinations, and that there's a mystery connecting them.

Your current hook is excellent:

> The beep gets faster. You dig. It's either a wedding ring or a bottle cap.

It's charming, specific and memorable. Keep it.

The missing piece is a straightforward gameplay description immediately above or below it.

## 2. Does it make me want to play?

### Desktop — yes

The combination of the illustrated hero, oversized pixel logo, gold CTA and free demo creates a convincing invitation.

The wedding ring versus bottle cap line gives the game personality. The story about great-uncle Elias adds genuine intrigue.

However, the page currently sells the **fantasy of playing** more successfully than the actual experience of playing.

Your gameplay footage deserves significantly more prominence.

### Mobile — less convincingly

The phone version has several strong selling points buried halfway down the page.

- First beach free
- One-time purchase
- No ads
- No subscriptions
- Offline play
- Left-handed controls

These are compelling reasons to want a mobile game. Bring them closer to the hero.

Right now, mobile visitors see two coming-soon notices without a meaningful next action.

## 3. Does it look modern and fit the portfolio?

**Yes. The visual relationship between the two is particularly successful.**

The portfolio establishes the developer's identity. The game page introduces its own world while retaining that identity.

| Element | Assessment |
|---|---|
| `dt.` branding | Consistent and recognizable |
| Georgia headings | Warm, editorial and distinctive |
| Pixel-art logo | Excellent separation from the portfolio |
| Illustrated hero | Strong commercial appeal |
| Pill navigation | Clean and contemporary |
| Feature cards | The weakest visual component |
| Dark green section | Excellent visual rhythm |
| Footer | Appropriate and understated |

The page starts like a professionally illustrated indie game website. Further down, it starts feeling like a conventional product landing page.

The six-card grid is responsible for most of that transition.

I'd introduce more game-specific visual details through small pixel-art treasures, compass ornaments, map fragments or inventory icons. Keep these restrained.

## 4. Does the palette work?

**Absolutely. Keep it.**

| Color | Role | Verdict |
|---|---|---|
| Warm parchment | Reading surfaces, sand association | Excellent |
| Forest green | Brand identity, navigation, contrast | Excellent |
| Brass gold | Treasure, rewards, primary actions | Excellent |
| Ocean blue | Adventure, freshness, emotional contrast | Excellent |
| Muted sand | Section separation | Good, slightly muddy |

The blue hero against the parchment background is particularly effective. The gold CTA makes thematic sense and is immediately identifiable.

I would lighten the feature-grid background slightly, but I wouldn't change the underlying palette.

## 5. Is the arcade believable on the island?

**Conceptually, yes. Visually, I cannot sign it off yet.**

The supplied island screenshot shows an empty olive background where the entire 3D island should be. I can see the new `05 Games` navigation item, but no buildings.

I inspected the local implementation in `architecture.js`. The arcade includes a striped beach shack, marquee, arcade cabinet, treasure chest and metal detector.

That's an appropriate architectural concept for this world. A small boardwalk arcade provides a natural connection between the island and the game.

I would specifically verify:

- The building doesn't overpower the other four destinations.
- Its silhouette remains recognizable at overview zoom.
- The marquee remains legible without excessive signage.
- Its placement feels connected to the beach and pedestrian paths.
- The island reliably renders on initial load.

The missing island may simply be a screenshot capture timing issue. It still needs verification.

## 6. Are the policy pages credible enough for Apple and Google?

**Yes, from a design and content perspective.**

I also inspected the local Support and Terms HTML.

The Privacy page is particularly well executed. The readable column width, clear hierarchy, effective date, plain-language summary and direct contact information all communicate legitimacy.

### What's already strong

- Named, identifiable developer.
- Explicit game and platform coverage.
- Clear explanation of local storage.
- Purchase and restoration information.
- Third-party privacy links.
- Children's privacy section.
- Data deletion instructions.
- Visible contact information.
- Support FAQ covering refunds, saves and restoration.
- Terms covering licensing, ownership and safety.

### What still needs verification

Apple requires an accessible privacy policy in both the app and App Store Connect, along with working support contact information. [Apple App Review Guidelines, sections 1.5 and 5.1.1](https://developer.apple.com/app-store/review/guidelines/)

Google requires a publicly accessible privacy policy with developer identification, data handling disclosures, and retention and deletion information. [Google Play User Data policy](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en)

Your pages appear well positioned to satisfy these presentation requirements. However, I couldn't independently verify the deployed URLs through the web tool or confirm that the actual application behavior matches every privacy claim.

The main content gap is retention of optional support correspondence and survey responses.

## 7. Prioritized fixes

### P0 — Before sign-off

**1. Fix the gameplay screenshot cropping.**

This is the most obvious visual defect on the entire page.

The six feature images are displayed as tall portrait crops of landscape gameplay. Dialogue is cut off, HUD elements disappear, and the map loses important context.

Your CSS already specifies `aspect-ratio: 16 / 9`, but the HTML images have explicit height attributes. Override their rendered height.

```css
.feature img {
  display: block;
  width: 100%;
  height: auto;
  aspect-ratio: 16 / 9;
  object-fit: contain;
}
```

Keep the three-column desktop layout. Each screenshot should display at approximately 360 × 203 pixels.

This will also dramatically improve page length and scanning.

**2. Verify the missing island render.**

Capture a fresh screenshot after the Three.js scene has loaded and rendered. Test a cold load, refresh, and mobile Safari.

If the scene fails to initialize, display a static island fallback instead of leaving the background empty.

**3. Verify production support and privacy URLs.**

Confirm all three pages return HTTP 200 directly, including on refresh and in private browsing.

- `/games/treasure-hunter/support/`
- `/games/treasure-hunter/privacy/`
- `/games/treasure-hunter/terms/`

Confirm that the app's own privacy links and store declarations match these pages.

### P1 — Conversion improvements

**4. Make the gameplay proposition explicit in the hero.**

Replace:

> A PIXEL-ART BEACHCOMBING ADVENTURE

With:

> A PIXEL-ART METAL DETECTING ADVENTURE

Keep the existing wedding ring hook. Add a short supporting line:

> Explore six beaches, uncover lost treasures and solve your great-uncle's final mystery.

**5. Promote actual gameplay.**

Change the secondary CTA from:

> See the game ↓

To:

> ▶ Watch gameplay

Open the existing `dig-loop.mp4` in a larger, accessible video viewer with playback controls. Keep the inline clip in the story section.

Provide a pause control for autoplay and respect reduced-motion preferences.

**6. Give mobile visitors a reason to return.**

Add a visible line beneath the mobile platform availability:

> First beach free · One-time unlock · No ads · Play offline

While the apps are unavailable, add an optional:

> Notify me at launch

Use the existing survey only if its wording and consent match that purpose. Replace the notification action with official store links when available.

**7. Repeat the main CTA near the bottom.**

The desktop page is currently approximately 4,300 pixels tall, with only one prominent demo button at the top.

Add a closing section immediately before the footer.

> **One more shore?**
>
> Your detector is waiting.
>
> **Play the free demo on itch.io ↗**

### P2 — Polish and trust

**8. Make the navigation more useful for players.**

Change the landing page navigation from:

`Game · Support · Privacy · Terms`

To:

`Game · Gameplay · Support · Privacy`

Keep Terms in the footer and retain the existing navigation on the legal pages.

Legal information currently occupies half of your primary marketing navigation.

**9. Improve the AI disclosure presentation.**

Keep the disclosure and its transparency. Reduce the visual competition between the two gold-bordered notices in the creator section.

Use a simple text subsection titled **Development and tools**, followed by a separate, clearly visible safety notice.

The creator's story should remain the focal point.

**10. Complete the privacy retention disclosures.**

Add a brief subsection titled **Support emails and survey responses** explaining:

- What information you receive.
- Why you retain it.
- How long you retain it.
- How people can request deletion.

Use your actual retention practices. Also verify the optional survey's Google Forms settings against the published claims.

## What I would absolutely keep

- The illustrated beach hero.
- The pixel-art title treatment.
- The wedding ring or bottle cap hook.
- The warm parchment background.
- The dark green pricing section.
- The personal developer introduction.
- The plain-language privacy summary.
- The relationship between the portfolio and game branding.

These are the elements that give the project its identity.

## Final decision

I would approve the **creative direction, palette, branding and overall information architecture**.

I would hold production sign-off until the gameplay screenshot cropping is fixed, the island render is verified, and the production policy URLs are confirmed accessible.

You're close. This needs a focused polish pass, not a redesign.

SIGN-OFF: NO
