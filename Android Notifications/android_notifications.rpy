# -*- coding: utf-8 -*-
# Android Notifications submod for Just Natsuki
# Natsuki sends notifications on Android when the player leaves with a farewell,
# on holidays and birthdays, and when the player opens extra supported apps
# (while Just Natsuki is in PiP or a floating window).
#
# Settings are saved in config.json, next to this file.
# Messages are in android_notifications_messages.rpy.

init -990 python:
    if hasattr(store, "jn_submod_utils"):
        store.jn_submod_utils.Submod(
            author="The Encoders Club",
            name="Android Notifications",
            description=_("Natsuki sends you messages after you say goodbye and on special days. You can reply to some of them right from the notification. She can also react when you open certain apps while the game is in a floating window or picture-in-picture mode."),
            version="1.0.0"
        )

init -989 python:
    if hasattr(store, "sup_utils"):
        store.sup_utils.SubmodUpdater(
            submod="Android Notifications",
            user_name="The-Encoders-Club",
            repository_name="JN-AndroidNotifications"
        )

init -5 python in android_notifs:
    import calendar
    import datetime
    import io
    import json
    import os
    import easter
    import store

    #START: Paths
    def _findSubmodDir():
        """
        Finds this submod's folder, so it still works if the player renames or moves it.

        OUT:
            folder relative to the Just Natsuki folder (e.g. "game/submods/Android Notifications")
        """
        for filename in renpy.list_files():
            filename = filename.replace("\\", "/")
            if filename.endswith("/android_notifications.rpy") or filename.endswith("/android_notifications.rpyc"):
                return "game/" + os.path.dirname(filename)

        return "game/submods/Android Notifications"

    SUBMOD_DIR = _findSubmodDir()
    CONFIG_PATH = os.path.join(renpy.config.basedir, SUBMOD_DIR, "config.json")

    def getImage(name):
        """
        Gets the image_path of one of this submod's avatars if present.
        Returns None if the PNG hasn't been added yet so JN falls back to its app logo.

        IN:
            name - avatar name (e.g. "natsuki_wink")

        OUT:
            image_path relative to the Just Natsuki folder, or None
        """
        rel_path = "{0}/notif/{1}.png".format(SUBMOD_DIR, name)
        game_rel = rel_path[5:] if rel_path.startswith("game/") else rel_path

        if renpy.loadable(game_rel) or os.path.isfile(os.path.join(renpy.config.basedir, rel_path)):
            return rel_path

        return None

    #START: Config
    CONFIG_VERSION = 1

    # Setting -> default value
    DEFAULT_CONFIG = {
        "school_minutes": 420,
        "studying_minutes": 120,
        "work_minutes": 480,
        "going_out_minutes": 30,
        "eat_minutes": 25,
        "wake_up_minutes": 360,
        "interactive_minutes": 180,
        "followup_seconds": 30,
        "followups_enabled": True,
        "holidays_enabled": True,
        "app_reactions_enabled": True,
        # Testing only (not shown in settings): times count in seconds instead of minutes
        "test_mode": False,
    }

    # Setting -> values the player can pick
    CONFIG_OPTIONS = {
        "school_minutes": [180, 240, 300, 360, 420, 480],
        "studying_minutes": [30, 60, 90, 120, 180, 240],
        "work_minutes": [240, 300, 360, 420, 480, 540, 600],
        "going_out_minutes": [15, 30, 45, 60, 90, 120],
        "eat_minutes": [15, 20, 25, 30, 45, 60],
        "wake_up_minutes": [300, 330, 360, 390, 420, 450, 480, 510, 540, 570, 600],
        "interactive_minutes": [15, 30, 60, 120, 180],
        "followup_seconds": [15, 30, 60, 120, 180],
    }

    config = dict(DEFAULT_CONFIG)

    def loadConfig():
        """
        Loads config.json. Missing or invalid values use the defaults.
        """
        global config
        config = dict(DEFAULT_CONFIG)

        if not os.path.isfile(CONFIG_PATH):
            saveConfig()
            return

        try:
            with io.open(CONFIG_PATH, "r", encoding="utf-8") as config_file:
                data = json.load(config_file)

        except Exception as exception:
            jn_utils.log("Android Notifications could not load config.json, using defaults: {0}".format(repr(exception)))
            return

        if not hasattr(data, "get"):
            return

        for key, default in DEFAULT_CONFIG.items():
            value = data.get(key)
            if isinstance(default, bool):
                if isinstance(value, bool):
                    config[key] = value

            elif isinstance(value, (int, float)) and not isinstance(value, bool):
                config[key] = int(value)

    def saveConfig():
        """
        Writes config.json next to this file.
        """
        data = dict(config)
        data["version"] = CONFIG_VERSION
        temp_path = CONFIG_PATH + ".tmp"

        try:
            parent_dir = os.path.dirname(CONFIG_PATH)
            if not os.path.isdir(parent_dir):
                os.makedirs(parent_dir)

            with io.open(temp_path, "w", encoding="utf-8") as config_file:
                config_file.write(unicode(json.dumps(data, indent=4, sort_keys=True, ensure_ascii=False)))

            if os.path.isfile(CONFIG_PATH):
                os.remove(CONFIG_PATH)
            os.rename(temp_path, CONFIG_PATH)

        except Exception as exception:
            jn_utils.log("Android Notifications could not save config.json: {0}".format(repr(exception)))

    def toggleSetting(key):
        """
        Switches a True/False setting, saves it, and updates the notifications.
        """
        config[key] = not config[key]
        saveConfig()
        registerNotifs()
        _syncOpenNotifications()

    def cycleSetting(key, step):
        """
        Changes a numeric setting to the next (+1) or previous (-1) value,
        saves it, and updates the notifications.
        """
        options = CONFIG_OPTIONS[key]
        index = options.index(config[key]) if config[key] in options else 0
        config[key] = options[(index + step) % len(options)]
        saveConfig()
        registerNotifs()
        _syncOpenNotifications()

    def formatSetting(key):
        """
        Formats a setting value for the settings screen.
        """
        value = config[key]
        if key == "wake_up_minutes":
            return "{0}:{1:02d}".format(value // 60, value % 60)

        elif key == "followup_seconds":
            return "{0} s".format(value)

        elif value >= 60:
            if value % 60:
                return "{0} h {1} min".format(value // 60, value % 60)
            return "{0} h".format(value // 60)

        return "{0} min".format(value)

    # Settings shown as time pickers: (setting, label)
    TIME_SETTINGS = [
        ("school_minutes", "Going to class"),
        ("studying_minutes", "Studying"),
        ("work_minutes", "Going to work"),
        ("going_out_minutes", "Going out"),
        ("eat_minutes", "Going to eat"),
        ("wake_up_minutes", "Wake up time"),
        ("interactive_minutes", "Other farewells"),
    ]

    #START: Date & message helpers
    def _isValentines():
        """
        Checks if today is Valentine's Day.
        """
        today = datetime.date.today()
        return today.month == 2 and today.day == 14

    def _farewellMessages(category, valentines=True):
        """
        Gets the messages function for a farewell.
        """
        def _messages():
            if valentines and _isValentines():
                return MESSAGES["calendar_event"]
            return MESSAGES[category]

        return _messages

    def _foodMessages():
        """
        Picks breakfast, lunch, or dinner messages depending on the time of day.
        """
        if _isValentines():
            return MESSAGES["calendar_event"]

        hour = datetime.datetime.now().hour
        if 5 <= hour < 12:
            return MESSAGES["morning_food"]

        elif 12 <= hour < 18:
            return MESSAGES["noon_food"]

        return MESSAGES["evening_food"]

    def _delaySeconds(key):
        """
        Converts a time setting (in minutes) to seconds (in test mode, minutes count as seconds).
        """
        if config["test_mode"]:
            return config[key]
        return config[key] * 60

    def _secondsUntilWakeUp():
        """
        Gets the seconds until the next wake-up time (1 minute in test mode).
        """
        if config["test_mode"]:
            return 60

        now = datetime.datetime.now()
        wake_up = datetime.datetime.combine(now.date(), datetime.time(0, 0)) + datetime.timedelta(minutes=config["wake_up_minutes"])
        if wake_up <= now:
            wake_up += datetime.timedelta(days=1)

        return int((wake_up - now).total_seconds())

    def _extendedLeaveSeconds():
        """
        Gets the delay until Natsuki checks in after an extended leave farewell (24 hours, or 2 minutes in test mode).
        """
        if config["test_mode"]:
            return 120
        return 86400

    def _safeDate(year, month, day):
        """
        Builds a valid date in the given year, clamping Feb 29 to Feb 28 on non-leap years.
        """
        last_day = calendar.monthrange(year, month)[1]
        return datetime.date(year, month, min(day, last_day))

    def _addMonths(input_date, months):
        total_months = input_date.month - 1 + months
        year = input_date.year + total_months // 12
        month = total_months % 12 + 1
        return _safeDate(year, month, input_date.day)

    def _nextEaster():
        """
        Gets the next Easter Sunday after today.
        """
        today = datetime.date.today()
        candidate = easter.easter(today.year)
        if candidate <= today:
            candidate = easter.easter(today.year + 1)
        return candidate

    def _nextPlayerBday():
        """
        Gets the player's next birthday after today, or None if Natsuki doesn't know it yet.
        """
        bday_tuple = getattr(store.persistent, "_jn_player_birthday_day_month", None)
        if not bday_tuple:
            return None

        day, month = bday_tuple
        today = datetime.date.today()
        next_bday = _safeDate(today.year, month, day)
        if next_bday <= today:
            next_bday = _safeDate(today.year + 1, month, day)

        return next_bday

    def _nextAnniversary():
        """
        Gets the next relationship or first-visit anniversary milestone after today.
        """
        today = datetime.date.today()
        candidates = []

        # Official JN anniversary tuple or confession date tuple (day, month)
        for attr in ("_jn_player_anniversary_day_month", "_jn_player_confession_day_month"):
            date_tuple = getattr(store.persistent, attr, None)
            if date_tuple:
                day, month = date_tuple
                candidate = _safeDate(today.year, month, day)
                if candidate <= today:
                    candidate = _safeDate(today.year + 1, month, day)
                candidates.append(candidate)

        # First-visit milestones (1 week, 1/3/6 months, every year)
        first_visited = getattr(store.persistent, "jn_first_visited_date", None)
        if first_visited is not None:
            try:
                first_date = first_visited.date()
            except AttributeError:
                first_date = first_visited

            milestones = [first_date + datetime.timedelta(days=7)]
            milestones.extend(_addMonths(first_date, m) for m in (1, 3, 6))
            milestones.extend(
                _safeDate(first_date.year + y, first_date.month, first_date.day)
                for y in range(1, today.year - first_date.year + 2)
            )
            candidates.extend(m for m in milestones if m > today)

        return min(candidates) if candidates else None

    #START: Registration
    # (farewell label, messages category, delay setting, image, alarm, is_interactive)
    TIMED_FAREWELLS = [
        ("farewell_option_school", "school", "school_minutes", "natsuki_bored", True, False),
        ("farewell_option_studying", "studying", "studying_minutes", "natsuki_bored", True, True),
        ("farewell_option_work", "work", "work_minutes", "natsuki_wink", True, False),
        ("farewell_option_going_out", "going_out", "going_out_minutes", "natsuki_normal", False, False),
    ]

    # (farewell label, messages category, image, is_interactive)
    GENERIC_FAREWELLS = [
        ("farewell_option_chores", "chores", "natsuki_angry", True),
        ("farewell_option_play", "play_game", "natsuki_embarrassed", True),
        ("farewell_option_misc_activity", "misc_activity", "natsuki_normal", True),
        ("farewell_first_time", "generic_quit", "natsuki_normal", True),
        ("farewell_force_quit", "generic_quit", "natsuki_angry", True),
        ("farewell_love_you_mean_the_world_to_me", "generic_quit", "natsuki_blushing", True),
        ("farewell_love_dont_like_saying_goodbye", "generic_quit", "natsuki_blushing", True),
        ("farewell_love_counting_on_you", "generic_quit", "natsuki_wink", True),
        ("farewell_love_do_your_best", "generic_quit", "natsuki_wink", True),
        ("farewell_love_rooting_for_you", "generic_quit", "natsuki_wink", True),
        ("farewell_love_me_to_deal_with", "generic_quit", "natsuki_blushing", True),
        ("farewell_love_wish_you_could_stay_forever", "generic_quit", "natsuki_blushing", True),
        ("farewell_love_that_time_again", "generic_quit", "natsuki_normal", True),
        ("farewell_love_stranger", "generic_quit", "natsuki_wink", True),
        ("farewell_affectionate_enamored_was_having_fun", "generic_quit", "natsuki_embarrassed", True),
        ("farewell_affectionate_enamored_waiting_for_you", "generic_quit", "natsuki_blushing", True),
        ("farewell_affectionate_enamored_ill_be_okay", "generic_quit", "natsuki_normal", True),
        ("farewell_affectionate_enamored_dont_make_me_find_you", "generic_quit", "natsuki_wink", True),
        ("farewell_affectionate_enamored_take_care_for_both", "generic_quit", "natsuki_normal", True),
        ("farewell_affectionate_enamored_enjoy_our_time_together", "generic_quit", "natsuki_blushing", True),
        ("farewell_affectionate_enamored_see_me_soon", "generic_quit", "natsuki_normal", True),
        ("farewell_affectionate_enamored_making_it_up", "generic_quit", "natsuki_wink", True),
        ("farewell_affectionate_enamored_stranger", "generic_quit", "natsuki_wink", True),
        ("farewell_happy_affectionate_going_now", "generic_quit", "natsuki_normal", True),
        ("farewell_happy_affectionate_heading_off", "generic_quit", "natsuki_normal", True),
        ("farewell_happy_affectionate_stay_safe", "generic_quit", "natsuki_normal", True),
        ("farewell_happy_affectionate_take_care", "generic_quit", "natsuki_normal", True),
        ("farewell_happy_affectionate_see_me_soon", "generic_quit", "natsuki_wink", True),
        ("farewell_happy_affectionate_catch_you_later", "generic_quit", "natsuki_wink", True),
        ("farewell_happy_affectionate_stranger", "generic_quit", "natsuki_wink", True),
        ("farewell_normal_happy_see_you_later", "generic_quit", "natsuki_normal", True),
        ("farewell_normal_happy_later", "generic_quit", "natsuki_normal", True),
        ("farewell_normal_happy_goodbye", "generic_quit", "natsuki_normal", True),
        ("farewell_normal_happy_kay", "generic_quit", "natsuki_normal", True),
        ("farewell_normal_happy_see_ya", "generic_quit", "natsuki_wink", True),
        ("farewell_normal_happy_oh_right", "generic_quit", "natsuki_bored", True),
        ("farewell_normal_happy_stranger", "generic_quit", "natsuki_normal", True),
        ("farewell_upset_distressed_bye", "generic_quit", "natsuki_bored", False),
        ("farewell_upset_distressed_later", "generic_quit", "natsuki_bored", False),
        ("farewell_upset_distressed_kay", "generic_quit", "natsuki_bored", False),
        ("farewell_upset_distressed_goodbye", "generic_quit", "natsuki_angry", False),
        ("farewell_upset_distressed_see_you_around", "generic_quit", "natsuki_bored", False),
        ("farewell_upset_distressed_yeah_bye", "generic_quit", "natsuki_angry", False),
        ("farewell_broken_ruined_yeah", "generic_quit", "natsuki_sad", False),
        ("farewell_broken_ruined_yep", "generic_quit", "natsuki_sad", False),
        ("farewell_broken_ruined_uh_huh", "generic_quit", "natsuki_sad", False),
        ("farewell_broken_ruined_nothing_to_say", "generic_quit", "natsuki_sad", False),
        ("farewell_broken_ruined_kay", "generic_quit", "natsuki_angry", False),
        ("farewell_broken_ruined_good", "generic_quit", "natsuki_angry", False),
        ("farewell_broken_ruined_door_hit_you", "generic_quit", "natsuki_angry", False),
        ("farewell_short_session_ask", "generic_quit", "natsuki_angry", True),
        ("farewell_short_session_ask_alt", "generic_quit", "natsuki_bored", True),
        ("farewell_fake_confidence_ask", "generic_quit", "natsuki_embarrassed", True),
        ("farewell_pleading_ask", "generic_quit", "natsuki_sad", True),
        ("farewell_gentle_ask", "generic_quit", "natsuki_blushing", True),
        ("farewell_early_morning_going_this_early", "generic_quit", "natsuki_rousing", True),
        ("farewell_morning_heading_off", "generic_quit", "natsuki_normal", True),
        ("farewell_afternoon_come_visit_soon", "generic_quit", "natsuki_normal", True),
        ("farewell_evening_good_evening", "generic_quit", "natsuki_normal", True),
    ]

    # (holiday id, messages category, month, day, hour, minute, image)
    FIXED_HOLIDAYS = [
        ("christmas_eve", "holiday_christmas_eve", 12, 24, 18, 0, "natsuki_blushing"),
        ("christmas", "holiday_christmas", 12, 25, 0, 0, "natsuki_normal"),
        ("new_years_eve", "holiday_new_years_eve", 12, 31, 21, 0, "natsuki_rousing"),
        ("newyear", "holiday_newyear", 1, 1, 0, 0, "natsuki_normal"),
        ("valentines", "holiday_valentines", 2, 14, 9, 0, "natsuki_blushing"),
        ("natsuki_birthday", "holiday_natsuki_birthday", 7, 30, 0, 0, "natsuki_wink"),
        ("halloween", "holiday_halloween", 10, 31, 6, 30, "natsuki_normal"),
    ]

    HOLIDAY_ID_PREFIX = "android_notifs_"

    def _holidayIds():
        """
        Gets the ids of all the holidays of this submod.
        """
        return [HOLIDAY_ID_PREFIX + holiday[0] for holiday in FIXED_HOLIDAYS] + [
            HOLIDAY_ID_PREFIX + "easter",
            HOLIDAY_ID_PREFIX + "player_birthday",
            HOLIDAY_ID_PREFIX + "anniversary",
            HOLIDAY_ID_PREFIX + "test",
        ]

    def _testHolidayDT():
        """
        Gets when the test holiday is shown (test mode only).
        """
        return datetime.datetime.now() + datetime.timedelta(minutes=TEST_HOLIDAY_MINUTES)

    # Minutes until the test holiday (test mode only)
    TEST_HOLIDAY_MINUTES = 10

    def _isSupported():
        """
        Checks if this Just Natsuki build includes the Android notifications framework.
        On PC or builds without origin/android merged, the submod stays quiet instead of failing.
        """
        return (
            renpy.android
            and hasattr(store, "jn_notifications")
            and hasattr(store.jn_notifications, "registerFarewellNotification")
            and hasattr(store.jn_notifications, "registerHolidayNotification")
        )

    def _syncOpenNotifications():
        """
        Immediately applies holiday schedule updates while the game is open on Android.
        """
        if _isSupported():
            store.jn_notifications.onGameOpen()

    def registerNotifs():
        """
        Registers all farewell and holiday notifications of this submod using current settings.
        """
        if not _isSupported():
            return

        followups = FOLLOWUPS if config["followups_enabled"] else None
        followup_delay = config["followup_seconds"]

        for label, category, delay_key, image, alarm, is_interactive in TIMED_FAREWELLS:
            store.jn_notifications.registerFarewellNotification(
                label,
                _farewellMessages(category),
                _delaySeconds(delay_key),
                is_interactive=is_interactive,
                image_path=getImage(image),
                followup_messages=followups if is_interactive else None,
                followup_delay_seconds=followup_delay if is_interactive else 0,
                alarm=alarm
            )

        store.jn_notifications.registerFarewellNotification(
            "farewell_option_eat",
            _foodMessages,
            _delaySeconds("eat_minutes"),
            image_path=getImage("natsuki_normal")
        )

        for label in ("farewell_option_sleep", "farewell_night_good_night"):
            store.jn_notifications.registerFarewellNotification(
                label,
                _farewellMessages("sleep", valentines=False),
                _secondsUntilWakeUp,
                image_path=getImage("natsuki_rousing"),
                alarm=True
            )

        store.jn_notifications.registerFarewellNotification(
            "farewell_option_extended_leave",
            _farewellMessages("extended_leave"),
            _extendedLeaveSeconds,
            is_interactive=True,
            image_path=getImage("natsuki_sad"),
            followup_messages=followups,
            followup_delay_seconds=followup_delay
        )

        for label, category, image, is_interactive in GENERIC_FAREWELLS:
            store.jn_notifications.registerFarewellNotification(
                label,
                _farewellMessages(category),
                _delaySeconds("interactive_minutes"),
                is_interactive=is_interactive,
                image_path=getImage(image),
                followup_messages=followups if is_interactive else None,
                followup_delay_seconds=followup_delay if is_interactive else 0
            )

        if not config["holidays_enabled"]:
            for holiday_id in _holidayIds():
                store.jn_notifications.unregisterHolidayNotification(holiday_id)
            return

        for holiday_id, category, month, day, hour, minute, image in FIXED_HOLIDAYS:
            store.jn_notifications.registerHolidayNotification(
                HOLIDAY_ID_PREFIX + holiday_id,
                MESSAGES[category],
                month=month,
                day=day,
                hour=hour,
                minute=minute,
                image_path=getImage(image),
                alarm=True
            )

        store.jn_notifications.registerHolidayNotification(
            HOLIDAY_ID_PREFIX + "easter",
            MESSAGES["holiday_easter"],
            date_func=_nextEaster,
            hour=9,
            minute=0,
            image_path=getImage("natsuki_wink"),
            alarm=True
        )

        store.jn_notifications.registerHolidayNotification(
            HOLIDAY_ID_PREFIX + "player_birthday",
            MESSAGES["holiday_player_birthday"],
            date_func=_nextPlayerBday,
            hour=0,
            minute=0,
            image_path=getImage("natsuki_wink"),
            alarm=True
        )

        store.jn_notifications.registerHolidayNotification(
            HOLIDAY_ID_PREFIX + "anniversary",
            MESSAGES["holiday_anniversary"],
            date_func=_nextAnniversary,
            hour=6,
            minute=30,
            image_path=getImage("natsuki_blushing"),
            alarm=True
        )

        # Test holiday, so scheduled notifications can be verified without waiting for a real date
        if config["test_mode"]:
            store.jn_notifications.registerHolidayNotification(
                HOLIDAY_ID_PREFIX + "test",
                MESSAGES["holiday_natsuki_birthday"],
                date_func=_testHolidayDT,
                image_path=getImage("natsuki_wink"),
                alarm=True,
                allow_today=True
            )
        else:
            store.jn_notifications.unregisterHolidayNotification(HOLIDAY_ID_PREFIX + "test")

    #START: Extra Android app reactions (apps JN doesn't detect by default)
    EXTRA_APP_COOLDOWN_SECONDS = 900

    EXTRA_APP_PACKAGES = [
        ("tiktok", ("com.zhiliaoapp.musically", "com.ss.android.ugc.trill")),
        ("youtubemusic", ("com.google.android.apps.youtube.music",)),
        ("facebook", ("com.facebook.katana", "com.facebook.lite")),
        ("messenger", ("com.facebook.orca",)),
        ("applemusic", ("com.apple.android.music",)),
        ("telegram", ("org.telegram.messenger",)),
        ("whatsapp", ("com.whatsapp", "com.whatsapp.w4b")),
    ]

    APP_AVATARS = {
        "tiktok": "natsuki_bored",
        "youtubemusic": "natsuki_normal",
        "facebook": "natsuki_bored",
        "messenger": "natsuki_angry",
        "applemusic": "natsuki_normal",
        "telegram": "natsuki_wink",
        "whatsapp": "natsuki_angry",
    }

    _last_extra_app = None
    _last_app_notified_at = {}

    def _findExtraAppId(window_name):
        if not window_name:
            return None

        lowered = window_name.lower()
        for app_id, packages in EXTRA_APP_PACKAGES:
            if lowered in packages:
                return app_id

        return None

    def checkExtraAppActivity():
        """
        Checks every minute whether the player switched to an extra Android app
        while Just Natsuki is in PiP or floating window mode.
        """
        global _last_extra_app

        if not (
            _isSupported()
            and config.get("app_reactions_enabled", True)
            and hasattr(store, "jn_activity")
            and store.jn_activity.ACTIVITY_SYSTEM_ENABLED
            and store.persistent._jn_notify_activity
            and store.Natsuki.isAffectionate(higher=True)
        ):
            _last_extra_app = None
            return

        if store.jn_activity._isAndroidGameFocused():
            _last_extra_app = None
            return

        app_id = _findExtraAppId(store.jn_activity.getCurrentWindowName())
        if not app_id:
            _last_extra_app = None
            return

        if app_id == _last_extra_app:
            return

        _last_extra_app = app_id

        now = datetime.datetime.now()
        last_time = _last_app_notified_at.get(app_id)
        if not config.get("test_mode") and last_time is not None:
            if (now - last_time).total_seconds() < EXTRA_APP_COOLDOWN_SECONDS:
                return

        messages = APP_MESSAGES.get(app_id)
        if not messages:
            return

        message = store.jn_notifications.pickMessage(messages)
        if not message:
            return

        avatar = APP_AVATARS.get(app_id, "natsuki_normal")
        if store.jn_notifications.display(message, image_path=getImage(avatar)):
            _last_app_notified_at[app_id] = now

    #START: Extras menu integration
    _extras_option = None

    def syncExtrasLabel():
        """
        Keeps the Extras menu entry translated to the active language.
        """
        if _extras_option is not None:
            _extras_option.option_name = _("Android Notifications")
        return True

init 5 python in android_notifs:
    loadConfig()
    registerNotifs()

    store.jn_plugins.registerExtrasOption(
        option_name=_("Android Notifications"),
        visible_if="store.android_notifs.syncExtrasLabel()",
        jump_label="android_notifs_settings_menu"
    )
    _extras_option = store.jn_plugins.extras_options[-1]

    store.jn_plugins.registerTimeCheckAction(
        store.jn_plugins.JNRegisteredActionType.minute,
        "store.android_notifs.checkExtraAppActivity()"
    )

#START: Settings UI (opened from Extras -> Android Notifications)
label android_notifs_settings_menu:
    call screen android_notifs_config
    $ Natsuki.setInConversation(False)
    jump ch30_loop

screen android_notifs_config():
    modal True
    zorder 200

    style_prefix "confirm"
    add "gui/overlay/confirm.png"

    key "game_menu" action Return()

    frame:
        xmaximum 920

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 10

            label _("Android Notifications"):
                style "confirm_prompt"
                xalign 0.5

            if not renpy.android:
                text _("These notifications only work on Android.") style "confirm_prompt_text" xalign 0.5

            elif not store.android_notifs._isSupported():
                text _("This Just Natsuki build does not include Android notification support yet.") style "confirm_prompt_text" xalign 0.5

            null height 5

            viewport:
                id "android_notifs_viewport"
                xmaximum 840
                ysize 410
                scrollbars "vertical"
                mousewheel True
                draggable True

                vbox:
                    spacing 8

                    vbox:
                        style "vbox"
                        style_prefix "check"
                        spacing 5

                        textbutton _("Holiday notifications"):
                            action Function(store.android_notifs.toggleSetting, "holidays_enabled")
                            selected store.android_notifs.config["holidays_enabled"] and store.android_notifs._isSupported()
                            sensitive store.android_notifs._isSupported()

                        textbutton _("Follow-ups after you reply"):
                            action Function(store.android_notifs.toggleSetting, "followups_enabled")
                            selected store.android_notifs.config["followups_enabled"] and store.android_notifs._isSupported()
                            sensitive store.android_notifs._isSupported()

                        textbutton _("Extra app reactions"):
                            action Function(store.android_notifs.toggleSetting, "app_reactions_enabled")
                            selected store.android_notifs.config["app_reactions_enabled"] and store.android_notifs._isSupported()
                            sensitive store.android_notifs._isSupported()

                    null height 5
                    text _("Notification time after each farewell:") style "confirm_prompt_text" text_align 0.0

                    for _key, _label in store.android_notifs.TIME_SETTINGS:
                        use android_notifs_time_setting(_key, _label)

                    if store.android_notifs.config["followups_enabled"]:
                        use android_notifs_time_setting("followup_seconds", _("Time between follow-ups"))

            null height 8
            textbutton _("Close"):
                action Return()
                xalign 0.5

screen android_notifs_time_setting(setting_key, setting_label):
    hbox:
        spacing 10

        textbutton "<":
            style "check_button"
            text_style "check_button_text"
            foreground None
            padding (8, 4, 8, 4)
            action Function(store.android_notifs.cycleSetting, setting_key, -1)
            sensitive store.android_notifs._isSupported()

        text store.android_notifs.formatSetting(setting_key):
            style "confirm_prompt_text"
            yalign 0.5
            min_width 140

        textbutton ">":
            style "check_button"
            text_style "check_button_text"
            foreground None
            padding (8, 4, 8, 4)
            action Function(store.android_notifs.cycleSetting, setting_key, 1)
            sensitive store.android_notifs._isSupported()

        text _(setting_label):
            style "confirm_prompt_text"
            text_align 0.0
            yalign 0.5
