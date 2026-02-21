
# -*- coding: utf-8 -*-

messages = {
    "welcome_message": {
        "ar": "🎵 مرحباً بك في بوت الموسيقى!\n\nاستخدم الأزرار أدناه للبحث عن الفنانين، الألبومات، الأغاني أو قوائم التشغيل 👇",
        "en": "🎵 Welcome to the Music Bot!\n\nUse the buttons below to search for artists, albums, songs, or playlists 👇"
    },
    "help": {
        "ar": "هذه قائمة الأوامر المتاحة:\n\n/start - رسالة الترحيب والقائمة الرئيسية\n/help - عرض جميع الأوامر\n/settings - إعدادات الجودة واللغة\n/lyrics [اسم الأغنية] - الحصول على كلمات الأغنية\n\nيمكنك أيضاً إرسال رابط أغنية من سبوتيفاي، ديزر، ساوندكلاود، أو يوتيوب لتحميلها. أو أرسل مقطعاً صوتياً للتعرف على الأغنية.",
        "en": "Here is a list of available commands:\n\n/start - Welcome message and main menu\n/help - Display all commands\n/settings - Quality and Language settings\n/lyrics [song name] - Get song lyrics\n\nYou can also send a song link from Spotify, Deezer, SoundCloud, or YouTube to download it. Or send an audio clip to identify the song."
    },
    # Button labels
    "search_artist_button": {
        "ar": "🧑 البحث بالفنان",
        "en": "🧑 Search by Artist"
    },
    "search_album_button": {
        "ar": "💿 البحث بالألبوم",
        "en": "💿 Search by Album"
    },
    "search_playlist_button": {
        "ar": "📂 البحث بقائمة التشغيل",
        "en": "📂 Search Playlist"
    },
    "search_song_button": {
        "ar": "🎧 البحث بالأغنية",
        "en": "🎧 Search Track"
    },
    "search_full_button": {
        "ar": "🌐 بحث شامل 🔍",
        "en": "🌐 Global Search 🔍"
    },
    "settings_button": {
        "ar": "⚙️ الإعدادات",
        "en": "⚙️ Settings"
    },
    "language_button": {
        "ar": "🌍 اللغة",
        "en": "🌍 Language"
    },
    # Settings
    "settings_welcome": {
        "ar": "⚙️ الإعدادات\n\nالرجاء اختيار الإعداد الذي تود تغييره:",
        "en": "⚙️ Settings\n\nPlease choose the setting you want to change:"
    },
    "quality_settings_prompt": {
        "ar": "🎵 الرجاء اختيار جودة الصوت المفضلة:",
        "en": "🎵 Please choose your preferred audio quality:"
    },
    "language_settings_prompt": {
        "ar": "🌍 الرجاء اختيار اللغة المفضلة:",
        "en": "🌍 Please choose your preferred language:"
    },
    "quality_128k": {
        "ar": "🔉 جودة عادية (128kbps)",
        "en": "🔉 Standard Quality (128kbps)"
    },
    "quality_320k": {
        "ar": "🔊 جودة عالية (320kbps)",
        "en": "🔊 High Quality (320kbps)"
    },
    "quality_saved": {
        "ar": "✅ تم حفظ إعدادات الجودة بنجاح.",
        "en": "✅ Quality settings saved successfully."
    },
    "language_saved": {
        "ar": "✅ تم حفظ إعدادات اللغة بنجاح.",
        "en": "✅ Language settings saved successfully."
    },
    # Search prompts
    "search_artist_prompt": {
        "ar": "🧑 أرسل اسم الفنان الذي تود البحث عنه:",
        "en": "🧑 Send the name of the artist you want to search for:"
    },
    "search_album_prompt": {
        "ar": "💿 أرسل اسم الألبوم الذي تود البحث عنه:",
        "en": "💿 Send the name of the album you want to search for:"
    },
    "search_playlist_prompt": {
        "ar": "📂 أرسل اسم قائمة التشغيل التي تود البحث عنها:",
        "en": "📂 Send the name of the playlist you want to search for:"
    },
    "search_song_prompt": {
        "ar": "🎧 أرسل اسم الأغنية التي تود البحث عنها:",
        "en": "🎧 Send the name of the song you want to search for:"
    },
    "search_full_prompt": {
        "ar": "🌐 أرسل ما تريد البحث عنه:",
        "en": "🌐 Send what you want to search for:"
    },
    "search_cancelled": {
        "ar": "❌ تم إلغاء عملية البحث.",
        "en": "❌ Search operation cancelled."
    },
    # Status messages
    "downloading": {
        "ar": "⏳ جاري التحميل... الرجاء الانتظار.",
        "en": "⏳ Downloading... Please wait."
    },
    "download_failed": {
        "ar": "❌ تعذر تحميل الأغنية. الرجاء المحاولة مرة أخرى أو تجربة رابط آخر.",
        "en": "❌ Failed to download the song. Please try again or use another link."
    },
    "song_not_found": {
        "ar": "🔍 لم يتم العثور على نتائج. الرجاء المحاولة باسم آخر أو التحقق من الإملاء.",
        "en": "🔍 No results found. Please try another name or check the spelling."
    },
    "invalid_link": {
        "ar": "❌ الرابط الذي أرسلته غير مدعوم أو غير صحيح. الرجاء التحقق من الرابط والمحاولة مرة أخرى.",
        "en": "❌ The link you sent is not supported or incorrect. Please check the link and try again."
    },
    "lyrics_not_found": {
        "ar": "📝 لم يتم العثور على كلمات لهذه الأغنية.",
        "en": "📝 No lyrics found for this song."
    },
    "lyrics_prompt": {
        "ar": "الرجاء كتابة اسم الأغنية بعد الأمر.\nمثال: /lyrics Amr Diab Tamly Maak",
        "en": "Please write the song name after the command.\nExample: /lyrics Amr Diab Tamly Maak"
    },
    # Shazam
    "shazam_listening": {
        "ar": "🎤 جاري الاستماع... الرجاء الانتظار.",
        "en": "🎤 Listening... Please wait."
    },
    "shazam_identified": {
        "ar": "✅ تم التعرف على الأغنية",
        "en": "✅ Song identified"
    },
    "shazam_not_found": {
        "ar": "❌ تعذر التعرف على الأغنية. الرجاء المحاولة مرة أخرى بصوت أوضح.",
        "en": "❌ Failed to identify the song. Please try again with clearer audio."
    },
    "shazam_error": {
        "ar": "❌ حدث خطأ أثناء التعرف على الأغنية. الرجاء المحاولة مرة أخرى.",
        "en": "❌ An error occurred while identifying the song. Please try again."
    },
    # Navigation
    "back_to_settings": {
        "ar": "🔙 العودة إلى الإعدادات",
        "en": "🔙 Back to Settings"
    },
    "back_to_main_menu": {
        "ar": "🔙 العودة إلى القائمة الرئيسية",
        "en": "🔙 Back to Main Menu"
    },
    "quality_button": {
        "ar": "🎵 جودة الصوت",
        "en": "🎵 Audio Quality"
    },
    "language_select_button": {
        "ar": "🌍 اللغة",
        "en": "🌍 Language"
    },
    # Inline
    "inline_placeholder": {
        "ar": "ابحث عن أغنية...",
        "en": "Search for a song..."
    },
    "inline_no_results": {
        "ar": "لم يتم العثور على أي نتائج.",
        "en": "No results found."
    },
    "processing_audio": {
        "ar": "⏳ جاري معالجة الصوت...",
        "en": "⏳ Processing audio..."
    },
    "sending_audio": {
        "ar": "📤 جاري إرسال الأغنية...",
        "en": "📤 Sending audio..."
    },
    "unknown_command": {
        "ar": "عذراً، لم أفهم طلبك. الرجاء استخدام الأزرار أو الأوامر المتاحة.",
        "en": "Sorry, I didn't understand your request. Please use the available buttons or commands."
    },
}
