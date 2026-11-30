# Turning references into SwiftUI

Most references are screenshots of iOS apps or Dribbble-style iPhone shots. Read them as a set of measurable decisions, then rebuild with native components so the result feels like a real iOS app rather than a picture of one.

## Read the screenshot like a spec

On an iPhone screenshot, 1pt ≈ width_px / 393 (iPhone 15/16 Pro width). Estimate before coding:

- **Margins**: most polished apps use 16–20pt side insets; cards inside lists often 12–16pt padding.
- **Spacing rhythm**: look for a repeating unit (4 or 8pt). Use it everywhere via constants.
- **Corner radius**: cards 16–24pt, buttons either 12–14pt or full capsule. Use `.continuous` corners — iOS apps almost always do.
- **Type**: map to Dynamic Type styles (`.largeTitle`, `.title2`, `.headline`, `.subheadline`, `.footnote`) and adjust weight/design (`.rounded`, `.serif`) rather than hard-coding point sizes, so text scales.
- **What's pinned**: CTAs pinned to the bottom go in `.safeAreaInset(edge: .bottom)`, not in the scroll view.

## Pattern → SwiftUI

| Seen in reference | Build with |
|---|---|
| Bottom-pinned primary CTA | `.safeAreaInset(edge: .bottom) { Button… .buttonStyle(.borderedProminent).controlSize(.large) }` |
| Segmented pill toggle (Annual / Monthly) | `Picker(...).pickerStyle(.segmented)` or a custom capsule with `matchedGeometryEffect` for the sliding thumb |
| Stacked feature rows with icons | `VStack(alignment: .leading, spacing:)` of `Label` with custom `LabelStyle` |
| Trial timeline (Today → day 12 → day 14) | `HStack` of icon column + text, a thin `Rectangle` connector behind the icons |
| Card carousels | `ScrollView(.horizontal)` + `.scrollTargetBehavior(.viewAligned)` + `.containerRelativeFrame` |
| Bottom sheets / drawers | `.sheet` with `.presentationDetents([.medium, .large])` and `.presentationCornerRadius` |
| Settings lists | `Form` / `List(.insetGrouped)` with `Toggle`, `LabeledContent`, `NavigationLink` |
| Onboarding pages | `TabView(selection:).tabViewStyle(.page)` or a custom step state with transitions |
| Glass / blurred panels | `.background(.ultraThinMaterial, in: .rect(cornerRadius:))` |
| Big hero number / stat | `.font(.system(size:, weight:, design: .rounded)).monospacedDigit()` + `.contentTransition(.numericText())` |
| Micro-interactions (bounce, press) | `.sensoryFeedback`, `.symbolEffect(.bounce)`, `.scaleEffect` on press with `.spring` |

## Keep it native

- Respect light and dark mode — derive colors from a small palette in the asset catalog or `Color` extensions, never hard-coded white/black backgrounds.
- Use SF Symbols in place of custom icon art where the reference uses simple glyphs.
- Hit targets ≥ 44pt even when the reference draws small controls.
- Nate tests on an iPhone Duo (foldable). Avoid fixed widths; use flexible layouts, `ViewThatFits`, and `containerRelativeFrame` so screens work both folded and unfolded.
