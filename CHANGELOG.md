# Changelog

All notable changes to Human Taxonomy are listed here. Versions follow semantic versioning:
a **major** version may only add or clarify (codes are never removed), a **minor** version adds codes,
and a **patch** fixes seeds and definitions.

## 1.0.0-rc.4 (2026-12-14)

### Changed: codes renumbered (one-time, before 1.0)
- **Social is now category 2.** 15A–15F became 2A–2F.
- Categories 2–14 each moved up one number: Brand 2→3, Media 3→4, Assets 4→5, Matter 5→6, Nature 6→7, Era 7→8, Theory 8→9, Persona 9→10, Event 10→11, Pursuit 11→12, Field 12→13, Technology 13→14, Feeling 14→15. Letters did not change, so 11D became 12D, 2K became 3K, and so on.
- The complete map from every rc.3 code to its rc.4 code is in `data/migrations/1.0.0-rc.4.yml`.
- Reserved gaps follow the new numbers: 4F, 9D, 10P, 12R.

From 1.0.0 on, codes are never renumbered.

## 1.0.0-rc.3 (2026-12-14)

### Changed (same release)
- Category 15 is named **Social** and is listed after 3 Media in taxonomy.json and the explorers. Its codes keep the 15 prefix.

### Added
- Category **15 Social**: 15A Social Platforms & Networks · 15B Creators & Influencers · 15C Content Creation · 15D Shows, Channels & Podcasts · 15E Online Communities & Social Use · 15F Memes, Trends & Virality
- New codes for online communities (15E) and memes (15F)

### Retired
- **3F Digital & Emerging Media** → 15D
- **9P Online Creators & Influencers** → 15B
- **11R Content Creation** → 15C

Seeds and definitions moved with them. The retired codes are reserved and will never be reused.

### Changed
- 2K no longer covers consumer social networks as places people use (now 15A); it still covers the companies

## 1.0.0-rc.2 (2026-12-14)

### Added
- Category **14 Feeling**: 14A Joy & Delight · 14B Love & Connection · 14C Awe & Wonder · 14D Nostalgia & Longing · 14E Sadness & Grief · 14F Fear, Anxiety & Suspense · 14G Anger & Frustration · 14H Calm & Comfort · 14I Bodily & Somatic Sensation
- Responsible-use guidance for Feeling codes in the README

### Retired
- **8D Somatic, Emotional & Felt States.** Emotion was filed under Theory; it now has its own category. 8D is reserved and will never be reused. Map 8D to the matching 14 code (bodily sensations to 14I).

### Changed
- `reserved` in taxonomy.json is now a list of `{code, note}` objects
- The build allows a published code to leave only when it is listed in `data/reserved.yml`

## 1.0.0-rc.1 (2026-12-14)

First public release candidate, based on the internal v.1 taxonomy.

### Added
- Category **6 Nature**: 6A Animals & Wildlife, 6B Plants & Trees, 6C Fungi & Microorganisms
- 5G Foods, Dishes & Ingredients · 8H Languages & Dialects
- 2B Retail & E-commerce Brands · 2F Financial Services & Fintech Brands · 2G Health, Pharma & Wellness Brands
- 3D Visual Art & Photography
- 9D Visual Artists & Designers · 9E Journalists & Commentators · 9L Explorers & Adventurers · 9M Military & Public Service Figures
- 10D Sporting Events & Competitions
- 11U Travel & Exploration · 11V Fashion & Personal Style · 11W Outdoor Adventure & Extreme Sports · 11X Fishing, Hunting & Foraging · 11Y Puzzles, Trivia & Brain Games · 11Z Nature Observation · 11AA Photography & Visual Art Practice · 11DD Volunteering & Community

### Changed
- Renamed 9A High-Skilled Professions, 9J Political Figures, 11BB Cars & Motoring, 11I Board, Card & Strategy Games, 11K Learning & Languages, 11T Fitness & Training
- Clarified definitions of 4D and 13G (holdings vs technology) and 11R (activity vs person, 9P)

### Fixed
- 36 seed terms, including the spelling of "cretaceous" (7C), duplicate seeds, and non-person seeds in Persona codes
