<a href="https://uemirhanselim.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <img alt="Emirhan Selim Uzun · Senior Flutter Developer" src="assets/header-light.svg" width="100%">
  </picture>
</a>

<p align="center">
  <a href="https://uemirhanselim.github.io"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-uemirhanselim.github.io-2563eb?style=for-the-badge&logo=googlechrome&logoColor=white"></a>
  <a href="https://www.linkedin.com/in/emirhanselimuzun-631078209/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"></a>
  <a href="mailto:uemirhanselim@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white"></a>
  <a href="https://medium.com/@uemirhanselim"><img alt="Medium" src="https://img.shields.io/badge/Medium-000000?style=for-the-badge&logo=medium&logoColor=white"></a>
  <a href="https://stackoverflow.com/users/16968554/emirhan-selim-uzun"><img alt="Stack Overflow" src="https://img.shields.io/badge/Stack_Overflow-F58025?style=for-the-badge&logo=stackoverflow&logoColor=white"></a>
  <a href="https://github.com/sponsors/uemirhanselim"><img alt="Sponsor" src="https://img.shields.io/badge/Sponsor-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white"></a>
</p>

### Hi, I'm Emirhan 👋

I've been building mobile apps for more than six years, mostly in Flutter, and I drop into Swift and Kotlin whenever the platform needs it.
I'm the primary mobile engineer at [Sporsepeti](https://apps.apple.com/tr/app/sporsepeti-tennis-padel/id1628877345), a tennis and padel app (4.3★ on the App Store). I was full time there from August 2025 and have been freelancing for them since October 2026. On the side I build my own apps and take them all the way to the store.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img alt="6+ years · 478 merged PRs at Sporsepeti · 4 apps on the App Store · 34 languages in a single app" src="assets/stats-light.svg" width="100%">
</picture>

## 📱 Apps I built and shipped on my own

Product, design, code, native layers, backend, subscriptions and the store pages. Store listings and screenshots in every language come out of my own scripts on the App Store Connect and Google Play APIs.

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/icons/dhikr-lock.png" width="56" align="left" alt="Dhikr Lock icon">
      <b><a href="https://apps.apple.com/app/id6818562757">Dhikr Lock</a></b><br>
      <sub>Flutter · Swift · Kotlin · ~45k lines</sub>
      <br clear="left">
      An app blocker for Muslims: before a distracting app opens, you get a verse, a hadith or a short dhikr.
      Screen Time shield and device-activity extensions plus a WidgetKit widget on iOS, a Kotlin AccessibilityService on Android, 85 test files.
      <br><a href="https://apps.apple.com/app/id6818562757">App Store</a> · <a href="https://play.google.com/store/apps/details?id=dev.uemirhanselim.dhikrlock">Google Play</a>
    </td>
    <td width="50%" valign="top">
      <img src="assets/icons/onyra.png" width="56" align="left" alt="Onyra icon">
      <b><a href="https://apps.apple.com/app/id6831313877">Onyra</a></b><br>
      <sub>Flutter · Firebase · Gemini · ~16k lines</sub>
      <br clear="left">
      A private AI dream journal. Say your dream out loud and get a reading and a painting of it in about a minute.
      The AI runs in TypeScript Cloud Functions on Vertex AI, while dreams stay in SQLite on the device. 34 languages, with a test matrix that renders every screen in each one.
      <br><a href="https://apps.apple.com/app/id6831313877">App Store</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/icons/habitfold.png" width="56" align="left" alt="Habitfold icon">
      <b><a href="https://apps.apple.com/app/id6827594811">Habitfold</a></b><br>
      <sub>Native iOS · SwiftUI · SwiftData</sub>
      <br clear="left">
      A calm habit tracker made for the foldable iPhone: unfold it and Today splits into two panes.
      StoreKit 2 subscriptions, a half-open Focus mode, 94 Swift Testing tests and zero third-party dependencies.
      <br><a href="https://apps.apple.com/app/id6827594811">App Store</a>
    </td>
    <td width="50%" valign="top">
      <img src="assets/icons/bakeworth.png" width="56" align="left" alt="Bakeworth icon">
      <b><a href="https://apps.apple.com/app/id6838745742">Bakeworth</a></b><br>
      <sub>Flutter · offline-first</sub>
      <br clear="left">
      Helps home bakers work out what a cake really costs, what to charge, and how to send the customer a quote.
      A pure-Dart costing engine with unit and density conversions, nested sub-recipes, labour, overhead and rounding. Works fully offline, in 16 languages.
      <br><a href="https://apps.apple.com/app/id6838745742">App Store</a>
    </td>
  </tr>
</table>

## 🎾 At Sporsepeti

<img src="assets/icons/sporsepeti.png" width="56" align="right" alt="Sporsepeti icon">

- **Challenge system (~19k lines).** I designed and built the Defi League challenge model end to end in two months: ticket checkout with 3-D Secure recovery, standings, a league group chat, score confirmation and disputes, campaign codes.
- **Opponent Finder (~25k lines).** The matchmaking module: filters, map view, city rankings with ELO changes, level-based matching and rescheduling with the opponent's approval.
- **Subscriptions.** I own RevenueCat in the app: Paywall v2, the rebuilt Subscription V3, pricing experiments and a Yearly Plus plan. 2.4k lines of legacy code removed along the way.
- **Releases.** I shipped every store release from v2.2.20 to v2.41 on GitHub Actions and Codemagic, added dSYM uploads to Crashlytics and moved iOS to Swift Package Manager.
- **Backend when a feature needs it.** Node/Express endpoints with tests and OpenAPI docs, a TypeScript Cloud Function for league tickets, Go changes in the ELO service.

The repository is private, so most of that work doesn't show up on this page.

## 🧩 Open source

**[social_story_share](https://github.com/uemirhanselim/social_story_share)**: a Flutter plugin for sharing to Instagram and Facebook Stories, WhatsApp, Telegram, X and SMS. Swift Package Manager on iOS, no CocoaPods. Sporsepeti uses it in production for match-result stories.

[![pub version](https://img.shields.io/pub/v/social_story_share?style=flat-square&color=2563eb)](https://pub.dev/packages/social_story_share)
[![pub points](https://img.shields.io/pub/points/social_story_share?style=flat-square&color=7c3aed)](https://pub.dev/packages/social_story_share/score)
[![monthly downloads](https://img.shields.io/pub/dm/social_story_share?style=flat-square&color=0ea5e9)](https://pub.dev/packages/social_story_share)

**[add_2_calendar](https://github.com/ja2375/add_2_calendar/pull/174)**: my fix for a method-channel Future that never completed on iOS 17 and later, merged in June 2026.

## 🛠️ What I work with

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=flutter%2Cdart%2Cswift%2Ckotlin%2Cfirebase%2Cgcp%2Cnodejs%2Cts%2Cgo%2Cnextjs%2Csqlite%2Cgithubactions%2Cxcode%2Candroidstudio%2Cfigma&perline=15&theme=dark">
  <img alt="Flutter, Dart, Swift, Kotlin, Firebase, Google Cloud, Node.js, TypeScript, Go, Next.js, SQLite, GitHub Actions, Xcode, Android Studio, Figma" src="https://skillicons.dev/icons?i=flutter%2Cdart%2Cswift%2Ckotlin%2Cfirebase%2Cgcp%2Cnodejs%2Cts%2Cgo%2Cnextjs%2Csqlite%2Cgithubactions%2Cxcode%2Candroidstudio%2Cfigma&perline=15&theme=light">
</picture>

<sub>Also: Provider · BLoC · GetX · go_router · RevenueCat · StoreKit 2 · FCM / APNs · Codemagic · Vertex AI / Gemini</sub>

## 🐍 A year of commits

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/uemirhanselim/uemirhanselim/output/github-snake-dark.svg">
  <img alt="Contribution graph being eaten by a snake" src="https://raw.githubusercontent.com/uemirhanselim/uemirhanselim/output/github-snake.svg" width="100%">
</picture>

---

<p align="center">
  Looking for a senior Flutter or mobile engineer, or need an app built?<br>
  <b><a href="mailto:uemirhanselim@gmail.com">uemirhanselim@gmail.com</a></b> · <a href="https://uemirhanselim.github.io">uemirhanselim.github.io</a>
</p>
