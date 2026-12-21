# Game section: GPT design review (2026-12-21)

GPT was run through the Codex CLI, prompted as a front-end, UI and UX expert, and given full-page screenshots each round.

## Round 1: 8.2/10, no sign-off

- Feature screenshots rendered as tall crops. Fixed with `height: auto` on the 16:9 images.
- Hero copy: the eyebrow now says "metal detecting", a supporting line was added, and the second button reads "Watch gameplay".
- A phone-perks line was added under the platform chips.
- A closing call to action was added: "One more shore?"
- The landing nav is now Game · Gameplay · Support · Privacy.
- The AI-tools note is now plain text. The safety note stays a callout.
- The privacy page gained a retention section for support emails and survey answers.

## Round 2: 8.5/10, no sign-off

- The "broken icon" GPT reported was a capture taken before a lazy-loaded image arrived. The icon was also added above the closing call to action.
- The demo is described as a download, not a browser game.
- "On phones:" perks line.
- Touch-controls sentence.
- Features reordered.
- Video poster and play on click.
- Darker link color (about 5.9:1).
- Privacy page: a "How I protect your information" section.

## Round 3: 9.3/10, SIGN-OFF: YES

- Browser-demo references were removed from the privacy page.
- Offline card copy changed.
- Hero spacing adjusted.
- `text-wrap: balance` added to headings.

## Left on purpose

- No notify-me form, because there is no mailing list.
- Arcade marquee contrast unchanged.
- Nav on the policy pages keeps Terms.
- No jump links on the privacy page.

## Claude's own checks

- Desktop island: the Games pin sits on the arcade.
- Mobile (375 wide): no horizontal scroll, no broken images, and the hero art shows in full above the text.
- Site tests: 9 of 9 pass, including a new Games test.
