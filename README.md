# Android Notifications

The Android notifications submod adapted for the Android port of **Just Natsuki (JN)** (originally based on [MAS-AndroidNotifications](https://github.com/The-Encoders-Club/MAS-AndroidNotifications) by The Encoders Club).

Natsuki sends you notifications on your phone (with her tsundere personality across all **9 affinity tiers**: `ruined`, `broken`, `distressed`, `upset`, `normal`, `happy`, `affectionate`, `enamored`, and `love`) when:
- you say goodbye to her (going to class, studying, work, going out, eating, sleeping, chores, playing games, taking an extended leave, or generic farewells) and you take a while to come back,
- a special date arrives (Christmas Eve, Christmas, New Year's Eve, New Year, Valentine's Day, Easter, Halloween, Natsuki's birthday on July 30, your birthday, and anniversaries/milestones),
- you open **Monika After Story**, **TikTok**, **YouTube Music**, **Facebook**, **Messenger**, **Apple Music**, **Telegram**, or **WhatsApp** while the game is in picture-in-picture mode or a floating window (`Affectionate+`).

**It only does something in an Android build of Just Natsuki with `jn_notifications` support** (from the `android` branch). On PC — or on builds where `jn_notifications` is not included yet (such as the base `spanish` branch without `android` merged) — the submod installs cleanly and stays quiet: the settings window shows a note and its controls are disabled.

---

## Requirements

- An Android build of Just Natsuki that includes the core notification framework (`jn_notifications.registerFarewellNotification`, `jn_notifications.registerHolidayNotification`, and `jn_notifications.display`), `jn_plugins`, and `jn_activity`.
- The notifications permission for the app.
  - For scheduled farewell and holiday notifications to trigger, keep **Reminders** (`_jn_notify_scheduled`) enabled in Just Natsuki's **Preferences -> Notifications**.
  - For background app reactions, also enable **Activities** (`_jn_notify_activity`) in Just Natsuki's **Preferences -> Notifications** and tap **Permissions** in Android Notifications settings to grant usage access.

---

## Installation

1. Copy the `Android Notifications` folder into the `game/submods/` folder of your Just Natsuki installation.
   - On Android the folder is `Internal storage/Just Natsuki/game/submods/`.
   - On PC it is `DDLC/game/submods/`.
2. It has to end up like this:
   ```text
   game/submods/Android Notifications/
   ├── android_notifications.rpy            (submod logic, settings UI, and hooks)
   ├── android_notifications_messages.rpy   (Natsuki tsundere messages across all 9 tiers)
   ├── notif/                               (Natsuki's 512x512 notification avatars, PNG)
   └── tl/
       └── spanish/
           └── android_notifications_es.rpy (Latin American Spanish translation)
   ```
3. Open the game. In **Extras -> Android Notifications** (or **Notificaciones de Android** in Spanish) you can choose how long Natsuki waits before texting you and toggle optional features.

The first time it runs, the submod creates a `config.json` file in its folder with your settings. You do not need to edit it by hand.

### Updating

- Download or copy the updated `Android Notifications` folder over the existing one, overwriting `.rpy` files (and any updated files in `tl/` and `notif/`). Your settings (`config.json`) are kept.
- Delete any leftover `.rpyc` files if updating from an incompatible version and restart the game.

### If something looks wrong

- **The Extras menu does not show "Android Notifications":** Check that `android_notifications.rpy` is directly inside `game/submods/Android Notifications/` (not nested inside an extra duplicate folder or left outside `game/submods/`).
- **The settings window says notifications only work on Android or that your build lacks support:** You are either running on PC or on a Just Natsuki build without `jn_notifications` (`origin/android`) merged yet.
- **Duplicate translation error when launching in Spanish:** Make sure `android_notifications_es.rpy` is only located inside `game/submods/Android Notifications/tl/spanish/` and not duplicated outside `tl/spanish/`.

---

## Settings

Open **Extras -> Android Notifications** or, with Submod Updater Plugin installed, **Submods -> Android Notifications -> Settings**. On Android, **Permissions** opens the system usage access settings. Default values:

| Setting | Key in `config.json` | Default | Options |
|---|---|---|---|
| Going to class | `school_minutes` | 7 h | 3 to 8 h |
| Studying | `studying_minutes` | 2 h | 30 min to 4 h |
| Going to work | `work_minutes` | 8 h | 4 to 10 h |
| Going out | `going_out_minutes` | 30 min | 15 min to 2 h |
| Going to eat | `eat_minutes` | 25 min | 15 to 60 min |
| Wake up time | `wake_up_minutes` | 6:00 | 5:00 to 10:00 |
| Other farewells | `interactive_minutes` | 3 h | 15 min to 3 h |
| Time between follow-ups | `followup_seconds` | 30 s | 15 s to 3 min |
| Follow-ups after you reply | `followups_enabled` | on | on / off |
| Holiday notifications | `holidays_enabled` | on | on / off |
| Extra app reactions | `app_reactions_enabled` | on | on / off |

When you open the game, pending farewell notifications are cancelled. Special dates are only cancelled if it is that very day.

### Test mode (development only)

If you set `"test_mode": true` in `config.json`:
- minute-based delays count in seconds instead of minutes,
- wake-up delay (`farewell_option_sleep`, `farewell_night_good_night`) becomes `60` seconds,
- extended leave delay (`farewell_option_extended_leave`) becomes `120` seconds,
- extra app cooldown (normally 15 minutes per app) is bypassed.

Holiday reminders keep their real dates in both modes.

It is not shown in the in-game settings screen. **Leave `"test_mode": false` (or remove the edit) for normal use.**

---

## How it works (short version)

- Timed non-interactive notifications (`farewell_option_school`, `farewell_option_work`, `farewell_option_going_out`, `farewell_option_eat`, `farewell_option_sleep`, `farewell_night_good_night`) are scheduled when you leave and open Just Natsuki when tapped.
- Interactive farewells (`farewell_option_studying`, `farewell_option_chores`, `farewell_option_play`, `farewell_option_misc_activity`, `farewell_option_extended_leave`, plus positive/neutral generic `farewell_*` labels) include a **Reply** button and optional chained follow-up messages.
- Low-affinity generic farewells (`farewell_upset_distressed_*` and `farewell_broken_ruined_*`) are deliberately non-interactive to fit Natsuki's guarded/upset mood at those tiers.
- Extended leave (`farewell_option_extended_leave`) schedules a 24-hour check-in ping (`120` seconds in `test_mode`).
- `alarm=True` is enabled for long absences (class, studying, work, sleep) and special dates so aggressive battery savers (such as MIUI) do not silence notifications while the screen is off.
- The submod checks for these eight apps every minute through `jn_plugins.registerTimeCheckAction`, with a 15-minute cooldown per app. JN already recognizes Monika After Story (`com.tec.monikaafterstory`). This submod supplies its notification messages.
- The preferences of this submod are stored in `config.json` rather than `persistent`.
- When an avatar portrait in `notif/` (`natsuki_normal`, `natsuki_angry`, `natsuki_blushing`, `natsuki_bored`, `natsuki_embarrassed`, `natsuki_rousing`, `natsuki_sad`, `natsuki_wink`) is missing or unreadable, JN falls back cleanly to the app icon.

---

## Publishing a version (for maintainers)

1. Make a zip that contains the `Android Notifications` folder (with `android_notifications.rpy`, `android_notifications_messages.rpy`, `notif/`, and `tl/`; **without** `config.json`, `.rpyc`, `.rpymc`, or `.bak` files).
2. On GitHub, create a **Release** and attach that zip for manual extraction into `game/submods/`.

---

## Community & Credits

- Adapted for **Just Natsuki** from the original **MAS-AndroidNotifications** architecture by **The Encoders Club** ([The Encoders Club Discord server](https://discord.com/servers/the-encoders-club-1191061790835093564)).

---

## License

MIT. Copyright (c) 2026 The Encoders Club.
