# Google Play identity for the privacy pages of the 14 apps (+ Ledigplan, Folienzeit, Rustio, Apisona, Nomira, Kürzel, Tegnklar, 2026-11-29; Cavalino, Ancia, Stepsize, Sågklar, Bilboka, 2026-11-30) put on Google Play in week 48 (Play rejected
# "Vaarbewijs KVB 1 & 2 Oefenen" on 2026-11-24: "privacy policy does not clearly identify the app, developer name, or
# legal entity associated with your Google Play store listing").
# For every language section of each page this script
#   - names the app with its Google Play title(s) (from <repo>/android/store/listing.json) next to the iPhone name,
#   - states that Baytech B.V. publishes it on Google Play and Mustafa Utku Bayık on the App Store,
#   - adds an "Android (Google Play)" paragraph with the facts of the Android build (branch feat/android, checked
#     2026-11-28): no google-services.json, so Firebase never starts and nothing is sent; AD_ID removed; Play Billing;
#     Play In-App Review; permissions from AndroidManifest.xml (notifications, microphone, camera), allowBackup,
#   - sets the "last updated" date to 2026-11-28.
# The pages are written by build.py (klein-vaarbewijs-nl), hafta46_pages.py, fodsel_nordic.py or by hand; those
# generators call main() at the end, and main() is idempotent (pages that already carry data-play are skipped).
import re

from android_privacy import T as AT, gp

UPDATED = "2026-11-28"
CONTACT = "utqsall@gmail.com"
MAIL = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"
HEAD = "Android (Google Play)"
CTRL_OLD = "Mustafa Utku Bayık (BaytechBV)"
CTRL_NEW = "Mustafa Utku Bayık (App Store) / Baytech B.V. (Google Play)"

# slug: package, Play titles per page language (first = default), iPhone name per language ("*" = all), facts.
#   backup: android:allowBackup; subs: Play subscription; notif: None / "reminder" / "labour"; extra: app-specific sentences.
APPS = {
    "klein-vaarbewijs-nl": dict(pkg="com.baytechbv.kleinvaarbewijs", backup=True, notif="reminder", extra=[],
        play={"nl": "Vaarbewijs KVB 1 & 2 Oefenen", "en": "Vaarbewijs KVB 1 & 2 Practice", "de": "Vaarbewijs KVB 1 & 2 Trainer"},
        ios={"*": "Klein Vaarbewijs 1 & 2"}),
    "ul-theorie-dach": dict(pkg="com.baytechbv.ulklar", backup=True, notif="reminder", extra=[],
        play={"de": "ULklar – UL Theorie Trainer", "nl": "ULklar – MLA theorie", "en": "ULklar – UL Theory Trainer"},
        ios={"*": "ULklar"}),
    "hundetrainer-de": dict(pkg="com.baytechbv.trainerklar", backup=True, notif="reminder", extra=["mic_rec"],
        play={"de": "Trainerklar – §11 Hundetrainer"}, ios={"*": "Trainerklar"}),
    "licenca-arma-pt": dict(pkg="com.baytechbv.portepronto", backup=True, notif="reminder", extra=[],
        play={"pt": "Porte Pronto – licença de arma", "pl": "Patent Klar – egzamin na broń",
              "es": "Porte Pronto – licencia armas", "en": "Porte Pronto – Firearm Licence"},
        ios={"*": "Porte Pronto", "pl": "Patent Klar"}),
    "histamin-nordic": dict(pkg="com.baytechbv.intoleranse", backup=False, subs=True, notif="reminder", extra=["share"],
        play={"sv": "Tåla – histamin & fruktos", "nb": "Tåle – histamin & fruktose", "da": "Tåle – histamin & fruktose",
              "fi": "Sieto – histamiini & fruktoosi", "en": "Tåla – histamine & fructose", "de": "Tåla – Histamin & Fructose"},
        ios={"*": "Tåla", "nb": "Tåle", "da": "Tåle", "fi": "Sieto"}),
    "reitabzeichen-eu": dict(pkg="com.baytechbv.sattelfest", backup=True, notif="reminder", extra=[],
        play={"de": "Sattelfest – Reitabzeichen", "nl": "Sattelfest – ruiterbewijs", "sv": "Sattelfest – ryttarmärke",
              "en": "Sattelfest – Riding Badges"},
        ios={"*": "Sattelfest"}),
    "talspegel-nordic": dict(pkg="com.baytechbv.talspegel", backup=True, notif="reminder", extra=["mic_speech"],
        play={"sv": "Talspegel – svenskt uttal", "da": "Udtalespejl – dansk udtale", "nb": "Uttalespeil – norsk uttale",
              "nl": "Talspegel – uitspraak oefenen", "de": "Talspegel – Aussprache üben", "en": "Talspegel – say it right"},
        ios={"*": "Talspegel", "da": "Udtalespejl", "nb": "Uttalespeil"}),
    "tyoturva-fi": dict(pkg="com.baytechbv.tyoturva", backup=True, notif="reminder", extra=[],
        play={"fi": "Työturva – TTK ja tulityö", "sv": "Heta arbeten – övningsprov", "en": "Työturva – TTK ja tulityö"},
        ios={"*": "Työturva"}),
    "scoreshot-eu": dict(pkg="com.baytechbv.scoreshot", backup=False, notif=None, extra=["camera", "share"],
        play={"de": "Scoreshot – Scheibenauswertung", "pl": "Scoreshot – wynik z tarczy", "it": "Scoreshot – bersaglio e punti",
              "fr": "Scoreshot – score de cible", "sv": "Scoreshot – tavla och poäng", "en": "Scoreshot – Target Scoring"},
        ios={"*": "Scoreshot"}),
    "glp1-companion-eu": dict(pkg="com.baytechbv.glp1", backup=False, subs=True, notif="reminder",
        extra=["nohealth", "biometric", "share"],
        play={"en": "GLP-1 Diary – Injection Log", "nl": "GLP-1 dagboek – afvalprik", "sv": "GLP-1 dagbok – viktspruta",
              "de": "GLP-1 Tagebuch – Abnehmspritze", "fr": "Journal GLP-1 – injections"},
        ios={"en": "GLP-1 Diary", "nl": "GLP-1 dagboek", "sv": "GLP-1 dagbok", "de": "GLP-1 Tagebuch", "fr": "Journal GLP-1"}),
    "vaktplan-nordic": dict(pkg="com.baytechbv.vaktplan", backup=False, subs=True, notif="reminder",
        extra=["calendar", "share"],
        play={"en": "Vaktplan – Shifts & Pay", "nb": "Vaktplan – turnus og lønn", "da": "Vagtplan – vagter og løn",
              "fi": "Vaktplan – työvuorot ja palkka", "sv": "Vaktplan – arbetspass och lön"},
        ios={"*": "Vaktplan", "en": "Vaktplan – Shifts & Pay", "da": "Vagtplan"}),
    "targhe-it": dict(pkg="com.baytechbv.targhe", backup=True, notif=None, extra=["share"],
        play={"it": "Caccia alle Targhe", "en": "Plate Hunt: Road Trip Game", "de": "Kennzeichen-Jagd: Reisespiel",
              "fr": "Chasse aux plaques en voiture", "pl": "Łowcy tablic: gra w podróży"},
        ios={"*": "Caccia alle Targhe"}),
    "fodsel-nordic": dict(pkg="com.baytechbv.fodsel", backup=False, notif="labour", extra=["partner", "share"],
        play={"nb": "Fødselsklar: Rieteller og rier", "da": "Fødselsklar: Ve-tæller og veer", "fi": "Synnytysvalmis: Supistukset",
              "en": "Fødselsklar: Contraction Timer"},
        ios={"*": "Fødselsklar", "fi": "Synnytysvalmis"}),
    # added 2026-11-29: feat/android has no permissions (no notifications), allowBackup=false, one-time purchase only.
    "kryssklar-nordic": dict(pkg="com.baytechbv.kryssklar", backup=False, notif=None, extra=[],
        play={"nb": "Kryssklar – kryssordhjelp", "da": "Krydsklar – krydsordshjælp", "fi": "Ristikkoapu – sanakirja",
              "sv": "Kryssklar – korsordshjälp", "nl": "Kryssklar – puzzelhulp", "de": "Kryssklar – Kreuzworthilfe",
              "en": "Kryssklar – crossword helper"},
        ios={"*": "Kryssklar", "da": "Krydsklar", "fi": "Ristikkoapu"}),
    "ledigplan-nordic": dict(pkg="com.baytechbv.ledigplan", backup=False, notif="reminder", extra=["share"],
        play={"sv": "Ledigplan – föräldradagar", "nb": "Ledigplan – foreldrepermisjon", "da": "Ledigplan – barsel og orlov",
              "fi": "Ledigplan – vanhempainvapaa", "en": "Ledigplan – parental leave"},
        ios={"*": "Ledigplan"}),
    "folienzeit-dach": dict(pkg="com.baytechbv.folienzeit", backup=True, notif="reminder", extra=[],
        play={"de": "Folienzeit – Friseur Prüfung", "en": "Folienzeit – Hairdresser Exam"},
        ios={"*": "Folienzeit"}),
    # added 2026-11-29: feat/android has no permissions (no notifications), allowBackup=false, two Play subscriptions.
    "rustio-eu": dict(pkg="com.baytechbv.rustio", backup=False, subs=True, notif=None, extra=["share"],
        play={"de": "Rustio – Gerüst Stückliste", "nl": "Rustio – Gevelsteiger lijst", "pl": "Rustio – Lista rusztowania",
              "fr": "Rustio – Échafaudage façade", "nb": "Rustio – Stillas materialliste", "sv": "Rustio – Byggställning lista",
              "en": "Rustio – Scaffold Parts List"},
        ios={"*": "Rustio"}),
    # added 2026-11-29: feat/android posts a daily reminder (POST_NOTIFICATIONS), allowBackup=false, one-time purchase,
    # no Play In-App Review library (review=False).
    "cargexa-eu": dict(pkg="com.baytechbv.cargexa", backup=False, notif="reminder", extra=[], review=False,
        play={"pl": "Cargexa – egzamin przewoźnika", "de": "Cargexa – Fachkundeprüfung", "en": "Cargexa – Transport Manager"},
        ios={"*": "Cargexa"}),
    # added 2026-11-29: feat/android posts a daily drill reminder (POST_NOTIFICATIONS), allowBackup=false, one-time purchase,
    # no Play In-App Review library (review=False); RECORD_AUDIO for the readback with on-device speech recognition only.
    "wilcora-eu": dict(pkg="com.baytechbv.wilcora", backup=False, notif="reminder", extra=["mic_readback"], review=False,
        play={"fr": "Wilcora – radio VFR", "it": "Wilcora – radio VFR", "es": "Wilcora – radio VFR", "pl": "Wilcora – radio VFR",
              "cs": "Wilcora – rádio VFR", "de": "Wilcora – Flugfunk VFR", "en": "Wilcora – VFR radio"},
        ios={"*": "Wilcora"}),
    # added 2026-11-29: feat/android posts a weekly recording reminder (POST_NOTIFICATIONS), allowBackup=false, one-time
    # purchase, no Play In-App Review library (review=False); RECORD_AUDIO only while recording at the hive, spectrum on the
    # phone, audio never saved or sent; the apiary file leaves the phone only through the share menu.
    "apisona-eu": dict(pkg="com.baytechbv.apisona", backup=False, notif="reminder", extra=["mic_hive", "share"], review=False,
        play={"pl": "Apisona – dźwięk ula", "cs": "Apisona – zvuk úlu", "it": "Apisona – suono dell’arnia",
              "fr": "Apisona – son de la ruche", "de": "Apisona – Bienenstock hören", "en": "Apisona – Beehive Sound"},
        ios={"*": "Apisona"}),
    # added 2026-11-29: feat/android has RECORD_AUDIO for on-device word recognition only (Android 12+
    # createOnDeviceSpeechRecognizer, else self-check), allowBackup=false, no notifications, weekly PDF report via the
    # share sheet, one-time purchase, Play In-App Review.
    "nomira-eu": dict(pkg="com.baytechbv.nomira", backup=False, notif=None, extra=["mic_nomira", "share"],
        play={"nl": "Nomira – woorden oefenen", "pl": "Nomira – ćwiczenie słów", "pt": "Nomira – treino de palavras",
              "cs": "Nomira – cvičení slov", "es": "Nomira – practicar palabras", "it": "Nomira – esercizi di parole",
              "sv": "Nomira – öva på ord", "de": "Nomira – Wörter üben", "fr": "Nomira – exercices de mots",
              "en": "Nomira – word practice"},
        ios={"*": "Nomira"}),
    # added 2026-11-29: feat/android posts a daily study reminder (POST_NOTIFICATIONS), allowBackup=false, one-time
    # purchase, no Play In-App Review library (review=False), no Firebase; dictation uses Android's text-to-speech on the
    # device, strokes are scored on the device.
    "kuerzel-eu": dict(pkg="com.baytechbv.kuerzel", backup=False, notif="reminder", extra=["tts_kuerzel"], review=False,
        play={"de": "Kürzel – Kurzschrift lernen", "en": "Kürzel – German Shorthand"},
        ios={"*": "Kürzel"}),
    # added 2026-11-29: feat/android has no permissions of its own (system photo picker for "own sign" photos/videos,
    # copied into the app's private storage; the phone's own text-to-speech), allowBackup=false, no notifications,
    # sign passports/schedules as PDF only via the share sheet, one-time purchase, no Play In-App Review (review=False).
    "tegnstotte-nordic": dict(pkg="com.baytechbv.tegnklar", backup=False, notif=None, extra=["media_tegn", "share"],
        review=False,
        play={"nb": "Tegnklar – tegn til tale", "da": "Tegnklar – tegn til tale", "fi": "Viittoklar – tukiviittomat",
              "sv": "Tegnklar – tecken som stöd", "nl": "Tegnklar – gebaren bij spraak", "en": "Tegnklar – signs with speech"},
        ios={"*": "Tegnklar", "fi": "Viittoklar"}),
    # added 2026-11-30: feat/android (0c81918) has no permissions of its own (AD_ID removed, no notifications),
    # allowBackup=false, set-up cards as PDF only via the share sheet, one-time purchase, Play In-App Review (review-ktx).
    "cavalino-eu": dict(pkg="com.baytechbv.cavalino", backup=False, notif=None, extra=["share"],
        play={"de": "Cavalino – Stangen & Sprünge", "nl": "Cavalino – balken & sprongen", "fr": "Cavalino – barres et sauts",
              "sv": "Cavalino – bommar och hinder", "pl": "Cavalino – drągi i skoki", "it": "Cavalino – barriere e salti",
              "en": "Cavalino – Poles & Jumps"},
        ios={"*": "Cavalino"}),
    # added 2026-11-30: feat/android has RECORD_AUDIO only while measuring (sound analysed in memory on the phone, never
    # recorded, saved or sent), no notifications, allowBackup=false, PDF report only via the share sheet, one-time
    # purchase, Play In-App Review (ReviewManager in ui/Root.kt).
    "ancia-eu": dict(pkg="com.baytechbv.ancia", backup=False, notif=None, extra=["mic_ancia", "share"],
        play={"it": "Ancia – accordatore musette", "de": "Ancia – Akkordeon stimmen", "fr": "Ancia – accordage accordéon",
              "pl": "Ancia – strojenie akordeonu", "cs": "Ancia – ladění akordeonu", "en": "Ancia – Accordion Tuner"},
        ios={"*": "Ancia"}),
    # added 2026-11-30: feat/android (9100f5e) uses CAMERA only while measuring a foot on an A4 sheet (photos processed
    # on the phone, never saved or sent), posts a 3-month measuring reminder (POST_NOTIFICATIONS), AD_ID removed,
    # allowBackup=false, measurements leave the phone only via the share sheet, one-time purchase, Play In-App Review
    # (review-ktx).
    "stepsize-eu": dict(pkg="com.baytechbv.stepsize", backup=False, notif="reminder", extra=["camera_foot", "share"],
        play={"de": "Stepsize – Kinderfuß messen", "nl": "Stepsize – kindervoet meten", "pl": "Stepsize – stopa dziecka",
              "fr": "Stepsize – pied de l’enfant", "en": "Stepsize – Kids' Foot Size"},
        ios={"*": "Stepsize"}),
    # added 2026-11-30: feat/android (f7b2731) has no google-services.json, AD_ID removed, POST_NOTIFICATIONS for the
    # course reminders 7 and 2 days before the course (+ RECEIVE_BOOT_COMPLETED to re-arm them), allowBackup=true,
    # no share export, one-time purchase sagklar.full, Play In-App Review (review-ktx).
    "motorsagskorkort-se": dict(pkg="com.baytechbv.sagklar", backup=True, notif="reminder", extra=[],
        play={"sv": "Sågklar – motorsågskörkort", "en": "Sågklar – motorsågskörkort"},
        ios={"*": "Sågklar"}),
    # added 2026-11-30: feat/android (4eb67f3) has no google-services.json, AD_ID removed, no CAMERA permission (receipts
    # and documents come from the camera app via ACTION_IMAGE_CAPTURE or the system photo picker and are copied into the
    # app), calendar insert intent without calendar permission, POST_NOTIFICATIONS for local reminders (+ boot re-arm),
    # Glance home-screen widget, allowBackup=false (backups are files the user exports through the share sheet),
    # one-time purchase com.baytechbv.bilbok.fullaccess, Play In-App Review (review-ktx).
    "bilbok-nordic": dict(pkg="com.baytechbv.bilbok", backup=False, notif="reminder", extra=["media_bilbok", "share"],
        play={"nb": "Bilboka – EU-kontroll og dekk", "sv": "Bilboken – besiktning & däck", "da": "Bilbogen – syn og service",
              "fi": "Autokirja – katsastus", "en": "Bilboka – Car Service Log"},
        ios={"nb": "Bilboka", "sv": "Bilboken", "da": "Bilbogen", "fi": "Autokirja", "*": "Bilboka"}),
    # added 2026-12-06: android/ (PR #6) has no google-services.json, AD_ID removed, POST_NOTIFICATIONS for the opt-in
    # daily exam reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, no share export, one-time purchase
    # nynorsktrenaren.full, no Play In-App Review library (review=False).
    "nynorsktrenaren-no": dict(pkg="com.baytechbv.nynorsktrenaren", backup=True, notif="reminder", extra=[], review=False,
        play={"nb": "Nynorsktrenaren – sidemål", "en": "Nynorsktrenaren – sidemål"},
        ios={"*": "Nynorsktrenaren"}),
    # added 2026-12-06: lkw-theorie-at android (f8f0573, PR #9) has no google-services.json, AD_ID removed,
    # POST_NOTIFICATIONS for the exam-day reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, no share
    # export, one-time purchase brummiklar.full, Play In-App Review (review-ktx).
    "lkw-theorie-at": dict(pkg="com.baytechbv.brummiklar", backup=True, notif="reminder", extra=[],
        play={"de": "Brummiklar – Lkw-Führerschein", "en": "Brummiklar – Truck Licence AT"},
        ios={"*": "Brummiklar"}),
    # added 2026-12-06: patent-zeglarski-pl android (25e4cd2, PR #14) has no google-services.json, AD_ID removed,
    # POST_NOTIFICATIONS for the exam-day and daily reminders (+ RECEIVE_BOOT_COMPLETED to re-arm them),
    # allowBackup=true, no share export, one-time purchase zeglarztesty.full, Play In-App Review (review-ktx).
    "patent-zeglarski-pl": dict(pkg="com.baytechbv.zeglarztesty", backup=True, notif="reminder", extra=[],
        play={"pl": "Żeglarz Jachtowy Testy", "en": "Żeglarz – Sternik motorowodny"},
        ios={"*": "Żeglarz Jachtowy Testy"}),
    # added 2026-12-06: kastklar-eu android (PR #8) has no google-services.json, AD_ID removed, no notification, camera
    # or microphone permission, allowBackup=false, share card / PDF / text through the share sheet (FileProvider),
    # one-time purchase kastklar.full, no Play In-App Review.
    "kastklar-eu": dict(pkg="com.baytechbv.kastklar", backup=False, review=False, notif=None, extra=["share"],
        play={"da": "Kastklar – håndboldstatistik", "nl": "Handbalstat – statistieken", "nb": "Kastklar – håndballstatistikk",
              "sv": "Kastklar – handbollsstatistik", "de": "Kastklar – Handballstatistik", "fr": "Kastklar – stats de handball",
              "en": "Kastklar – handball stats"},
        ios={"*": "Kastklar", "nl": "Handbalstat"}),
    # added 2026-12-06: kodexo-cz android (PR #11) has no google-services.json, AD_ID removed, no notification, camera or
    # microphone permission, allowBackup=true, pocket card PDF / text through the share sheet, one-time purchase
    # kodexo.plus, no Play In-App Review.
    "kodexo-cz": dict(pkg="com.baytechbv.kodexo", backup=True, review=False, notif=None, extra=["share"],
        play={"cs": "Kodexo – přestupky a zákony", "sk": "Kodexo – priestupky a zákony", "en": "Kodexo – CZ & SK Offences"},
        ios={"*": "Kodexo"}),
    # added 2026-12-06: kirkeaar-nordic android (PR #9) has no google-services.json, AD_ID removed, POST_NOTIFICATIONS
    # for the Saturday-evening reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, share card through
    # the share sheet, one-time purchase com.baytechbv.kirkeaar.fullaccess, Play In-App Review (review-ktx).
    "kirkeaar-nordic": dict(pkg="com.baytechbv.kirkeaar", backup=True, notif="reminder", extra=["share"],
        play={"nb": "Kirkeåret: søndager og tekster", "da": "Kirkeåret – søndage og tekster",
              "fi": "Kirkkovuosi – evankeliumit", "en": "Kirkeåret – Nordic Church Year"},
        ios={"*": "Kirkeåret", "fi": "Kirkkovuosi"}),
    # added 2026-12-06: glaesum-eu android has no google-services.json, AD_ID removed, ACCESS_COARSE_LOCATION (foreground only,
    # nearest beach / map centre; SMHI wind data fetched for beach coordinates), POST_NOTIFICATIONS for the evening good-day
    # notification, allowBackup=false, CSV export through the share sheet, one-time purchase glaesum.plus, no In-App Review.
    "glaesum-eu": dict(pkg="com.baytechbv.glaesum", backup=False, notif="reminder", extra=["share"], review=False,
        play={"pl": "Glaesum – bursztyn po sztormie", "de": "Glaesum – Bernstein-Prognose", "da": "Glaesum – ravprognose",
              "sv": "Glaesum – bärnstensprognos", "en": "Glaesum – Amber Forecast"},
        ios={"*": "Glaesum"}),
    # added 2026-12-06: dioptrel-eu android has no google-services.json, no permissions (AD_ID removed), allowBackup=false,
    # PDF customer card through the share sheet, one-time purchase dioptrel.plus, no Play In-App Review library (review=False).
    "dioptrel-eu": dict(pkg="com.baytechbv.dioptrel", backup=False, notif=None, extra=["share"], review=False,
        play={"de": "Dioptrel – Optiker-Rechner", "en": "Dioptrel – Optician Calculator"},
        ios={"*": "Dioptrel"}),
    # added 2026-12-06: muffix-dach android has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the daily task reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, no share
    # export, one-time purchase muffix.plus, Play In-App Review (review-ktx, ui/screens/Fragen.kt).
    "muffix-dach": dict(pkg="com.baytechbv.muffix", backup=True, notif="reminder", extra=[],
        play={"de": "Muffix – SHK Gesellenprüfung", "en": "Muffix – SHK Exam Prep (DE)"},
        ios={"*": "Muffix"}),
    # added 2026-12-06: sonitens-eu android has no google-services.json, AD_ID removed, RECORD_AUDIO only while measuring
    # (AudioRecord chunks analysed in memory, never recorded, saved or sent; manual entry without it), POST_NOTIFICATIONS
    # for the next-check reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, PDF report through the share
    # sheet, one-time purchase sonitens.plus, no Play In-App Review library (review=False).
    "sonitens-eu": dict(pkg="com.baytechbv.sonitens", backup=True, notif="reminder", extra=["mic_belt", "share"], review=False,
        play={"de": "Sonitens – Riemenspannung", "fr": "Sonitens – Tension courroie", "it": "Sonitens – Tensione cinghie",
              "es": "Sonitens – Tensión de correa", "pl": "Sonitens – Napięcie pasków", "nl": "Sonitens – Riemspanning",
              "cs": "Sonitens – Napnutí řemene", "en": "Sonitens – Belt Tension"},
        ios={"*": "Sonitens"}),
    # added 2026-12-06: repliko-eu android has no google-services.json, AD_ID removed, RECORD_AUDIO only while it is the
    # user's turn (on-device recognizer by default; opt-in online recognition lets the phone's speech service send audio to
    # Google), ML Kit document scanner in Play services (no CAMERA permission) + on-device text recognition,
    # POST_NOTIFICATIONS for the rehearsal reminder (+ RECEIVE_BOOT_COMPLETED), allowBackup=false, .repliko files through
    # the share sheet, one-time purchase repliko.plus, no Play In-App Review library (review=False).
    "repliko-eu": dict(pkg="com.baytechbv.repliko", backup=False, notif="reminder", extra=["mic_repliko", "share"], review=False,
        play={"nl": "Repliko – tekst uit je hoofd", "pl": "Repliko – nauka roli na pamięć", "fr": "Repliko – apprendre son texte",
              "it": "Repliko – impara la parte", "es": "Repliko – aprende tu papel", "de": "Repliko – Rollentext lernen",
              "en": "Repliko – Learn Your Lines"},
        ios={"*": "Repliko"}),
    # added 2026-12-06: hlasko-eu android has no google-services.json, AD_ID removed, RECORD_AUDIO only while listening
    # (on-device recognizer; the phone's online recognizer only after the user's opt-in, app gets text only),
    # POST_NOTIFICATIONS + SCHEDULE_EXACT_ALARM for user-set reminders / timers (+ RECEIVE_BOOT_COMPLETED), calendar insert /
    # contact picker / dial / smsto intents without those permissions, shopping list sent as text through the share sheet,
    # allowBackup=true, one-time purchase hlasko.plus, no Play In-App Review library (review=False).
    "hlasko-eu": dict(pkg="com.baytechbv.hlasko", backup=True, notif="reminder", extra=["mic_hlasko", "intents_hlasko"],
        review=False,
        play={"sk": "Hlasko – hlasový asistent", "cs": "Hlasko – hlasový asistent", "pl": "Hlasko – asystent głosowy",
              "hu": "Hlasko – hangalapú segéd", "ro": "Hlasko – asistent vocal", "el": "Hlasko – φωνητικός βοηθός",
              "en": "Hlasko – voice assistant"},
        ios={"*": "Hlasko"}),
    # added 2026-12-27: fachweise-dach android has no google-services.json (Firebase inactive), AD_ID removed, CAMERA only
    # while a compartment photo is taken (labels read with ML Kit on-device text recognition, model bundled) + system photo
    # picker, ML Kit diagnostics to Google (declared in Data safety), allowBackup=false, no notifications, loading plan and
    # defect PDF through the share sheet, one-time purchase fachweise.plus, no Play In-App Review library.
    "fachweise-dach": dict(pkg="com.baytechbv.fachweise", backup=False, notif=None, extra=["mlkit_fachweise", "share"],
        review=False,
        play={"de": "Fachweise – Beladeplan", "nl": "Fachweise – bepakkingsplan", "pl": "Fachweise – sprzęt w skrytkach",
              "cs": "Fachweise – vybavení vozidla", "en": "Fachweise – Loading Plan"},
        ios={"*": "Fachweise"}),
    # added 2026-12-27: musikabzeichen-at android has no google-services.json (Firebase inactive), AD_ID removed,
    # POST_NOTIFICATIONS for the exam-day reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, tones are
    # synthesised on the phone (no microphone), one-time purchase kapellklar.full, Play In-App Review (review-ktx).
    "musikabzeichen-at": dict(pkg="com.baytechbv.kapellklar", backup=True, notif="reminder", extra=[],
        play={"de": "Kapellklar – Musiktheorie"},
        ios={"*": "Kapellklar"}),
    # added 2026-12-06: declino-eu android has no google-services.json, AD_ID removed, CAMERA only while the scanner is open
    # (ML Kit on-device text recognition, model bundled) + system photo picker, ML Kit Translate downloads its language model
    # from Google once and then translates on the phone, ML Kit diagnostics to Google (declared in Data safety),
    # allowBackup=false, no notifications, no share export, one-time purchase declino.plus, no Play In-App Review library.
    "declino-eu": dict(pkg="com.baytechbv.declino", backup=False, notif=None, extra=["mlkit_declino"], review=False,
        play={"de": "Declino – Latein verstehen", "nl": "Declino – Latijn begrijpen", "it": "Declino – capire il latino",
              "es": "Declino – entender latín", "fr": "Declino – comprendre le latin", "pl": "Declino – zrozum łacinę",
              "en": "Declino – Understand Latin"},
        ios={"*": "Declino"}),
    # added 2026-12-06: jaktpass-nordic android has no google-services.json (Firebase inactive), AD_ID removed, card photos
    # through the ML Kit document scanner in Play services (no CAMERA permission) or the system photo picker, ML Kit
    # diagnostics to Google (declared in Data safety), optional biometric lock, POST_NOTIFICATIONS for expiry reminders
    # (+ RECEIVE_BOOT_COMPLETED), allowBackup=true, PDF overview through the share sheet, one-time purchase jaktpass.full,
    # Play In-App Review (review-ktx).
    "jaktpass-nordic": dict(pkg="com.baytechbv.jaktpass", backup=True, notif="reminder",
        extra=["scan_jaktpass", "biometric", "share"],
        play={"nb": "Jaktpass – våpen- og jegerkort", "sv": "Jaktpass – vapenlicens", "da": "Jaktpass – jagttegn og våben",
              "de": "Jaktpass – Jagdkarte", "fi": "Jaktpass – metsästyskortti", "en": "Jaktpass – hunting cards"},
        ios={"*": "Jaktpass"}),
    # added 2026-12-06: dactyla-eu android has no google-services.json, AD_ID removed, CAMERA (front camera) only while
    # practising, hand landmarks found on the phone with MediaPipe Hand Landmarker (model bundled, no network), frames
    # never saved or sent, allowBackup=false, no notifications, no share export, one-time purchase dactyla.plus, no Play
    # In-App Review library.
    "dactyla-eu": dict(pkg="com.baytechbv.dactyla", backup=False, notif=None, extra=["camera_dactyla"], review=False,
        play={"it": "Dactyla – alfabeto manuale", "pl": "Dactyla – alfabet palcowy", "es": "Dactyla – dactilología",
              "de": "Dactyla – Fingeralphabet", "nl": "Dactyla – vingerspellen", "en": "Dactyla – Fingerspelling"},
        ios={"*": "Dactyla"}),
    # added 2026-12-20: maler-dach android has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the study reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, mistakes PDF
    # and result text through the share sheet, one-time purchase maler.full, Play In-App Review (review-ktx, ErgebnisScreen).
    "maler-dach": dict(pkg="com.baytechbv.maler", backup=True, notif="reminder", extra=["share"],
        play={"de": "Maler Prüfung – Farbe & Fläche", "en": "Maler Prüfung: Painter Exam"},
        ios={"*": "Maler Prüfung"}),
    # added 2026-12-20: tischler-dach android has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the study reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, mistakes PDF
    # through the share sheet, one-time purchase tischler.full, no Play In-App Review library (review=False).
    "tischler-dach": dict(pkg="com.baytechbv.tischler", backup=True, notif="reminder", extra=["share"], review=False,
        play={"de": "Tischler Prüfung – Lernfelder", "en": "Tischler Prüfung: Carpentry"},
        ios={"*": "Tischler Prüfung"}),
    # added 2026-12-20: galabau-dach android has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the plant-of-the-day reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true,
    # mistakes PDF and result text through the share sheet, one-time purchase galabau.full, Play In-App Review (ErgebnisScreen).
    "galabau-dach": dict(pkg="com.baytechbv.galabau", backup=True, notif="reminder", extra=["share"],
        play={"de": "GaLaBau Pflanzenkenntnis", "en": "GaLaBau Plants: Gardener Exam"},
        ios={"*": "GaLaBau Pflanzenkenntnis"}),
    # added 2026-12-20: glidora-dach android has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the daily question at 18:30 (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true,
    # no share export, one-time purchase glidora.full, no Play In-App Review library (review=False).
    "glidora-dach": dict(pkg="com.baytechbv.glidora", backup=True, notif="reminder", extra=[], review=False,
        play={"de": "Glidora: A-Schein Gleitschirm", "fr": "Glidora : théorie parapente", "en": "Glidora: Paragliding Theory"},
        ios={"*": "Glidora"}),
    # added 2026-12-20: metallbauer-dach android (Funkenflug) has no google-services.json (Firebase never starts), AD_ID
    # removed, POST_NOTIFICATIONS for the daily "Prüfkugel des Tages" reminder at 12:30 (+ RECEIVE_BOOT_COMPLETED to re-arm
    # it), allowBackup=true, Fehler-Spind PDF through the share sheet, one-time purchase funkenflug.voll, Play In-App Review.
    "metallbauer-dach": dict(pkg="com.baytechbv.funkenflug", backup=True, notif="reminder", extra=["share"],
        play={"de": "Metallbauer Prüfung Funkenflug", "en": "Metallbauer Prüfung Funkenflug"},
        ios={"*": "Metallbauer Prüfung Funkenflug"}),
    # added 2026-12-20: kuehlkreis-eu android has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the question of the day at 06:30 and the exam reminder 7 days before (+ RECEIVE_BOOT_COMPLETED
    # to re-arm them), allowBackup=true, no share export, one-time purchase kuehlkreis.full, no Play In-App Review library.
    "kuehlkreis-eu": dict(pkg="com.baytechbv.kuehlkreis", backup=True, notif="reminder", extra=[], review=False,
        play={"de": "Kühlkreis: Kälteschein F-Gase", "sv": "Kühlkreis: Kylcertifikat", "da": "Kühlkreis: Kølecertifikat",
              "fi": "Kühlkreis: F-kaasupätevyys", "en": "Kühlkreis: F-Gas Certificate"},
        ios={"*": "Kühlkreis"}),
    # added 2026-12-20: medtest-eu android (Optagelsesklar) has no google-services.json (Firebase never starts), AD_ID
    # removed, POST_NOTIFICATIONS for the test-day / kvote 2 deadline reminders 7 days before (+ RECEIVE_BOOT_COMPLETED to
    # re-arm them), allowBackup=false, no share export, one-time purchase optagelsesklar.full, no Play In-App Review library.
    "medtest-eu": dict(pkg="com.baytechbv.optagelsesklar", backup=False, notif="reminder", extra=[], review=False,
        play={"da": "Optagelsesklar – kvote 2 test", "de": "Medtestklar – EMS Training", "fi": "Optagelsesklar – valintakoe",
              "en": "Optagelsesklar – entrance test"},
        ios={"*": "Optagelsesklar", "de": "Medtestklar"}),
    # added 2026-12-20: glattis-eu android has no google-services.json (Firebase never starts), AD_ID removed, precise
    # location (ACCESS_FINE/COARSE_LOCATION) only while a tour runs and the app is on screen (no background location, no
    # foreground service), photos through the system camera app or photo picker (no CAMERA permission) kept in the app's
    # files, OpenStreetMap tiles (osmdroid) on the address page, address search through Android's Geocoder,
    # POST_NOTIFICATIONS for the daily reminder (+ RECEIVE_BOOT_COMPLETED), allowBackup=false, PDF/CSV through the share
    # sheet, one-time purchase glattis.plus, Play In-App Review (review-ktx, after the second tour).
    "glattis-eu": dict(pkg="com.baytechbv.glattis", backup=False, notif="reminder", extra=["loc_glattis", "share"],
        play={"nb": "Glattis – brøyte- og strølogg", "sv": "Glattis – logg för snöröjning", "fi": "Glattis – talvikunnossapito",
              "nl": "Glattis – strooi- en sneeuwlog", "pl": "Glattis – dziennik odśnieżania", "de": "Glattis – Winterdienst-Beleg",
              "en": "Glattis – Snow & Grit Log"},
        ios={"*": "Glattis"}),
    # added 2026-12-20: thermalo-eu android has no google-services.json and no Firebase SDK at all, AD_ID removed, no room
    # scan (rooms are measured by hand), only INTERNET/ACCESS_NETWORK_STATE for Play Billing, allowBackup=true, no
    # notifications, PDF report through the share sheet, one-time purchase thermalo.plus, no Play In-App Review library.
    "thermalo-eu": dict(pkg="com.baytechbv.thermalo", backup=True, notif=None, extra=["share"], review=False,
        play={"de": "Thermalo: Heizlast berechnen", "nl": "Thermalo: Warmteverlies huis", "en": "Thermalo: Heat Load Calculator"},
        ios={"*": "Thermalo"}),
    # added 2026-12-20: caseina-eu android (feat/android) has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the ageing reminders and the make-mode timer (+ RECEIVE_BOOT_COMPLETED), allowBackup=true,
    # batch photos through the system photo picker (no camera/photo permission) kept in the app's files, PDF batch card
    # through the share sheet, home-screen widget, one-time purchase caseina.plus, no Play In-App Review.
    "caseina-eu": dict(pkg="com.baytechbv.caseina", backup=True, notif="reminder", extra=["media_caseina"], review=False,
        play={"nl": "Caseina – kaas maken", "fr": "Caseina – fromage maison", "pl": "Caseina – domowy ser",
              "cs": "Caseina – domácí sýr", "it": "Caseina – formaggio in casa", "de": "Caseina – Käse selber machen",
              "en": "Caseina – cheese making"},
        ios={"nl": "Caseina – kaas maken", "fr": "Caseina – fromage maison", "pl": "Caseina – domowy ser",
             "cs": "Caseina – domácí sýr", "it": "Caseina – formaggio in casa", "de": "Caseina – Käse selber machen",
             "en": "Caseina – cheese making", "*": "Caseina"}),
    # added 2026-12-20: legetakst-eu android (Takstklar) has no google-services.json (Firebase never starts), AD_ID
    # removed, POST_NOTIFICATIONS for the new-tariff reminder on 1 July (+ RECEIVE_BOOT_COMPLETED to re-arm it),
    # allowBackup=false, no share export, the tariff table is bundled (no network besides Play Billing), one-time purchase
    # takstklar.full, Play In-App Review (review-ktx, after the third lookup).
    "legetakst-eu": dict(pkg="com.baytechbv.takstklar", backup=False, notif="reminder", extra=[], review=True,
        play={"nb": "Takstklar – normaltariffen", "de": "Takstklar – Arzttarif Norwegen"},
        ios={"nb": "Takstklar – normaltariffen", "de": "Takstklar – Arzttarif Norwegen", "*": "Takstklar"}),
    # added 2026-12-20: provisia-eu android (PR #8) has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the daily study reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, no share
    # export, one-time purchase provisia.plus, Play In-App Review (review-ktx).
    "provisia-eu": dict(pkg="com.baytechbv.provisia", backup=True, notif="reminder", extra=[], review=True,
        play={"cs": "Provisia – zkouška makléře", "it": "Provisia – esame immobiliare", "en": "Provisia – Broker Exam CZ & IT"},
        ios={"*": "Provisia"}),
    # added 2026-12-20: dachdecker-dach android (PR #6) has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the study reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, mistakes PDF
    # and result text through the share sheet, one-time purchase dachdeckerazubi.voll, Play In-App Review (review-ktx).
    "dachdecker-dach": dict(pkg="com.baytechbv.dachdeckerazubi", backup=True, notif="reminder", extra=["share"], review=True,
        play={"de": "Dachdecker Azubi – Dachneigung", "en": "Dachdecker Azubi: Roofer Exam"},
        ios={"*": "Dachdecker Azubi"}),
    # added 2026-12-20: maurer-dach android (PR #7) has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the daily study reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, text
    # share through the share sheet, one-time purchase maurer.full, Play In-App Review (review-ktx).
    "maurer-dach": dict(pkg="com.baytechbv.maurer", backup=True, notif="reminder", extra=["share"], review=True,
        play={"de": "Maurerlehre – Mauer & Beton", "en": "Maurerlehre: Bricklayer Exam"},
        ios={"*": "Maurerlehre"}),
    # added 2026-12-20: probatio-eu android (PR #9) has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the daily study reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, region
    # PDF through the share sheet (FileProvider), one-time purchase probatio.plus, no Play In-App Review.
    "probatio-eu": dict(pkg="com.baytechbv.probatio", backup=True, notif="reminder", extra=["share"], review=False,
        play={"de": "Probatio – Physio-Tests", "nl": "Probatio – Fysio testen", "fr": "Probatio – Tests kiné",
              "pl": "Probatio – Testy fizjo", "it": "Probatio – Test fisioterapia", "es": "Probatio – Test fisioterapia",
              "en": "Probatio – Physio Tests"},
        ios={"*": "Probatio"}),
    # added 2026-12-27: sourdough-eu android (Riseplan, PR #14) has no google-services.json (Firebase never starts), AD_ID
    # removed, POST_NOTIFICATIONS for the starter-ready / fridge-feeding / bake-step reminders (+ RECEIVE_BOOT_COMPLETED to
    # re-arm them), allowBackup=false, journal photos via the photo picker (no permission), bake card PNG through the share
    # sheet (FileProvider), one-time purchase sourdough.fullaccess, Play In-App Review (review-ktx).
    "sourdough-eu": dict(pkg="com.baytechbv.sourdough", backup=False, notif="reminder", extra=["media_riseplan"], review=True,
        play={"de": "Riseplan: Sauerteig & Brot", "nl": "Riseplan: Zuurdesem & brood", "sv": "Riseplan: Surdeg & bröd",
              "nb": "Riseplan: Surdeig & brød", "da": "Riseplan: Surdej & brød", "fi": "Riseplan: Juuri & leipä",
              "en": "Riseplan: Sourdough Planner"},
        ios={"*": "Riseplan"}),
    # added 2026-12-27: expansio-eu android (feat/android) has no google-services.json and no Firebase SDK (nothing is sent),
    # AD_ID removed, only INTERNET/ACCESS_NETWORK_STATE for Play Billing, allowBackup=true, no notifications, no camera or
    # microphone, 1:1 template / drawing / notebook PDFs through the share sheet, the system "save as" picker or Android
    # printing, one-time purchase expansio.full, no Play In-App Review library.
    "expansio-eu": dict(pkg="com.baytechbv.expansio", backup=True, notif=None, extra=["share"], review=False,
        play={"de": "Expansio: 2-Takt Auspuff", "it": "Expansio: marmitta 2 tempi", "pl": "Expansio: wydech 2T",
              "nl": "Expansio: 2-takt uitlaat", "fr": "Expansio : pot 2 temps", "en": "Expansio: 2-Stroke Exhaust"},
        ios={"de": "Expansio: 2-Takt Auspuff", "it": "Expansio: marmitta 2 tempi", "pl": "Expansio: wydech 2T",
             "nl": "Expansio: 2-takt uitlaat", "fr": "Expansio : pot 2 temps", "en": "Expansio"}),
    # added 2026-12-27: tfa-de android has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the daily study reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, questions
    # read aloud by the on-device text-to-speech engine, Fehlerfilm PDF through the share sheet (FileProvider), one-time
    # purchase tfa.full, Play In-App Review (review-ktx, after a result of 70 % or more).
    "tfa-de": dict(pkg="com.baytechbv.tfa", backup=True, notif="reminder", extra=["share"],
        play={"de": "TFA Abschluss – Tiermedizin", "en": "TFA Abschluss: Vet Nurse Exam"},
        ios={"*": "TFA Abschluss – Tiermedizin"}),
    # added 2026-12-27: hotelfach-dach android has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the Mo–Fr study reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true, mistakes
    # PDF / backup through the share sheet (FileProvider), one-time purchase hotelfach.full, Play In-App Review (review-ktx).
    "hotelfach-dach": dict(pkg="com.baytechbv.hotelfach", backup=True, notif="reminder", extra=["share"],
        play={"de": "Hotelfach & Restaurant Prüfung", "en": "Hotelfach: Hospitality Exam"},
        ios={"*": "Hotelfach & Restaurant Prüfung"}),
    # added 2026-12-27: sorobi-eu android has no Firebase/analytics at all, AD_ID + adservices removed, VIBRATE for bead
    # clicks, POST_NOTIFICATIONS for the optional daily reminder a parent turns on behind the parent gate
    # (+ RECEIVE_BOOT_COMPLETED), allowBackup=false, PDF progress report through the share sheet (FileProvider), one-time
    # purchase sorobi.plus, no Play In-App Review library.
    "sorobi-eu": dict(pkg="com.baytechbv.sorobi", backup=False, notif="reminder", extra=["share"], review=False,
        play={"ro": "Sorobi – abac și calcul mental", "pl": "Sorobi – soroban dla dzieci", "it": "Sorobi – abaco per bambini",
              "el": "Sorobi – άβακας για παιδιά", "cs": "Sorobi – počítadlo pro děti", "hu": "Sorobi – abakusz gyerekeknek",
              "es": "Sorobi – ábaco para niños", "en": "Sorobi – abacus & mental math"},
        ios={"ro": "Sorobi – abac și calcul mental", "pl": "Sorobi – soroban dla dzieci", "it": "Sorobi – abaco per bambini",
             "el": "Sorobi – άβακας για παιδιά", "cs": "Sorobi – počítadlo pro děti", "hu": "Sorobi – abakusz gyerekeknek",
             "es": "Sorobi – ábaco para niños", "en": "Sorobi"}),
    # added 2026-12-27: dictilo-eu android has no google-services.json (Firebase inactive), AD_ID removed, no CAMERA
    # permission: pages are photographed with the ML Kit document scanner in Play services or chosen in the system photo
    # picker, handwriting read with ML Kit on-device text recognition (photo deleted after the check), words read aloud by
    # the phone's text-to-speech engine, ML Kit diagnostics to Google (declared in Data safety), allowBackup=false,
    # POST_NOTIFICATIONS for the Mon-Fri reminder (+ RECEIVE_BOOT_COMPLETED), list link through the share sheet, one-time
    # purchase dictilo.plus, Play In-App Review (review-ktx).
    "dictilo-eu": dict(pkg="com.baytechbv.dictilo", backup=False, notif="reminder", extra=["mlkit_dictilo", "share"],
        play={"it": "Dictilo – dettato e ortografia", "es": "Dictilo – dictado y ortografía", "nl": "Dictilo – dictee oefenen",
              "pl": "Dictilo – dyktando i pisownia", "fr": "Dictilo – dictée sur papier", "de": "Dictilo – Diktat üben",
              "en": "Dictilo – Spelling Dictation"},
        ios={"*": "Dictilo"}),
    # added 2026-12-27: vadaszvizsga-hu, polovnik-sk and voditelj-brodice-hr android/ have no google-services.json
    # (Firebase inactive), AD_ID removed, POST_NOTIFICATIONS for the opt-in daily reminder (+ RECEIVE_BOOT_COMPLETED),
    # allowBackup=true, results shared as text through the share sheet, one-time purchases vadles.full / polovnik.full /
    # kormilo.full, Play In-App Review (review-ktx).
    "vadaszvizsga-hu": dict(pkg="com.baytechbv.vadles", backup=True, notif="reminder", extra=["share"],
        play={"hu": "Vadászvizsga – Vadles", "en": "Vadászvizsga – Vadles"}, ios={"*": "Vadászvizsga – Vadles"}),
    "polovnik-sk": dict(pkg="com.baytechbv.polovnik", backup=True, notif="reminder", extra=["share"],
        play={"sk": "Poľovnícka skúška 2027", "en": "Poľovnícka skúška 2027"}, ios={"*": "Poľovnícka skúška 2027"}),
    "voditelj-brodice-hr": dict(pkg="com.baytechbv.kormilo", backup=True, notif="reminder", extra=["share"],
        play={"hr": "Kormilo – voditelj brodice", "de": "Kormilo – Bootsführerschein HR", "en": "Kormilo: Croatian boat license"},
        ios={"*": "Kormilo – voditelj brodice"}),
    # added 2026-12-28: plainhunt-en android has no google-services.json (Firebase never starts), AD_ID removed,
    # POST_NOTIFICATIONS for the practice-night reminder (+ RECEIVE_BOOT_COMPLETED to re-arm it), allowBackup=true,
    # peal book shared as text through the share sheet, Play subscriptions plainhunt.plus.yearly/.monthly, Play In-App Review.
    "plainhunt-en": dict(pkg="com.baytechbv.plainhunt", backup=True, subs=True, notif="reminder", extra=["share"],
        play={"en": "Plainhunt: Change Ringing"}, ios={"*": "Plainhunt"}),
    # added 2026-12-28: seamcode-eu android has no google-services.json, AD_ID removed, POST_NOTIFICATIONS for the daily
    # reminder (+ RECEIVE_BOOT_COMPLETED), allowBackup=true, pocket-card PDF through the share sheet, one-time purchase
    # seamcode.plus, Play In-App Review.
    "seamcode-eu": dict(pkg="com.baytechbv.seamcode", backup=True, notif="reminder", extra=["share"],
        play={"de": "Seamcode – Schweißsymbole", "pl": "Seamcode – symbole spawalnicze", "cs": "Seamcode – svařovací značky",
              "it": "Seamcode – simboli saldatura", "es": "Seamcode – símbolos soldadura", "nl": "Seamcode – lassymbolen",
              "en": "Seamcode – Welding Symbols"},
        ios={"*": "Seamcode"}),
    # added 2026-12-28: strassenbau-dach android has no google-services.json, AD_ID removed, POST_NOTIFICATIONS for the
    # daily reminder (+ RECEIVE_BOOT_COMPLETED), allowBackup=false (in-app JSON backup instead), mistakes PDF / backup /
    # result through the share sheet, one-time purchase strassenbau.full, Play In-App Review.
    "strassenbau-dach": dict(pkg="com.baytechbv.strassenbau", backup=False, notif="reminder", extra=["share"],
        play={"de": "Straßenbau Lehre – Asphalt", "en": "Straßenbau Lehre – Asphalt"}, ios={"*": "Straßenbau"}),
    # added 2026-12-28: hoerakustik-dach android has no google-services.json, AD_ID removed, POST_NOTIFICATIONS for the
    # daily "Fall des Tages" reminder (+ RECEIVE_BOOT_COMPLETED), allowBackup=false, mistakes PDF and exam result through
    # the share sheet, one-time purchase hoerakustik.full, Play In-App Review.
    "hoerakustik-dach": dict(pkg="com.baytechbv.hoerakustik", backup=False, notif="reminder", extra=["share"],
        play={"de": "Hörakustik Azubi – Audiogramm", "en": "Hörakustik Azubi – Audiogramm"}, ios={"*": "Hörakustik Azubi"}),
}


# Texts. Shared Android sentences (backup, buy, subs, review, notif, biometric) come from android_privacy.T where present.
L = {
    "en": dict(about="App and publisher", also="also listed as",
        ident="This privacy policy applies to the Android app {play} on Google Play (package {pkg}) and to the iPhone app {ios} on the App Store. On Google Play the app is published by Baytech B.V.; on the App Store it is published by Mustafa Utku Bayık. Contact: {mail}.",
        intro="The Android version from Google Play contains no analytics or advertising SDK and sends no usage statistics: what you enter stays on your device and nothing is sent to us. The parts of this policy about usage statistics (Google Analytics for Firebase), Apple purchases and Apple ratings apply only to the iPhone version.",
        nobackup="On Android the app's data is excluded from the phone's backup to your Google account.",
        share="Exports and texts leave the phone only when you send them yourself through Android's share menu.",
        nohealth="Apple Health is not available on Android; the Android version does not connect to Health Connect or any other health service.",
        calendar="When you add a shift to your calendar, your calendar app opens with the shift filled in; the app has no calendar permission and cannot read your calendar.",
        partner="Partner sharing through iCloud is not available on Android. Updates for your partner are sent only by you, as a message or through Android's share menu. The call buttons open the phone app with the number you entered.",
        labour="While labour mode is running, the app shows an ongoing notification with the timer; on Android 13 and later it first asks for permission to show notifications."),
    "nl": dict(about="App en uitgever", also="ook als",
        ident="Dit privacybeleid geldt voor de Android-app {play} op Google Play (pakket {pkg}) en voor de iPhone-app {ios} in de App Store. Op Google Play wordt de app uitgegeven door Baytech B.V.; in de App Store door Mustafa Utku Bayık. Contact: {mail}.",
        intro="De Android-versie uit Google Play bevat geen analyse- of advertentie-SDK en verstuurt geen gebruiksstatistieken: wat je invoert, blijft op je apparaat en er wordt niets naar ons gestuurd. De delen van dit beleid over gebruiksstatistieken (Google Analytics for Firebase), aankopen bij Apple en beoordelingen bij Apple gelden alleen voor de iPhone-versie.",
        nobackup="Op Android worden de gegevens van de app niet opgenomen in de back-up van je telefoon naar je Google-account.",
        share="Exports en teksten verlaten je telefoon alleen als je ze zelf via het deelmenu van Android verstuurt.",
        nohealth="Apple Gezondheid bestaat niet op Android; de Android-versie maakt geen verbinding met Health Connect of een andere gezondheidsdienst.",
        mic_speech="Als je uitspraak oefent, gebruikt de app de microfoon en de spraakherkenning van je telefoon, op het apparaat zelf waar dat kan (vóór Android 12 wordt de spraakherkenning van het systeem gevraagd offline te werken). Het geluid staat alleen in het werkgeheugen en wordt door de app niet bewaard of verstuurd. Zet je de instelling voor spraakherkenning van Google via internet aan (standaard uit), dan kan de spraakdienst van je telefoon het geluid naar Google sturen; het komt nooit bij ons."),
    "de": dict(about="App und Anbieter", also="auch als",
        ident="Diese Datenschutzerklärung gilt für die Android-App {play} bei Google Play (Paket {pkg}) und für die iPhone-App {ios} im App Store. Bei Google Play wird die App von Baytech B.V. veröffentlicht, im App Store von Mustafa Utku Bayık. Kontakt: {mail}.",
        intro="Die Android-Version aus Google Play enthält kein Analyse- oder Werbe-SDK und sendet keine Nutzungsstatistik: Was du eingibst, bleibt auf deinem Gerät, und an uns wird nichts gesendet. Die Teile dieser Erklärung zu Nutzungsstatistik (Google Analytics for Firebase), Käufen über Apple und Bewertungen über Apple gelten nur für die iPhone-Version.",
        nobackup="Auf Android sind die Daten der App von der Sicherung des Handys in deinem Google-Konto ausgenommen.",
        share="Exporte und Texte verlassen dein Handy nur, wenn du sie selbst über das Teilen-Menü von Android sendest.",
        nohealth="Apple Health gibt es auf Android nicht; die Android-Version verbindet sich weder mit Health Connect noch mit einem anderen Gesundheitsdienst.",
        mic_rec="Nimmst du deine Antwort fürs Fachgespräch zum Anhören auf, nutzt die App das Mikrofon (erst nach deiner Erlaubnis); die Aufnahme bleibt auf deinem Handy, wird nicht gesendet und bei der nächsten Karte gelöscht.",
        mic_speech="Wenn du Aussprache übst, nutzt die App das Mikrofon und die Spracherkennung deines Handys, wo möglich direkt auf dem Gerät (vor Android 12 wird die Spracherkennung des Systems gebeten, offline zu arbeiten). Der Ton liegt nur im Arbeitsspeicher und wird von der App weder gespeichert noch gesendet. Schaltest du die Einstellung für die Spracherkennung von Google über das Internet ein (standardmäßig aus), kann der Sprachdienst deines Handys den Ton an Google senden; er erreicht uns nie.",
        camera="Die Kamera wird nur genutzt, während du eine Scheibe auswertest; Fotos, Ergebnisse und Namen bleiben auf deinem Handy und werden nicht an uns gesendet."),
    "pt": dict(about="App e editor", also="também como",
        ident="Esta política de privacidade aplica-se à app Android {play} no Google Play (pacote {pkg}) e à app para iPhone {ios} na App Store. No Google Play, a app é publicada pela Baytech B.V.; na App Store, por Mustafa Utku Bayık. Contacto: {mail}.",
        intro="A versão Android do Google Play não contém nenhum SDK de análise ou de publicidade e não envia estatísticas de utilização: o que introduz fica no seu dispositivo e nada nos é enviado. As partes desta política sobre estatísticas de utilização (Google Analytics for Firebase), compras na Apple e avaliações na Apple aplicam-se apenas à versão para iPhone.",
        backup="Se a cópia de segurança estiver ativada nas definições do telemóvel, o Android pode incluir os dados da app na sua cópia de segurança na conta Google; essa cópia é gerida pela Google, não por nós.",
        buy=f"As compras são feitas através do Google Play Billing; não recebemos dados de pagamento. Aplica-se a {gp('política de privacidade da Google')}.",
        review="As avaliações usam a janela de avaliação na app do Google Play, gerida pela Google.",
        notif="Os lembretes são notificações locais no seu dispositivo; a partir do Android 13, a app pede primeiro autorização para mostrar notificações."),
    "es": dict(about="App y editor", also="también como",
        ident="Esta política de privacidad se aplica a la app de Android {play} en Google Play (paquete {pkg}) y a la app para iPhone {ios} en la App Store. En Google Play, la app la publica Baytech B.V.; en la App Store, Mustafa Utku Bayık. Contacto: {mail}.",
        intro="La versión de Android de Google Play no contiene ningún SDK de análisis ni de publicidad y no envía estadísticas de uso: lo que introduces se queda en tu dispositivo y no se nos envía nada. Las partes de esta política sobre estadísticas de uso (Google Analytics for Firebase), compras a través de Apple y valoraciones a través de Apple se aplican solo a la versión para iPhone.",
        backup="Si la copia de seguridad está activada en los ajustes del teléfono, Android puede incluir los datos de la app en tu copia de seguridad de la cuenta de Google; esa copia la gestiona Google, no nosotros.",
        buy=f"Las compras se realizan a través de Google Play Billing; no recibimos datos de pago. Se aplica la {gp('política de privacidad de Google')}.",
        review="Las valoraciones usan la ventana de valoración integrada de Google Play, gestionada por Google.",
        notif="Los recordatorios son notificaciones locales en tu dispositivo; a partir de Android 13, la app pide primero permiso para mostrar notificaciones."),
    "pl": dict(about="Aplikacja i wydawca", also="także jako",
        ident="Niniejsza polityka prywatności dotyczy aplikacji na Androida {play} w Google Play (pakiet {pkg}) oraz aplikacji na iPhone'a {ios} w App Store. W Google Play aplikację publikuje Baytech B.V., a w App Store Mustafa Utku Bayık. Kontakt: {mail}.",
        intro="Wersja na Androida z Google Play nie zawiera żadnego SDK analitycznego ani reklamowego i nie wysyła statystyk użycia: to, co wprowadzasz, zostaje na Twoim urządzeniu i nic nie jest do nas wysyłane. Części tej polityki dotyczące statystyk użycia (Google Analytics for Firebase), zakupów przez Apple i ocen przez Apple dotyczą wyłącznie wersji na iPhone'a.",
        nobackup="Na Androidzie dane aplikacji nie są dołączane do kopii zapasowej telefonu na Twoim koncie Google.",
        share="Eksporty i teksty opuszczają telefon tylko wtedy, gdy sam wyślesz je przez menu udostępniania Androida.",
        camera="Aparat jest używany tylko podczas oceniania tarczy; zdjęcia, wyniki i nazwiska zostają na Twoim telefonie i nie są do nas wysyłane."),
    "sv": dict(about="App och utgivare", also="även som",
        ident="Den här integritetspolicyn gäller Androidappen {play} på Google Play (paket {pkg}) och iPhone-appen {ios} i App Store. På Google Play ges appen ut av Baytech B.V. och i App Store av Mustafa Utku Bayık. Kontakt: {mail}.",
        intro="Androidversionen från Google Play innehåller inget sdk för analys eller annonser och skickar ingen användningsstatistik: det du lägger in stannar på din enhet och inget skickas till oss. Delarna av den här policyn om användningsstatistik (Google Analytics for Firebase), köp via Apple och betyg via Apple gäller bara iPhone-versionen.",
        nobackup="På Android tas appens data inte med i telefonens säkerhetskopia på ditt Google-konto.",
        share="Exporter och texter lämnar telefonen bara när du själv skickar dem via Androids delningsmeny.",
        nohealth="Apple Hälsa finns inte på Android; Androidversionen ansluter inte till Health Connect eller någon annan hälsotjänst.",
        calendar="När du lägger in ett pass i kalendern öppnas kalenderappen med passet ifyllt; appen har ingen kalenderbehörighet och kan inte läsa din kalender.",
        mic_speech="När du övar uttal använder appen mikrofonen och telefonens taligenkänning, direkt på enheten där det går (före Android 12 ombeds systemets taligenkänning att arbeta offline). Ljudet finns bara i arbetsminnet och sparas eller skickas inte av appen. Om du slår på inställningen för Googles taligenkänning via internet (avstängd som standard) kan telefonens taltjänst skicka ljudet till Google; det når aldrig oss.",
        camera="Kameran används bara medan du räknar en tavla; foton, poäng och namn stannar på din telefon och skickas inte till oss."),
    "nb": dict(about="App og utgiver", also="også som",
        ident="Denne personvernerklæringen gjelder Android-appen {play} på Google Play (pakke {pkg}) og iPhone-appen {ios} i App Store. På Google Play utgis appen av Baytech B.V., i App Store av Mustafa Utku Bayık. Kontakt: {mail}.",
        intro="Android-versjonen fra Google Play inneholder ingen SDK for analyse eller reklame og sender ingen bruksstatistikk: det du legger inn, blir på enheten din, og ingenting sendes til oss. Delene av denne erklæringen om bruksstatistikk (Google Analytics for Firebase), kjøp via Apple og vurderinger via Apple gjelder bare iPhone-versjonen.",
        nobackup="På Android tas appens data ikke med i telefonens sikkerhetskopi på Google-kontoen din.",
        share="Eksporter og tekster forlater telefonen bare når du selv sender dem via Androids delingsmeny.",
        calendar="Når du legger en vakt i kalenderen, åpnes kalenderappen med vakten utfylt; appen har ingen kalendertillatelse og kan ikke lese kalenderen din.",
        partner="Deling med partner via iCloud finnes ikke på Android. Oppdateringer til partneren sendes bare av deg, som melding eller via Androids delingsmeny. Ringeknappene åpner telefonappen med nummeret du har skrevet inn.",
        labour="Mens fødselsmodus er i gang, viser appen et varsel med tidtakeren; på Android 13 og nyere ber appen først om tillatelse til å vise varsler.",
        mic_speech="Når du øver uttale, bruker appen mikrofonen og telefonens talegjenkjenning, direkte på enheten der det går (før Android 12 bes systemets talegjenkjenning om å jobbe offline). Lyden finnes bare i arbeidsminnet og blir ikke lagret eller sendt av appen. Slår du på innstillingen for Googles talegjenkjenning via internett (av som standard), kan telefonens taletjeneste sende lyden til Google; den når aldri oss."),
    "da": dict(about="App og udgiver", also="også som",
        ident="Denne privatlivspolitik gælder Android-appen {play} på Google Play (pakke {pkg}) og iPhone-appen {ios} i App Store. På Google Play udgives appen af Baytech B.V., i App Store af Mustafa Utku Bayık. Kontakt: {mail}.",
        intro="Android-versionen fra Google Play indeholder ingen SDK til analyse eller annoncer og sender ingen brugsstatistik: det, du indtaster, bliver på din enhed, og intet sendes til os. De dele af denne politik, der handler om brugsstatistik (Google Analytics for Firebase), køb via Apple og bedømmelser via Apple, gælder kun iPhone-versionen.",
        nobackup="På Android tages appens data ikke med i telefonens sikkerhedskopi på din Google-konto.",
        share="Eksporter og tekster forlader kun telefonen, når du selv sender dem via Androids delingsmenu.",
        calendar="Når du lægger en vagt i kalenderen, åbnes kalenderappen med vagten udfyldt; appen har ingen kalendertilladelse og kan ikke læse din kalender.",
        partner="Deling med partner via iCloud findes ikke på Android. Opdateringer til din partner sendes kun af dig, som besked eller via Androids delingsmenu. Opkaldsknapperne åbner telefonappen med det nummer, du har indtastet.",
        labour="Mens fødselstilstanden kører, viser appen en notifikation med tidtageren; på Android 13 og nyere beder appen først om tilladelse til at vise notifikationer.",
        mic_speech="Når du øver udtale, bruger appen mikrofonen og telefonens talegenkendelse, direkte på enheden hvor det er muligt (før Android 12 bedes systemets talegenkendelse om at arbejde offline). Lyden findes kun i arbejdshukommelsen og bliver ikke gemt eller sendt af appen. Slår du indstillingen for Googles talegenkendelse via internettet til (slået fra som standard), kan telefonens taletjeneste sende lyden til Google; den når aldrig os."),
    "fi": dict(about="Sovellus ja julkaisija", also="myös nimellä",
        ident="Tämä tietosuojaseloste koskee Android-sovellusta {play} Google Playssa (paketti {pkg}) ja iPhone-sovellusta {ios} App Storessa. Google Playssa sovelluksen julkaisija on Baytech B.V., App Storessa Mustafa Utku Bayık. Yhteystiedot: {mail}.",
        intro="Google Playn Android-versio ei sisällä analytiikka- tai mainos-SDK:ta eikä lähetä käyttötilastoja: tallentamasi tiedot pysyvät laitteessasi, eikä meille lähetetä mitään. Tämän selosteen kohdat, jotka koskevat käyttötilastoja (Google Analytics for Firebase), Applen kautta tehtyjä ostoja ja Applen arvioita, koskevat vain iPhone-versiota.",
        nobackup="Androidilla sovelluksen tietoja ei sisällytetä puhelimen varmuuskopioon Google-tilillesi.",
        share="Viennit ja tekstit lähtevät puhelimesta vain, kun lähetät ne itse Androidin jakovalikon kautta.",
        calendar="Kun lisäät vuoron kalenteriin, kalenterisovellus avautuu vuoro valmiiksi täytettynä; sovelluksella ei ole kalenterilupaa eikä se voi lukea kalenteriasi.",
        partner="Jakaminen kumppanin kanssa iCloudin kautta ei ole Androidilla käytettävissä. Päivitykset kumppanille lähetät vain sinä itse, viestinä tai Androidin jakovalikon kautta. Soittopainikkeet avaavat puhelinsovelluksen syöttämälläsi numerolla.",
        labour="Kun synnytystila on käynnissä, sovellus näyttää jatkuvan ilmoituksen ajastimesta; Android 13:ssa ja uudemmissa sovellus pyytää ensin luvan näyttää ilmoituksia."),
    "it": dict(about="App ed editore", also="anche come",
        ident="La presente informativa si applica all'app Android {play} su Google Play (pacchetto {pkg}) e all'app per iPhone {ios} sull'App Store. Su Google Play l'app è pubblicata da Baytech B.V., sull'App Store da Mustafa Utku Bayık. Contatto: {mail}.",
        intro="La versione Android da Google Play non contiene SDK di analisi o pubblicità e non invia statistiche d'uso: ciò che inserisci resta sul tuo dispositivo e non ci viene inviato nulla. Le parti di questa informativa su statistiche d'uso (Google Analytics for Firebase), acquisti tramite Apple e valutazioni tramite Apple valgono solo per la versione per iPhone.",
        nobackup="Su Android i dati dell'app sono esclusi dal backup del telefono sul tuo account Google.",
        share="Esportazioni e testi lasciano il telefono solo quando li invii tu tramite il menu di condivisione di Android.",
        camera="La fotocamera viene usata solo mentre valuti un bersaglio; foto, punteggi e nomi restano sul tuo telefono e non ci vengono inviati."),
    "fr": dict(about="Application et éditeur", also="aussi sous le nom",
        ident="Cette politique de confidentialité s’applique à l’app Android {play} sur Google Play (package {pkg}) et à l’app iPhone {ios} sur l’App Store. Sur Google Play, l’app est publiée par Baytech B.V. ; sur l’App Store, par Mustafa Utku Bayık. Contact : {mail}.",
        intro="La version Android de Google Play ne contient aucun SDK d’analyse ni de publicité et n’envoie aucune statistique d’utilisation : ce que vous saisissez reste sur votre appareil et rien ne nous est envoyé. Les parties de cette politique concernant les statistiques d’utilisation (Google Analytics for Firebase), les achats via Apple et les notes via Apple ne s’appliquent qu’à la version iPhone.",
        nobackup="Sur Android, les données de l’app sont exclues de la sauvegarde du téléphone sur votre compte Google.",
        share="Les exports et les textes ne quittent le téléphone que si vous les envoyez vous-même via le menu de partage d’Android.",
        nohealth="Apple Santé n’existe pas sur Android ; la version Android ne se connecte ni à Health Connect ni à aucun autre service de santé.",
        biometric="Si vous activez le verrouillage de l’app, Android vérifie votre empreinte, votre visage ou le verrouillage de l’écran ; l’app ne reçoit jamais de données biométriques.",
        camera="L’appareil photo n’est utilisé que pendant l’évaluation d’une cible ; les photos, les scores et les noms restent sur votre téléphone et ne nous sont pas envoyés."),
}

# Wilcora (2026-11-29): Czech page section, Spanish "nobackup" and the readback microphone sentence.
L["cs"] = dict(about="Aplikace a vydavatel", also="také jako",
    ident="Tyto zásady ochrany osobních údajů platí pro aplikaci pro Android {play} na Google Play (balíček {pkg}) a pro aplikaci pro iPhone {ios} v App Storu. Na Google Play aplikaci vydává Baytech B.V., v App Storu Mustafa Utku Bayık. Kontakt: {mail}.",
    intro="Verze pro Android z Google Play neobsahuje žádné analytické ani reklamní SDK a neodesílá statistiky používání: co zadáš, zůstává v tvém zařízení a nic se k nám neodesílá. Části těchto zásad o statistikách používání (Google Analytics for Firebase), nákupech přes Apple a hodnoceních přes Apple platí jen pro verzi pro iPhone.",
    nobackup="Na Androidu jsou data aplikace vyloučena ze zálohy telefonu do tvého účtu Google.",
    buy=f"Nákupy probíhají přes Google Play Billing; neobdržíme žádné platební údaje. Platí {gp('zásady ochrany soukromí Google')}.",
    notif="Připomínky jsou místní oznámení ve tvém zařízení; od Androidu 13 aplikace nejdřív požádá o svolení zobrazovat oznámení.")
L["es"]["nobackup"] = "En Android, los datos de la app quedan excluidos de la copia de seguridad del teléfono en tu cuenta de Google."
MIC_READBACK = {
    "en": "During a readback exercise that you start yourself, the app uses the microphone and the phone's on-device speech recognition (Android 12 and later; the network recogniser is never used). The audio stays inside the system recogniser while you speak; the app does not record, store or send it, and the transcript is only used to check the key items. Without on-device recognition (Android 11 and older, or no on-device model for the language) you type the readback instead.",
    "fr": "Pendant un exercice de collationnement que vous lancez vous-même, l’app utilise le micro et la reconnaissance vocale du téléphone sur l’appareil (Android 12 et plus ; la reconnaissance en ligne n’est jamais utilisée). Le son reste dans le module de reconnaissance du système pendant que vous parlez ; l’app ne l’enregistre pas, ne le conserve pas et ne l’envoie pas, et la transcription sert uniquement à vérifier les éléments clés. Sans reconnaissance sur l’appareil (Android 11 ou antérieur, ou aucun modèle installé pour la langue), vous collationnez par écrit.",
    "it": "Durante un esercizio di ripetizione che avvii tu, l'app usa il microfono e il riconoscimento vocale del telefono sul dispositivo (Android 12 e successivi; il riconoscimento via rete non viene mai usato). L'audio resta nel riconoscitore di sistema mentre parli; l'app non lo registra, non lo conserva e non lo invia, e la trascrizione serve solo a controllare gli elementi chiave. Senza riconoscimento sul dispositivo (Android 11 o precedenti, oppure nessun modello installato per la lingua) ripeti per iscritto.",
    "es": "Durante un ejercicio de colación que inicias tú, la app usa el micrófono y el reconocimiento de voz del teléfono en el propio dispositivo (Android 12 y posteriores; nunca se usa el reconocimiento por red). El audio se queda en el reconocedor del sistema mientras hablas; la app no lo graba, no lo guarda ni lo envía, y la transcripción solo sirve para comprobar los elementos clave. Sin reconocimiento en el dispositivo (Android 11 o anterior, o sin modelo instalado para el idioma) colacionas por escrito.",
    "pl": "Podczas ćwiczenia powtórzenia, które sam uruchamiasz, aplikacja używa mikrofonu i rozpoznawania mowy telefonu bezpośrednio na urządzeniu (Android 12 i nowszy; rozpoznawanie przez sieć nigdy nie jest używane). Dźwięk pozostaje w systemowym module rozpoznawania, gdy mówisz; aplikacja go nie nagrywa, nie zapisuje ani nie wysyła, a transkrypcja służy wyłącznie do sprawdzenia kluczowych elementów. Bez rozpoznawania na urządzeniu (Android 11 i starszy lub brak modelu dla danego języka) powtarzasz pisemnie.",
    "cs": "Během cvičení zpětného čtení, které sám spustíš, používá aplikace mikrofon a rozpoznávání řeči telefonu přímo v zařízení (Android 12 a novější; rozpoznávání přes síť se nikdy nepoužívá). Zvuk zůstává při mluvení v systémovém rozpoznávání řeči; aplikace ho nenahrává, neukládá ani neodesílá a přepis slouží jen ke kontrole klíčových prvků. Bez rozpoznávání v zařízení (Android 11 a starší nebo chybějící model pro daný jazyk) zpětné čtení napíšeš.",
    "de": "Während einer Readback-Übung, die du selbst startest, nutzt die App das Mikrofon und die Spracherkennung deines Handys direkt auf dem Gerät (ab Android 12; die Spracherkennung über das Netz wird nie verwendet). Der Ton bleibt beim Sprechen in der Spracherkennung des Systems; die App nimmt ihn nicht auf, speichert ihn nicht und sendet ihn nicht, und das Transkript dient nur dazu, die Schlüsselelemente zu prüfen. Ohne Spracherkennung auf dem Gerät (Android 11 und älter oder kein Modell für die Sprache) gibst du den Readback schriftlich ein.",
}
for _lang, _txt in MIC_READBACK.items():
    L[_lang]["mic_readback"] = _txt

# Apisona (2026-11-29): microphone at the hive, analysed on the phone.
MIC_HIVE = {
    "en": "The app uses the microphone only while a recording at the hive that you start yourself is running (after you allow it). The sound spectrum is calculated on your phone; the audio is never saved or sent, only a short numeric summary is kept on the phone.",
    "pl": "Aplikacja używa mikrofonu tylko podczas nagrania przy ulu, które sam uruchamiasz (po Twojej zgodzie). Widmo dźwięku jest liczone na telefonie; dźwięk nigdy nie jest zapisywany ani wysyłany, na telefonie zostaje tylko krótkie podsumowanie liczbowe.",
    "cs": "Aplikace používá mikrofon jen během nahrávání u úlu, které sám spustíš (po tvém svolení). Spektrum zvuku se počítá v telefonu; zvuk se nikdy neukládá ani neodesílá, v telefonu zůstává jen krátké číselné shrnutí.",
    "it": "L'app usa il microfono solo durante una registrazione all'arnia che avvii tu (dopo il tuo permesso). Lo spettro del suono viene calcolato sul telefono; l'audio non viene mai salvato né inviato, sul telefono resta solo un breve riepilogo numerico.",
    "fr": "L’app n’utilise le micro que pendant un enregistrement à la ruche que vous lancez vous-même (après votre autorisation). Le spectre du son est calculé sur votre téléphone ; le son n’est jamais enregistré ni envoyé, seul un court résumé chiffré reste sur le téléphone.",
    "de": "Die App nutzt das Mikrofon nur während einer Aufnahme am Bienenstock, die du selbst startest (nach deiner Erlaubnis). Das Klangspektrum wird auf deinem Handy berechnet; der Ton wird nie gespeichert oder gesendet, auf dem Handy bleibt nur eine kurze Zahlenzusammenfassung.",
}
for _lang, _txt in MIC_HIVE.items():
    L[_lang]["mic_hive"] = _txt
L["cs"]["share"] = "Exporty a texty opouštějí telefon jen tehdy, když je sám pošleš přes nabídku sdílení Androidu."


# Nomira (2026-11-29): Czech share/review and the sentences for on-device word recognition and the PDF report.
L["cs"].setdefault("share", "Exporty a texty opustí telefon jen tehdy, když je sám odešleš přes nabídku sdílení Androidu.")
L["cs"].setdefault("review", "Hodnocení používá dialog pro hodnocení v aplikaci od Google Play, který spravuje Google.")
for _l, _nb, _sh in [
    ("pt", "No Android, os dados da app não são incluídos na cópia de segurança do telemóvel na sua conta Google.",
     "Exportações e textos só saem do telemóvel quando os envia através do menu de partilha do Android."),
    ("es", "En Android, los datos de la app no se incluyen en la copia de seguridad del teléfono en tu cuenta de Google.",
     "Las exportaciones y los textos solo salen del teléfono cuando tú los envías mediante el menú de compartir de Android.")]:
    L[_l].setdefault("nobackup", _nb)
    L[_l].setdefault("share", _sh)
MIC_NOMIRA = {
    "en": "While a practice picture is shown, the app uses the microphone and Android's on-device speech recognition (Android 12 and later) to hear the word; the audio is processed only on your phone and is not recorded, stored or sent. Without on-device recognition or microphone permission, you mark yourself whether the word was right.",
    "nl": "Terwijl een oefenplaatje te zien is, gebruikt de app de microfoon en de spraakherkenning van Android op het apparaat zelf (Android 12 en hoger) om het woord te horen; het geluid wordt alleen op je telefoon verwerkt en niet opgenomen, bewaard of verstuurd. Zonder herkenning op het apparaat of zonder toestemming voor de microfoon geef je zelf aan of het woord goed was.",
    "pl": "Gdy widać obrazek do ćwiczenia, aplikacja używa mikrofonu i rozpoznawania mowy Androida na urządzeniu (Android 12 i nowszy), aby usłyszeć słowo; dźwięk jest przetwarzany tylko na Twoim telefonie i nie jest nagrywany, zapisywany ani wysyłany. Bez rozpoznawania na urządzeniu lub bez zgody na mikrofon sam zaznaczasz, czy słowo było poprawne.",
    "pt": "Enquanto uma imagem de treino é mostrada, a app usa o microfone e o reconhecimento de voz do Android no próprio dispositivo (Android 12 ou posterior) para ouvir a palavra; o som é processado apenas no seu telemóvel e não é gravado, guardado nem enviado. Sem reconhecimento no dispositivo ou sem autorização do microfone, é você que indica se a palavra estava certa.",
    "cs": "Když je zobrazen obrázek k procvičení, aplikace používá mikrofon a rozpoznávání řeči Androidu přímo v zařízení (Android 12 a novější), aby slovo slyšela; zvuk se zpracovává jen ve tvém telefonu a nenahrává se, neukládá ani neodesílá. Bez rozpoznávání v zařízení nebo bez povolení mikrofonu sám označíš, zda bylo slovo správně.",
    "es": "Mientras se muestra una imagen de práctica, la app usa el micrófono y el reconocimiento de voz de Android en el propio dispositivo (Android 12 o posterior) para oír la palabra; el sonido se procesa solo en tu teléfono y no se graba, guarda ni envía. Sin reconocimiento en el dispositivo o sin permiso de micrófono, indicas tú si la palabra era correcta.",
    "it": "Mentre è mostrata un'immagine di esercizio, l'app usa il microfono e il riconoscimento vocale di Android sul dispositivo (Android 12 e successivi) per sentire la parola; l'audio è elaborato solo sul tuo telefono e non viene registrato, salvato né inviato. Senza riconoscimento sul dispositivo o senza permesso per il microfono, segni tu se la parola era giusta.",
    "sv": "Medan en övningsbild visas använder appen mikrofonen och Androids taligenkänning direkt på enheten (Android 12 och senare) för att höra ordet; ljudet behandlas bara på din telefon och spelas inte in, sparas inte och skickas inte. Utan igenkänning på enheten eller utan mikrofontillstånd markerar du själv om ordet var rätt.",
    "de": "Während ein Übungsbild angezeigt wird, nutzt die App das Mikrofon und die Spracherkennung von Android direkt auf dem Gerät (ab Android 12), um das Wort zu hören; der Ton wird nur auf deinem Handy verarbeitet und weder aufgenommen noch gespeichert oder gesendet. Ohne Erkennung auf dem Gerät oder ohne Mikrofonerlaubnis gibst du selbst an, ob das Wort richtig war.",
    "fr": "Pendant qu’une image d’exercice est affichée, l’app utilise le micro et la reconnaissance vocale d’Android directement sur l’appareil (Android 12 et versions ultérieures) pour entendre le mot ; le son est traité uniquement sur votre téléphone et n’est ni enregistré, ni conservé, ni envoyé. Sans reconnaissance sur l’appareil ou sans autorisation du micro, vous indiquez vous-même si le mot était juste.",
}
for _l, _v in MIC_NOMIRA.items():
    L[_l]["mic_nomira"] = _v

# Kürzel (2026-11-29): dictation through Android text-to-speech, strokes scored on the device.
L["en"]["tts_kuerzel"] = "Dictation is read aloud by the text-to-speech engine on your phone; the sentences are spoken on the device and nothing is sent to us. Your finger strokes are compared with the model sign on the phone and then discarded; only the score is kept."
L["de"]["tts_kuerzel"] = "Das Diktat liest die Sprachausgabe deines Handys direkt auf dem Gerät vor; an uns wird dabei nichts gesendet. Deine Striche mit dem Finger werden auf dem Handy mit dem Musterzeichen verglichen und danach verworfen; gespeichert wird nur die Punktzahl."


# Tegnklar (2026-11-29): photos/videos for a person's own sign come from the system photo picker and stay on the phone.
MEDIA_TEGN = {
    "nb": "Bilder og videoer til personens egne tegn velger du selv med Androids bildevelger; appen trenger ingen tillatelse til bildene dine, kopien lagres bare i appen på telefonen og sendes ikke til oss. Ordene leses opp med telefonens egen talesyntese.",
    "da": "Billeder og videoer til personens egne tegn vælger du selv med Androids billedvælger; appen behøver ingen tilladelse til dine billeder, kopien gemmes kun i appen på telefonen og sendes ikke til os. Ordene læses op med telefonens egen talesyntese.",
    "fi": "Henkilön omien viittomien kuvat ja videot valitset itse Androidin kuvavalitsimella; sovellus ei tarvitse lupaa kuviisi, kopio tallennetaan vain sovellukseen puhelimessa eikä sitä lähetetä meille. Sanat luetaan ääneen puhelimen omalla puhesynteesillä.",
    "sv": "Bilder och videor till personens egna tecken väljer du själv med Androids bildväljare; appen behöver ingen behörighet till dina bilder, kopian sparas bara i appen på telefonen och skickas inte till oss. Orden läses upp med telefonens egen talsyntes.",
    "nl": "Foto's en video's voor iemands eigen gebaren kies je zelf met de fotokiezer van Android; de app heeft geen toegang tot je foto's nodig, de kopie wordt alleen in de app op je telefoon bewaard en niet naar ons verstuurd. Woorden worden voorgelezen met de eigen spraakfunctie van je telefoon.",
    "en": "Photos and videos for a person's own signs are chosen by you with Android's photo picker; the app needs no permission for your photos, the copy is kept only inside the app on your phone and is not sent to us. Words are read aloud with the phone's own text-to-speech.",
}
for _l, _v in MEDIA_TEGN.items():
    L[_l]["media_tegn"] = _v


# Ancia (2026-11-30): microphone while measuring, sound analysed in memory on the phone.
MIC_ANCIA = {
    "it": "L'app usa il microfono solo mentre misuri (dopo il tuo permesso). Il suono viene analizzato nella memoria del telefono per calcolare Hz, cent e battimento; non viene mai registrato, salvato né inviato.",
    "de": "Die App nutzt das Mikrofon nur, während du misst (nach deiner Erlaubnis). Der Ton wird im Arbeitsspeicher des Handys ausgewertet, um Hz, Cent und Schwebung zu berechnen; er wird nie aufgenommen, gespeichert oder gesendet.",
    "fr": "L’app n’utilise le micro que pendant que vous mesurez (après votre autorisation). Le son est analysé dans la mémoire du téléphone pour calculer les Hz, les cents et le battement ; il n’est jamais enregistré, conservé ni envoyé.",
    "pl": "Aplikacja używa mikrofonu tylko podczas pomiaru (po Twojej zgodzie). Dźwięk jest analizowany w pamięci telefonu, aby obliczyć Hz, centy i dudnienie; nigdy nie jest nagrywany, zapisywany ani wysyłany.",
    "cs": "Aplikace používá mikrofon jen během měření (po tvém svolení). Zvuk se analyzuje v paměti telefonu, aby se spočítaly Hz, centy a zázněje; nikdy se nenahrává, neukládá ani neodesílá.",
    "en": "The app uses the microphone only while you measure (after you allow it). The sound is analysed in the phone's memory to calculate Hz, cents and beating; it is never recorded, saved or sent.",
}
for _l, _v in MIC_ANCIA.items():
    L[_l]["mic_ancia"] = _v
# Stepsize (2026-11-30): camera used only while measuring, photos processed on the phone and never saved or sent.
CAMERA_FOOT = {
    "de": "Die Kamera wird nur genutzt, während du einen Fuß auf dem Blatt misst (erst nach deiner Erlaubnis). Das Foto wird direkt auf dem Handy ausgewertet und danach verworfen; Fotos werden nie gespeichert oder gesendet, auf dem Handy bleiben nur die Maße in Millimetern.",
    "nl": "De camera wordt alleen gebruikt terwijl je een voet op het blad meet (pas na je toestemming). De foto wordt op je telefoon zelf verwerkt en daarna weggegooid; foto's worden nooit bewaard of verstuurd, alleen de maten in millimeters blijven op je telefoon.",
    "pl": "Aparat jest używany tylko podczas mierzenia stopy na kartce (dopiero po Twojej zgodzie). Zdjęcie jest analizowane bezpośrednio na telefonie, a potem odrzucane; zdjęcia nigdy nie są zapisywane ani wysyłane, na telefonie zostają tylko wymiary w milimetrach.",
    "fr": "L’appareil photo n’est utilisé que pendant la mesure d’un pied sur la feuille (après votre autorisation). La photo est analysée directement sur le téléphone puis supprimée ; les photos ne sont jamais enregistrées ni envoyées, seules les mesures en millimètres restent sur le téléphone.",
    "en": "The camera is used only while you measure a foot on the sheet (after you allow it). The photo is analysed on your phone and then discarded; photos are never saved or sent, only the measurements in millimetres stay on the phone.",
}
for _l, _v in CAMERA_FOOT.items():
    L[_l]["camera_foot"] = _v
L["pl"].setdefault("share", "Eksporty i teksty opuszczają telefon tylko wtedy, gdy sam je wyślesz przez menu udostępniania Androida.")
L["fr"].setdefault("share", "Les exports et les textes ne quittent le téléphone que si vous les envoyez vous-même via le menu de partage d’Android.")
# Bilboka (2026-11-30): receipts/documents via the camera app or photo picker (no permission), calendar intent, widget,
# backups as files the user exports.
MEDIA_BILBOK = {
    "nb": "Kvitteringer og dokumenter legges til med telefonens kameraapp eller Androids bildevelger; appen selv har ingen tillatelse til kamera eller bilder, og kopiene lagres bare i appen på telefonen. Når du legger EU-kontrollen inn i kalenderen, åpnes kalenderappen med avtalen ferdig utfylt; appen har ingen kalendertillatelse. Widgeten på startskjermen viser de neste fristene fra dataene på telefonen. En sikkerhetskopi er en fil du selv eksporterer via delingsmenyen og lagrer der du vil; den sendes ikke til oss.",
    "sv": "Kvitton och dokument läggs till med telefonens kameraapp eller Androids bildväljare; appen själv har ingen behörighet till kamera eller bilder, och kopiorna sparas bara i appen på telefonen. När du lägger in besiktningen i kalendern öppnas kalenderappen med händelsen ifylld; appen har ingen kalenderbehörighet. Widgeten på startskärmen visar de närmaste datumen från uppgifterna på telefonen. En säkerhetskopia är en fil som du själv exporterar via delningsmenyn och sparar där du vill; den skickas inte till oss.",
    "da": "Kvitteringer og dokumenter tilføjes med telefonens kameraapp eller Androids billedvælger; appen selv har ingen tilladelse til kamera eller billeder, og kopierne gemmes kun i appen på telefonen. Når du lægger synet i kalenderen, åbnes kalenderappen med begivenheden udfyldt; appen har ingen kalendertilladelse. Widgetten på startskærmen viser de næste frister ud fra dataene på telefonen. En backup er en fil, som du selv eksporterer via delingsmenuen og gemmer, hvor du vil; den sendes ikke til os.",
    "fi": "Kuitit ja asiakirjat lisätään puhelimen kamerasovelluksella tai Androidin kuvavalitsimella; sovelluksella itsellään ei ole kamera- tai kuvalupaa, ja kopiot tallennetaan vain sovellukseen puhelimessa. Kun lisäät katsastuksen kalenteriin, kalenterisovellus avautuu valmiiksi täytetyn tapahtuman kanssa; sovelluksella ei ole kalenterilupaa. Aloitusnäytön widget näyttää seuraavat määräpäivät puhelimen tiedoista. Varmuuskopio on tiedosto, jonka viet itse jakovalikon kautta ja tallennat haluamaasi paikkaan; sitä ei lähetetä meille.",
    "en": "Receipts and documents are added with your phone's camera app or Android's photo picker; the app itself has no camera or photo permission, and the copies are kept only inside the app on your phone. Adding the inspection date to your calendar opens your calendar app with the event filled in; the app has no calendar permission. The home-screen widget shows your next dates from the data on the phone. A backup is a file that you export yourself through the share menu and keep where you choose; it is not sent to us.",
}
for _l, _v in MEDIA_BILBOK.items():
    L[_l]["media_bilbok"] = _v

# Caseina (2026-12-20): batch photos via the photo picker (no permission), PDF batch card via the share sheet, widget.
MEDIA_CASEINA = {
    "nl": "Foto's van een batch kies je in de fotokiezer van Android; de app heeft geen toestemming voor camera of foto's, en de kopie wordt alleen in de app op je telefoon bewaard. De batchkaart (pdf) verlaat de telefoon alleen als je hem zelf deelt via het deelmenu van Android. De widget op je startscherm toont je rijpende kazen uit de gegevens op de telefoon.",
    "fr": "Les photos d’un lot se choisissent dans le sélecteur de photos d’Android ; l’app n’a aucune autorisation d’appareil photo ni de photos, et la copie reste uniquement dans l’app sur ton téléphone. La fiche de lot (PDF) ne quitte le téléphone que si tu la partages toi-même via le menu de partage d’Android. Le widget de l’écran d’accueil affiche tes fromages en affinage à partir des données du téléphone.",
    "pl": "Zdjęcia partii wybierasz w selektorze zdjęć Androida; aplikacja nie ma uprawnień do aparatu ani zdjęć, a kopia jest przechowywana tylko w aplikacji na telefonie. Karta partii (PDF) opuszcza telefon tylko wtedy, gdy sam ją udostępnisz przez menu udostępniania Androida. Widżet na ekranie głównym pokazuje dojrzewające sery na podstawie danych w telefonie.",
    "cs": "Fotky várky vybíráš ve výběru fotek Androidu; aplikace nemá oprávnění k fotoaparátu ani k fotkám a kopie zůstává jen v aplikaci v telefonu. Karta várky (PDF) opustí telefon jen tehdy, když ji sám sdílíš přes nabídku sdílení Androidu. Widget na ploše ukazuje tvé zrající sýry z dat v telefonu.",
    "it": "Le foto di un lotto si scelgono nel selettore di foto di Android; l’app non ha permessi per fotocamera o foto e la copia resta solo nell’app sul telefono. La scheda del lotto (PDF) lascia il telefono solo se la condividi tu tramite il menu di condivisione di Android. Il widget della schermata Home mostra i formaggi in stagionatura dai dati sul telefono.",
    "de": "Fotos einer Charge wählst du in der Fotoauswahl von Android; die App hat keine Kamera- oder Fotoberechtigung, und die Kopie wird nur in der App auf deinem Handy gespeichert. Die Chargenkarte (PDF) verlässt das Handy nur, wenn du sie selbst über das Teilen-Menü von Android teilst. Das Widget auf dem Startbildschirm zeigt deine reifenden Käse aus den Daten auf dem Handy.",
    "en": "Photos of a batch are chosen in Android's photo picker; the app has no camera or photo permission, and the copy is kept only inside the app on your phone. The batch card (PDF) leaves the phone only if you share it yourself through Android's share menu. The home-screen widget shows your ripening cheeses from the data on the phone.",
}
for _l, _v in MEDIA_CASEINA.items():
    L[_l]["media_caseina"] = _v



# Riseplan (2026-12-27): journal photos via the photo picker (no permission), bake card image via the share sheet.
MEDIA_RISEPLAN = {
    "de": "Fotos für dein Backtagebuch wählst du in der Fotoauswahl von Android; die App hat keine Kamera- oder Fotoberechtigung, und die Kopie wird nur in der App auf deinem Handy gespeichert. Eine Brotkarte (Bild) verlässt das Handy nur, wenn du sie selbst über das Teilen-Menü von Android teilst.",
    "nl": "Foto's voor je bakdagboek kies je in de fotokiezer van Android; de app heeft geen toestemming voor camera of foto's, en de kopie wordt alleen in de app op je telefoon bewaard. Een broodkaart (afbeelding) verlaat de telefoon alleen als je hem zelf deelt via het deelmenu van Android.",
    "sv": "Foton till din bakdagbok väljer du i Androids bildväljare; appen har ingen behörighet till kamera eller bilder, och kopian sparas bara i appen på telefonen. Ett brödkort (bild) lämnar telefonen bara om du själv delar det via Androids delningsmeny.",
    "nb": "Bilder til bakedagboken velger du i Androids bildevelger; appen har ingen tillatelse til kamera eller bilder, og kopien lagres bare i appen på telefonen. Et brødkort (bilde) forlater telefonen bare hvis du selv deler det via Androids delingsmeny.",
    "da": "Billeder til din bagedagbog vælger du i Androids billedvælger; appen har ingen tilladelse til kamera eller billeder, og kopien gemmes kun i appen på telefonen. Et brødkort (billede) forlader kun telefonen, hvis du selv deler det via Androids delingsmenu.",
    "fi": "Leivontapäiväkirjan kuvat valitset Androidin kuvavalitsimella; sovelluksella ei ole kamera- tai kuvalupaa, ja kopio tallennetaan vain sovellukseen puhelimessa. Leipäkortti (kuva) lähtee puhelimesta vain, jos jaat sen itse Androidin jakovalikon kautta.",
    "en": "Photos for your bake journal are chosen in Android's photo picker; the app has no camera or photo permission, and the copy is kept only inside the app on your phone. A bread card (image) leaves the phone only if you share it yourself through Android's share menu.",
}
for _l, _v in MEDIA_RISEPLAN.items():
    L[_l]["media_riseplan"] = _v

# Kodexo (2026-12-06): Czech backup sentence and the Slovak page section.
L["cs"].setdefault("backup", "Pokud máš v nastavení telefonu zapnuté zálohování, může Android zahrnout data aplikace do zálohy do tvého účtu Google; tuto zálohu spravuje Google, ne my.")
L["sk"] = dict(about="Aplikácia a vydavateľ", also="aj ako",
    ident="Tieto zásady ochrany súkromia platia pre aplikáciu pre Android {play} na Google Play (balík {pkg}) a pre aplikáciu pre iPhone {ios} v App Store. Na Google Play aplikáciu vydáva Baytech B.V., v App Store Mustafa Utku Bayık. Kontakt: {mail}.",
    intro="Verzia pre Android z Google Play neobsahuje žiadne analytické ani reklamné SDK a neodosiela štatistiky používania: čo zadáš, zostáva v tvojom zariadení a nič sa k nám neodosiela. Časti týchto zásad o štatistikách používania (Google Analytics for Firebase), nákupoch cez Apple a hodnoteniach cez Apple platia len pre verziu pre iPhone.",
    backup="Ak máš v nastaveniach telefónu zapnuté zálohovanie, Android môže zahrnúť údaje aplikácie do zálohy do tvojho účtu Google; túto zálohu spravuje Google, nie my.",
    nobackup="V Androide sú údaje aplikácie vylúčené zo zálohy telefónu do tvojho účtu Google.",
    buy=f"Nákupy prebiehajú cez Google Play Billing; nedostávame žiadne platobné údaje. Platia {gp('zásady ochrany súkromia Google')}.",
    share="Exporty a texty opustia telefón len vtedy, keď ich sám pošleš cez ponuku zdieľania Androidu.",
    review="Hodnotenie používa dialóg na hodnotenie v aplikácii od Google Play, ktorý spravuje Google.",
    notif="Pripomienky sú miestne oznámenia v tvojom zariadení; od Androidu 13 aplikácia najprv požiada o povolenie zobrazovať oznámenia.")

# Sonitens (2026-12-06): microphone while measuring a belt, sound analysed in memory on the phone.
MIC_BELT = {
    "de": "Die App nutzt das Mikrofon nur, während du misst (nach deiner Erlaubnis). Der Ton des Riemens wird im Arbeitsspeicher des Handys ausgewertet, um Frequenz und Spannung zu berechnen; er wird nie aufgenommen, gespeichert oder gesendet. Ohne Erlaubnis kannst du die Werte von Hand eingeben.",
    "fr": "L’app n’utilise le micro que pendant que vous mesurez (après votre autorisation). Le son de la courroie est analysé dans la mémoire du téléphone pour calculer la fréquence et la tension ; il n’est jamais enregistré, conservé ni envoyé. Sans l’autorisation, vous pouvez saisir les valeurs à la main.",
    "it": "L'app usa il microfono solo mentre misuri (dopo il tuo permesso). Il suono della cinghia viene analizzato nella memoria del telefono per calcolare frequenza e tensione; non viene mai registrato, salvato né inviato. Senza il permesso puoi inserire i valori a mano.",
    "es": "La app usa el micrófono solo mientras mides (después de tu permiso). El sonido de la correa se analiza en la memoria del teléfono para calcular la frecuencia y la tensión; nunca se graba, se guarda ni se envía. Sin el permiso puedes introducir los valores a mano.",
    "pl": "Aplikacja używa mikrofonu tylko podczas pomiaru (po Twojej zgodzie). Dźwięk paska jest analizowany w pamięci telefonu, aby obliczyć częstotliwość i napięcie; nigdy nie jest nagrywany, zapisywany ani wysyłany. Bez zgody możesz wpisać wartości ręcznie.",
    "nl": "De app gebruikt de microfoon alleen terwijl je meet (na je toestemming). Het geluid van de riem wordt in het werkgeheugen van de telefoon geanalyseerd om frequentie en spanning te berekenen; het wordt nooit opgenomen, bewaard of verstuurd. Zonder toestemming kun je de waarden met de hand invoeren.",
    "cs": "Aplikace používá mikrofon jen během měření (po tvém svolení). Zvuk řemene se analyzuje v paměti telefonu, aby se spočítala frekvence a napnutí; nikdy se nenahrává, neukládá ani neodesílá. Bez svolení můžeš hodnoty zadat ručně.",
    "en": "The app uses the microphone only while you measure (after you allow it). The belt's sound is analysed in the phone's memory to calculate frequency and tension; it is never recorded, saved or sent. Without the permission you can enter the values by hand.",
}
for _l, _v in MIC_BELT.items():
    L[_l]["mic_belt"] = _v

# Repliko (2026-12-06): microphone while it is your turn (on-device recognition, opt-in online recognition by Google)
# and the ML Kit document scanner.
MIC_REPLIKO = {
    "nl": "Als je je tekst hardop zegt, luistert de app via de microfoon (na je toestemming) alleen terwijl jij aan de beurt bent. Standaard herkent je telefoon de woorden op het apparaat zelf; het geluid wordt door de app niet bewaard of verstuurd. Zet je de instelling voor online herkenning door Google aan (standaard uit), dan kan de spraakdienst van je telefoon het geluid naar Google sturen; het komt nooit bij ons. Zonder microfoon kun je je tekst typen. Een papieren script scan je met de documentscanner van Google Play-services; de app zelf heeft geen cameratoestemming en de tekst wordt op je telefoon herkend.",
    "pl": "Gdy mówisz swój tekst na głos, aplikacja słucha przez mikrofon (po Twojej zgodzie) tylko wtedy, gdy jest Twoja kolej. Domyślnie telefon rozpoznaje słowa bezpośrednio na urządzeniu; aplikacja nie zapisuje ani nie wysyła dźwięku. Jeśli włączysz ustawienie rozpoznawania online przez Google (domyślnie wyłączone), usługa mowy w telefonie może wysłać dźwięk do Google; nigdy nie trafia on do nas. Bez mikrofonu możesz wpisywać tekst. Papierowy scenariusz skanujesz skanerem dokumentów z usług Google Play; sama aplikacja nie ma uprawnienia do aparatu, a tekst jest rozpoznawany na Twoim telefonie.",
    "fr": "Lorsque vous dites votre texte à voix haute, l’app écoute par le micro (après votre autorisation) uniquement quand c’est votre tour. Par défaut, le téléphone reconnaît les mots sur l’appareil ; l’app n’enregistre ni n’envoie le son. Si vous activez le réglage de reconnaissance en ligne par Google (désactivé par défaut), le service vocal du téléphone peut envoyer le son à Google ; il ne nous parvient jamais. Sans micro, vous pouvez taper votre texte. Un script papier se scanne avec le scanner de documents des services Google Play ; l’app elle-même n’a pas d’autorisation d’appareil photo et le texte est reconnu sur votre téléphone.",
    "it": "Quando dici la tua battuta ad alta voce, l'app ascolta tramite il microfono (dopo il tuo permesso) solo mentre è il tuo turno. Per impostazione predefinita il telefono riconosce le parole sul dispositivo; l'app non salva né invia l'audio. Se attivi l'impostazione per il riconoscimento online di Google (disattivata per impostazione predefinita), il servizio vocale del telefono può inviare l'audio a Google; non arriva mai a noi. Senza microfono puoi digitare il testo. Un copione cartaceo si scansiona con lo scanner di documenti dei servizi Google Play; l'app non ha l'autorizzazione per la fotocamera e il testo viene riconosciuto sul tuo telefono.",
    "es": "Cuando dices tu texto en voz alta, la app escucha por el micrófono (después de tu permiso) solo mientras es tu turno. De forma predeterminada, el teléfono reconoce las palabras en el propio dispositivo; la app no guarda ni envía el audio. Si activas el ajuste de reconocimiento en línea de Google (desactivado de forma predeterminada), el servicio de voz del teléfono puede enviar el audio a Google; nunca nos llega a nosotros. Sin micrófono puedes escribir tu texto. Un guion en papel se escanea con el escáner de documentos de los servicios de Google Play; la app no tiene permiso de cámara y el texto se reconoce en tu teléfono.",
    "de": "Wenn du deinen Text laut sprichst, hört die App über das Mikrofon (nach deiner Erlaubnis) nur zu, während du an der Reihe bist. Standardmäßig erkennt dein Handy die Wörter direkt auf dem Gerät; der Ton wird von der App weder gespeichert noch gesendet. Schaltest du die Einstellung für die Online-Erkennung durch Google ein (standardmäßig aus), kann der Sprachdienst deines Handys den Ton an Google senden; er erreicht uns nie. Ohne Mikrofon kannst du deinen Text tippen. Ein Papierskript scannst du mit dem Dokumentenscanner der Google-Play-Dienste; die App selbst hat keine Kameraberechtigung, und der Text wird auf deinem Handy erkannt.",
    "en": "When you say your lines aloud, the app listens through the microphone (after you allow it) only while it is your turn. By default your phone recognises the words on the device; the app does not save or send the audio. If you turn on the setting for online recognition by Google (off by default), the phone's speech service may send the audio to Google; it never reaches us. Without the microphone you can type your lines. A paper script is scanned with the document scanner of Google Play services; the app itself has no camera permission and the text is recognised on your phone.",
}
for _l, _v in MIC_REPLIKO.items():
    L[_l]["mic_repliko"] = _v

# Hlasko (2026-12-06): Hungarian, Romanian and Greek page sections, the speech sentence and the reminders / intents sentence.
L["hu"] = dict(about="Alkalmazás és kiadó", also="más néven",
    ident="Ez az adatvédelmi tájékoztató a Google Playen elérhető {play} Android-alkalmazásra (csomag: {pkg}) és az App Store-ban elérhető {ios} iPhone-alkalmazásra vonatkozik. A Google Playen az alkalmazás kiadója a Baytech B.V., az App Store-ban Mustafa Utku Bayık. Kapcsolat: {mail}.",
    intro="A Google Playről letöltött Android-verzió nem tartalmaz elemző vagy hirdetési SDK-t, és nem küld használati statisztikát: amit megadsz, az eszközödön marad, és semmi nem jut el hozzánk. A tájékoztató használati statisztikáról (Google Analytics for Firebase), Apple-vásárlásokról és Apple-értékelésekről szóló részei csak az iPhone-verzióra vonatkoznak.",
    backup="Ha a telefon beállításaiban be van kapcsolva a biztonsági mentés, az Android az alkalmazás adatait is belefoglalhatja a Google-fiókodba készülő mentésbe; ezt a mentést a Google kezeli, nem mi.",
    nobackup="Androidon az alkalmazás adatai nem kerülnek bele a telefon Google-fiókodba készülő biztonsági mentésébe.",
    buy=f"A vásárlás a Google Play Billing rendszerén keresztül történik; fizetési adatokat nem kapunk. A {gp('Google adatvédelmi irányelvei')} érvényesek.",
    share="Az exportok és szövegek csak akkor hagyják el a telefont, ha te magad küldöd el őket az Android megosztás menüjén keresztül.",
    review="Az értékelés a Google Play alkalmazáson belüli értékelő ablakát használja, amelyet a Google kezel.",
    notif="Az emlékeztetők helyi értesítések az eszközödön; Android 13-tól az alkalmazás először engedélyt kér az értesítések megjelenítéséhez.")
L["ro"] = dict(about="Aplicația și editorul", also="și ca",
    ident="Această politică de confidențialitate se aplică aplicației Android {play} de pe Google Play (pachet {pkg}) și aplicației pentru iPhone {ios} din App Store. Pe Google Play, aplicația este publicată de Baytech B.V.; în App Store, de Mustafa Utku Bayık. Contact: {mail}.",
    intro="Versiunea Android de pe Google Play nu conține niciun SDK de analiză sau de publicitate și nu trimite statistici de utilizare: ce introduci rămâne pe dispozitivul tău și nu ne este trimis nimic. Părțile acestei politici despre statisticile de utilizare (Google Analytics for Firebase), cumpărăturile prin Apple și evaluările prin Apple se aplică doar versiunii pentru iPhone.",
    backup="Dacă backupul este activat în setările telefonului, Android poate include datele aplicației în backupul din contul tău Google; acel backup este gestionat de Google, nu de noi.",
    nobackup="Pe Android, datele aplicației sunt excluse din backupul telefonului în contul tău Google.",
    buy=f"Cumpărăturile se fac prin Google Play Billing; nu primim date de plată. Se aplică {gp('politica de confidențialitate Google')}.",
    share="Exporturile și textele părăsesc telefonul doar când le trimiți tu prin meniul de partajare al Android.",
    review="Evaluările folosesc fereastra de evaluare din aplicație a Google Play, gestionată de Google.",
    notif="Mementourile sunt notificări locale pe dispozitivul tău; de la Android 13, aplicația cere mai întâi permisiunea de a afișa notificări.")
L["el"] = dict(about="Εφαρμογή και εκδότης", also="επίσης ως",
    ident="Η παρούσα πολιτική απορρήτου ισχύει για την εφαρμογή Android {play} στο Google Play (πακέτο {pkg}) και για την εφαρμογή iPhone {ios} στο App Store. Στο Google Play η εφαρμογή εκδίδεται από την Baytech B.V. και στο App Store από τον Mustafa Utku Bayık. Επικοινωνία: {mail}.",
    intro="Η έκδοση Android από το Google Play δεν περιέχει SDK ανάλυσης ή διαφήμισης και δεν στέλνει στατιστικά χρήσης: ό,τι καταχωρείς μένει στη συσκευή σου και τίποτα δεν αποστέλλεται σε εμάς. Τα μέρη αυτής της πολιτικής για τα στατιστικά χρήσης (Google Analytics for Firebase), τις αγορές μέσω Apple και τις αξιολογήσεις μέσω Apple ισχύουν μόνο για την έκδοση iPhone.",
    backup="Αν η δημιουργία αντιγράφων ασφαλείας είναι ενεργή στις ρυθμίσεις του τηλεφώνου, το Android μπορεί να συμπεριλάβει τα δεδομένα της εφαρμογής στο αντίγραφο ασφαλείας στον λογαριασμό σου Google· αυτό το αντίγραφο το διαχειρίζεται η Google, όχι εμείς.",
    nobackup="Στο Android τα δεδομένα της εφαρμογής εξαιρούνται από το αντίγραφο ασφαλείας του τηλεφώνου στον λογαριασμό σου Google.",
    buy=f"Οι αγορές γίνονται μέσω του Google Play Billing· δεν λαμβάνουμε στοιχεία πληρωμής. Ισχύει η {gp('πολιτική απορρήτου της Google')}.",
    share="Οι εξαγωγές και τα κείμενα φεύγουν από το τηλέφωνο μόνο όταν τα στέλνεις εσύ μέσω του μενού κοινοποίησης του Android.",
    review="Οι αξιολογήσεις χρησιμοποιούν το παράθυρο αξιολόγησης εντός εφαρμογής του Google Play, το οποίο διαχειρίζεται η Google.",
    notif="Οι υπενθυμίσεις είναι τοπικές ειδοποιήσεις στη συσκευή σου· από το Android 13 και μετά η εφαρμογή ζητά πρώτα άδεια για να εμφανίζει ειδοποιήσεις.")
MIC_HLASKO = {
    "sk": "Keď vyslovíš príkaz, aplikácia používa mikrofón (po tvojom povolení) len počas počúvania. Reč rozpoznáva hlasová služba telefónu, priamo v telefóne, ak je jazyk nainštalovaný; aplikácia zvuk nenahráva, neukladá ani neodosiela a dostane len rozpoznaný text, ktorý zostáva v telefóne. Len ak zapneš rozpoznávanie online (predvolene vypnuté), môže zvuk na rozpoznanie dostať táto služba (zvyčajne Google); k nám sa nikdy nedostane. Bez toho môžeš príkazy písať.",
    "cs": "Když vyslovíš příkaz, aplikace používá mikrofon (po tvém svolení) jen během poslechu. Řeč rozpoznává hlasová služba telefonu, přímo v telefonu, pokud je jazyk nainstalovaný; aplikace zvuk nenahrává, neukládá ani neodesílá a dostane jen rozpoznaný text, který zůstává v telefonu. Jen pokud zapneš rozpoznávání online (ve výchozím stavu vypnuté), může zvuk k rozpoznání dostat tato služba (obvykle Google); k nám se nikdy nedostane. Bez toho můžeš příkazy psát.",
    "pl": "Gdy wypowiadasz polecenie, aplikacja używa mikrofonu (po Twojej zgodzie) tylko podczas słuchania. Mowę rozpoznaje usługa mowy w telefonie, bezpośrednio na urządzeniu, jeśli język jest zainstalowany; aplikacja nie nagrywa, nie zapisuje ani nie wysyła dźwięku i otrzymuje tylko rozpoznany tekst, który zostaje w telefonie. Tylko jeśli włączysz rozpoznawanie online (domyślnie wyłączone), ta usługa (zwykle Google) może otrzymać dźwięk do rozpoznania; nigdy nie trafia on do nas. Bez tego możesz wpisywać polecenia.",
    "hu": "Amikor kimondasz egy parancsot, az alkalmazás csak a hallgatás idejére használja a mikrofont (az engedélyed után). A beszédet a telefon beszédszolgáltatása ismeri fel, magán a telefonon, ha a nyelv telepítve van; az alkalmazás nem rögzít, nem ment és nem küld el hangot, csak a felismert szöveget kapja meg, amely a telefonon marad. Csak ha bekapcsolod az online felismerést (alapból ki van kapcsolva), kaphatja meg a hangot felismerésre ez a szolgáltatás (általában a Google); hozzánk soha nem jut el. Enélkül begépelheted a parancsokat.",
    "ro": "Când rostești o comandă, aplicația folosește microfonul (după ce îți dai permisiunea) doar cât timp ascultă. Vorbirea este recunoscută de serviciul vocal al telefonului, chiar pe telefon, dacă limba este instalată; aplicația nu înregistrează, nu salvează și nu trimite sunetul și primește doar textul recunoscut, care rămâne pe telefon. Numai dacă activezi recunoașterea online (dezactivată implicit), acest serviciu (de obicei Google) poate primi sunetul pentru recunoaștere; nu ajunge niciodată la noi. Fără ea poți tasta comenzile.",
    "el": "Όταν λες μια εντολή, η εφαρμογή χρησιμοποιεί το μικρόφωνο (αφού το επιτρέψεις) μόνο όσο ακούει. Την ομιλία την αναγνωρίζει η υπηρεσία ομιλίας του τηλεφώνου, πάνω στο ίδιο το τηλέφωνο όταν η γλώσσα είναι εγκατεστημένη· η εφαρμογή δεν ηχογραφεί, δεν αποθηκεύει και δεν στέλνει ήχο και λαμβάνει μόνο το κείμενο που αναγνωρίστηκε, το οποίο μένει στο τηλέφωνο. Μόνο αν ενεργοποιήσεις την online αναγνώριση (απενεργοποιημένη από προεπιλογή) μπορεί αυτή η υπηρεσία (συνήθως η Google) να λάβει τον ήχο για αναγνώριση· σε εμάς δεν φτάνει ποτέ. Χωρίς αυτήν μπορείς να πληκτρολογείς τις εντολές.",
    "en": "When you speak a command, the app uses the microphone (after you allow it) only while it is listening. Speech is recognised by your phone's speech service, on the phone itself when the language is installed; the app does not record, save or send audio and receives only the recognised text, which stays on your phone. Only if you turn on online recognition (off by default) may that service (usually Google) receive the audio for recognition; it never reaches us. Without it you can type your commands.",
}
INTENTS_HLASKO = {
    "sk": "Pripomienky a časovače, ktoré nastavíš, zazvonia ako miestne oznámenia; ak povolíš „Budíky a pripomienky“, presne načas, inak približne, a po reštarte telefónu sa nastavia znova. Udalosti v kalendári, správy a hovory sa otvoria vyplnené v aplikácii kalendára, správ alebo telefónu a potvrdíš ich ty; aplikácia nemá povolenie ku kalendáru, kontaktom, SMS ani telefónu. Kontakt, ktorý raz vyberieš v systémovom výbere, si aplikácia zapamätá (meno a číslo) len v telefóne. Nákupný zoznam opustí telefón len vtedy, keď ho sám pošleš cez ponuku zdieľania Androidu.",
    "cs": "Připomínky a časovače, které nastavíš, zazvoní jako místní oznámení; pokud povolíš „Budíky a připomenutí“, přesně načas, jinak přibližně, a po restartu telefonu se nastaví znovu. Události v kalendáři, zprávy a hovory se otevřou vyplněné v aplikaci kalendáře, zpráv nebo telefonu a potvrdíš je ty; aplikace nemá oprávnění ke kalendáři, kontaktům, SMS ani telefonu. Kontakt, který jednou vybereš v systémovém výběru, si aplikace zapamatuje (jméno a číslo) jen v telefonu. Nákupní seznam opustí telefon jen tehdy, když ho sám pošleš přes nabídku sdílení Androidu.",
    "pl": "Ustawione przez Ciebie przypomnienia i minutniki dzwonią jako lokalne powiadomienia; jeśli zezwolisz na „Alarmy i przypomnienia”, dokładnie o czasie, w przeciwnym razie w przybliżeniu, a po ponownym uruchomieniu telefonu są ustawiane od nowa. Wydarzenia w kalendarzu, wiadomości i połączenia otwierają się wypełnione w aplikacji kalendarza, wiadomości lub telefonu i to Ty je zatwierdzasz; aplikacja nie ma uprawnień do kalendarza, kontaktów, SMS ani telefonu. Kontakt wybrany raz w systemowym selektorze aplikacja zapamiętuje (imię i numer) tylko w telefonie. Lista zakupów opuszcza telefon tylko wtedy, gdy sam wyślesz ją przez menu udostępniania Androida.",
    "hu": "Az általad beállított emlékeztetők és időzítők helyi értesítésként szólalnak meg; ha engedélyezed az „Ébresztések és emlékeztetők” lehetőséget, pontosan, különben hozzávetőleg, és a telefon újraindítása után újra beállítódnak. A naptáresemények, üzenetek és hívások kitöltve nyílnak meg a naptár-, üzenet- vagy telefonalkalmazásban, és te hagyod jóvá őket; az alkalmazásnak nincs naptár-, névjegy-, SMS- vagy telefonengedélye. A rendszer névjegyválasztójában egyszer kiválasztott névjegyet (nevet és számot) az alkalmazás csak a telefonon jegyzi meg. A bevásárlólista csak akkor hagyja el a telefont, ha te magad küldöd el az Android megosztás menüjén keresztül.",
    "ro": "Mementourile și cronometrele pe care le setezi sună ca notificări locale; dacă permiți „Alarme și mementouri”, exact la timp, altfel aproximativ, și sunt setate din nou după repornirea telefonului. Evenimentele din calendar, mesajele și apelurile se deschid completate în aplicația de calendar, de mesaje sau de telefon și le confirmi tu; aplicația nu are permisiune pentru calendar, contacte, SMS sau telefon. Un contact ales o dată în selectorul de sistem este reținut de aplicație (nume și număr) doar pe telefon. Lista de cumpărături părăsește telefonul doar când o trimiți tu prin meniul de partajare al Android.",
    "el": "Οι υπενθυμίσεις και τα χρονόμετρα που ορίζεις χτυπούν ως τοπικές ειδοποιήσεις· αν επιτρέψεις τα «Ξυπνητήρια και υπενθυμίσεις», ακριβώς στην ώρα τους, αλλιώς κατά προσέγγιση, και ορίζονται ξανά μετά από επανεκκίνηση του τηλεφώνου. Τα συμβάντα ημερολογίου, τα μηνύματα και οι κλήσεις ανοίγουν συμπληρωμένα στην εφαρμογή ημερολογίου, μηνυμάτων ή τηλεφώνου και τα επιβεβαιώνεις εσύ· η εφαρμογή δεν έχει άδεια για ημερολόγιο, επαφές, SMS ή τηλέφωνο. Μια επαφή που επιλέγεις μία φορά στον επιλογέα του συστήματος τη θυμάται η εφαρμογή (όνομα και αριθμό) μόνο στο τηλέφωνο. Η λίστα για ψώνια φεύγει από το τηλέφωνο μόνο όταν τη στέλνεις εσύ μέσω του μενού κοινοποίησης του Android.",
    "en": "Reminders and timers you set ring as local notifications; if you allow “Alarms & reminders”, they ring at the exact time, otherwise approximately, and they are set again after the phone restarts. Calendar events, messages and calls open filled in in your calendar, messaging or phone app, and you confirm them yourself; the app has no calendar, contacts, SMS or phone permission. A contact you pick once in the system picker is remembered by the app (name and number) only on your phone. The shopping list leaves the phone only when you send it yourself through Android's share menu.",
}
for _l in MIC_HLASKO:
    L[_l]["mic_hlasko"] = MIC_HLASKO[_l]
    L[_l]["intents_hlasko"] = INTENTS_HLASKO[_l]

# Declino, Jaktpass, Dactyla (2026-12-06): ML Kit text recognition / translation (Declino), ML Kit document scanner
# (Jaktpass), MediaPipe hand recognition with the front camera (Dactyla).
MLKIT_DECLINO = {
    "de": "Die App nutzt die Kamera nur, solange der Scanner geöffnet ist, oder ein Foto, das du in der Fotoauswahl des Systems wählst. Der Text wird mit Google ML Kit direkt auf deinem Handy erkannt; Fotos und Texte werden weder gespeichert noch gesendet. Für die Übersetzung lädt ML Kit einmalig ein Sprachmodell von Google herunter und übersetzt danach auf dem Gerät. ML Kit kann Google technische Diagnosedaten senden (Geräte- und App-Informationen, Leistungswerte, eine Installationskennung), damit die Erkennung funktioniert; diese Daten erreichen uns nicht.",
    "nl": "De app gebruikt de camera alleen zolang de scanner open is, of een foto die je kiest in de fotokiezer van het systeem. De tekst wordt met Google ML Kit op je telefoon zelf herkend; foto's en teksten worden niet bewaard of verstuurd. Voor de vertaling downloadt ML Kit eenmalig een taalmodel van Google en vertaalt daarna op het toestel. ML Kit kan Google technische diagnosegegevens sturen (apparaat- en app-informatie, prestatiegegevens, een installatie-ID) zodat de herkenning werkt; die gegevens komen niet bij ons.",
    "it": "L'app usa la fotocamera solo mentre lo scanner è aperto, oppure una foto che scegli nel selettore di foto del sistema. Il testo viene riconosciuto con Google ML Kit direttamente sul telefono; foto e testi non vengono salvati né inviati. Per la traduzione ML Kit scarica una volta un modello linguistico da Google e poi traduce sul dispositivo. ML Kit può inviare a Google dati diagnostici tecnici (informazioni su dispositivo e app, prestazioni, un identificativo di installazione) per far funzionare il riconoscimento; questi dati non arrivano a noi.",
    "es": "La app usa la cámara solo mientras el escáner está abierto, o una foto que eliges en el selector de fotos del sistema. El texto se reconoce con Google ML Kit en el propio teléfono; las fotos y los textos no se guardan ni se envían. Para la traducción, ML Kit descarga una vez un modelo de idioma de Google y después traduce en el dispositivo. ML Kit puede enviar a Google datos técnicos de diagnóstico (información del dispositivo y de la app, rendimiento, un identificador de instalación) para que el reconocimiento funcione; esos datos no nos llegan a nosotros.",
    "fr": "L’app n’utilise l’appareil photo que lorsque le scanner est ouvert, ou une photo que vous choisissez dans le sélecteur de photos du système. Le texte est reconnu avec Google ML Kit directement sur le téléphone ; photos et textes ne sont ni enregistrés ni envoyés. Pour la traduction, ML Kit télécharge une fois un modèle de langue depuis Google, puis traduit sur l’appareil. ML Kit peut envoyer à Google des données techniques de diagnostic (informations sur l’appareil et l’app, performances, un identifiant d’installation) pour que la reconnaissance fonctionne ; ces données ne nous parviennent pas.",
    "pl": "Aplikacja używa aparatu tylko wtedy, gdy skaner jest otwarty, albo zdjęcia, które wybierzesz w systemowym selektorze zdjęć. Tekst jest rozpoznawany przez Google ML Kit bezpośrednio w telefonie; zdjęcia i teksty nie są zapisywane ani wysyłane. Do tłumaczenia ML Kit jednorazowo pobiera model językowy od Google, a potem tłumaczy na urządzeniu. ML Kit może wysyłać do Google techniczne dane diagnostyczne (informacje o urządzeniu i aplikacji, wydajność, identyfikator instalacji), aby rozpoznawanie działało; te dane nie trafiają do nas.",
    "en": "The app uses the camera only while the scanner is open, or a photo you choose in the system photo picker. The text is recognised with Google ML Kit on your phone itself; photos and texts are not saved or sent. For translation, ML Kit downloads a language model from Google once and then translates on the device. ML Kit may send Google technical diagnostics (device and app information, performance data, an installation identifier) so that recognition works; this data does not reach us.",
}
SCAN_JAKTPASS = {
    "nb": "Bilder av kortene tar du med dokumentskanneren i Google Play-tjenester (appen selv har ingen kameratillatelse) eller velger i systemets bildevelger; bildene lagres bare i appen på telefonen og sendes ikke til oss. Skanneren (Google ML Kit) kan sende Google tekniske diagnosedata (enhets- og appinformasjon, ytelse, en installasjons-ID) slik at den fungerer; disse dataene når ikke oss.",
    "sv": "Bilder av korten tar du med dokumentskannern i Google Play-tjänster (appen själv har ingen kamerabehörighet) eller väljer i systemets bildväljare; bilderna sparas bara i appen på telefonen och skickas inte till oss. Skannern (Google ML Kit) kan skicka tekniska diagnosdata till Google (enhets- och appinformation, prestanda, ett installations-ID) så att den fungerar; dessa data når inte oss.",
    "da": "Billeder af kortene tager du med dokumentscanneren i Google Play-tjenester (appen selv har ingen kameratilladelse) eller vælger i systemets billedvælger; billederne gemmes kun i appen på telefonen og sendes ikke til os. Scanneren (Google ML Kit) kan sende Google tekniske diagnosedata (enheds- og appoplysninger, ydeevne, et installations-id), så den virker; disse data når ikke os.",
    "de": "Fotos deiner Karten machst du mit dem Dokumentenscanner der Google-Play-Dienste (die App selbst hat keine Kameraberechtigung) oder wählst sie in der Fotoauswahl des Systems; die Bilder bleiben nur in der App auf deinem Handy und werden nicht an uns gesendet. Der Scanner (Google ML Kit) kann Google technische Diagnosedaten senden (Geräte- und App-Informationen, Leistungswerte, eine Installationskennung), damit er funktioniert; diese Daten erreichen uns nicht.",
    "fi": "Korttien kuvat otat Google Play -palveluiden asiakirjaskannerilla (sovelluksella itsellään ei ole kameran käyttöoikeutta) tai valitset järjestelmän kuvavalitsimesta; kuvat tallentuvat vain sovellukseen puhelimessasi eikä niitä lähetetä meille. Skanneri (Google ML Kit) voi lähettää Googlelle teknisiä diagnostiikkatietoja (laite- ja sovellustiedot, suorituskyky, asennustunniste), jotta se toimii; nämä tiedot eivät tule meille.",
    "en": "You take photos of your cards with the document scanner in Google Play services (the app itself has no camera permission) or choose them in the system photo picker; the pictures stay only in the app on your phone and are not sent to us. The scanner (Google ML Kit) may send Google technical diagnostics (device and app information, performance data, an installation identifier) so that it works; this data does not reach us.",
}
CAMERA_DACTYLA = {
    "it": "L'app usa la fotocamera frontale (dopo il tuo permesso) solo mentre ti eserciti. La posizione della mano viene riconosciuta direttamente sul telefono con MediaPipe di Google, il cui modello è incluso nell'app; il riconoscimento non usa Internet. Le immagini della fotocamera vengono analizzate in memoria e mai salvate o inviate, né a noi né a Google.",
    "pl": "Aplikacja używa przedniej kamery (po Twojej zgodzie) tylko podczas ćwiczeń. Układ dłoni jest rozpoznawany bezpośrednio w telefonie za pomocą MediaPipe od Google, którego model jest zawarty w aplikacji; rozpoznawanie nie korzysta z internetu. Obraz z kamery jest analizowany w pamięci i nigdy nie jest zapisywany ani wysyłany – ani do nas, ani do Google.",
    "cs": "Aplikace používá přední kameru (po tvém svolení) jen během cvičení. Tvar ruky se rozpoznává přímo v telefonu pomocí MediaPipe od Googlu, jehož model je součástí aplikace; rozpoznávání nepoužívá internet. Obraz z kamery se analyzuje v paměti a nikdy se neukládá ani neodesílá – ani nám, ani Googlu.",
    "es": "La app usa la cámara frontal (después de tu permiso) solo mientras practicas. La forma de la mano se reconoce en el propio teléfono con MediaPipe de Google, cuyo modelo va incluido en la app; el reconocimiento no usa Internet. Las imágenes de la cámara se analizan en memoria y nunca se guardan ni se envían, ni a nosotros ni a Google.",
    "de": "Die App nutzt die Frontkamera (nach deiner Erlaubnis) nur, während du übst. Die Handform wird direkt auf deinem Handy mit MediaPipe von Google erkannt, dessen Modell in der App enthalten ist; die Erkennung nutzt kein Internet. Die Kamerabilder werden im Speicher ausgewertet und nie gespeichert oder gesendet, weder an uns noch an Google.",
    "nl": "De app gebruikt de voorcamera (na je toestemming) alleen terwijl je oefent. De handvorm wordt op je telefoon zelf herkend met MediaPipe van Google, waarvan het model in de app zit; de herkenning gebruikt geen internet. De camerabeelden worden in het geheugen verwerkt en nooit bewaard of verstuurd, niet naar ons en niet naar Google.",
    "en": "The app uses the front camera (after you allow it) only while you practise. Your handshape is recognised on the phone itself with Google's MediaPipe, whose model is included in the app; recognition does not use the internet. Camera images are analysed in memory and never saved or sent, neither to us nor to Google.",
}
MLKIT_FACHWEISE = {
    "de": "Die App nutzt die Kamera nur, während du ein Fach fotografierst, oder ein Foto, das du in der Fotoauswahl des Systems wählst. Fachbeschriftungen werden mit Google ML Kit direkt auf deinem Handy gelesen (das Modell ist in der App enthalten); Fotos und Texte bleiben in der App und werden nicht an uns gesendet. ML Kit kann Google technische Diagnosedaten senden (Geräte- und App-Informationen, Leistungswerte, eine Installationskennung), damit die Erkennung funktioniert; diese Daten erreichen uns nicht.",
    "nl": "De app gebruikt de camera alleen terwijl je een vak fotografeert, of een foto die je kiest in de fotokiezer van het systeem. Vaklabels worden met Google ML Kit op je telefoon zelf gelezen (het model zit in de app); foto's en teksten blijven in de app en worden niet naar ons gestuurd. ML Kit kan Google technische diagnosegegevens sturen (apparaat- en app-informatie, prestatiegegevens, een installatie-ID) zodat de herkenning werkt; die gegevens komen niet bij ons.",
    "pl": "Aplikacja używa aparatu tylko wtedy, gdy fotografujesz skrytkę, albo zdjęcia, które wybierzesz w systemowym selektorze zdjęć. Oznaczenia skrytek są odczytywane przez Google ML Kit bezpośrednio w telefonie (model jest zawarty w aplikacji); zdjęcia i teksty zostają w aplikacji i nie są do nas wysyłane. ML Kit może wysyłać do Google techniczne dane diagnostyczne (informacje o urządzeniu i aplikacji, wydajność, identyfikator instalacji), aby rozpoznawanie działało; te dane nie trafiają do nas.",
    "cs": "Aplikace používá fotoaparát jen ve chvíli, kdy fotíte schránku, nebo fotku, kterou vyberete v systémovém výběru fotek. Štítky schránek čte Google ML Kit přímo v telefonu (model je součástí aplikace); fotky a texty zůstávají v aplikaci a neposílají se nám. ML Kit může Googlu posílat technická diagnostická data (informace o zařízení a aplikaci, výkon, identifikátor instalace), aby rozpoznávání fungovalo; tato data se k nám nedostanou.",
    "en": "The app uses the camera only while you photograph a compartment, or a photo you choose in the system photo picker. Compartment labels are read with Google ML Kit on your phone itself (the model is included in the app); photos and texts stay in the app and are not sent to us. ML Kit may send Google technical diagnostics (device and app information, performance data, an installation identifier) so that recognition works; this data does not reach us.",
}
MLKIT_DICTILO = {
    "it": "Le parole vengono lette ad alta voce dalla sintesi vocale del telefono, direttamente sul dispositivo. Le pagine le fotografi con lo scanner di documenti dei servizi Google Play (l'app non ha il permesso della fotocamera) oppure le scegli nel selettore di foto del sistema. La scrittura viene letta con Google ML Kit direttamente sul telefono e la foto viene cancellata subito dopo il controllo; foto e testi non vengono inviati a noi. ML Kit può inviare a Google dati diagnostici tecnici (informazioni su dispositivo e app, prestazioni, un identificativo di installazione) per far funzionare il riconoscimento; questi dati non arrivano a noi.",
    "es": "Las palabras las lee en voz alta la síntesis de voz del teléfono, en el propio dispositivo. Las páginas se fotografían con el escáner de documentos de los servicios de Google Play (la app no tiene permiso de cámara) o se eligen en el selector de fotos del sistema. La letra se lee con Google ML Kit en el propio teléfono y la foto se borra justo después de revisar; ni las fotos ni los textos se nos envían. ML Kit puede enviar a Google datos técnicos de diagnóstico (información del dispositivo y de la app, rendimiento, un identificador de instalación) para que el reconocimiento funcione; esos datos no nos llegan a nosotros.",
    "nl": "De woorden worden voorgelezen door de spraakuitvoer van je telefoon, op het toestel zelf. Pagina's fotografeer je met de documentscanner van Google Play-services (de app heeft geen cameratoestemming) of kies je in de fotokiezer van het systeem. Het handschrift wordt met Google ML Kit op je telefoon zelf gelezen en de foto wordt direct na het nakijken gewist; foto's en teksten worden niet naar ons gestuurd. ML Kit kan Google technische diagnosegegevens sturen (apparaat- en app-informatie, prestatiegegevens, een installatie-ID) zodat de herkenning werkt; die gegevens komen niet bij ons.",
    "pl": "Słowa czyta na głos syntezator mowy telefonu, bezpośrednio na urządzeniu. Strony fotografujesz skanerem dokumentów z usług Google Play (aplikacja nie ma uprawnienia do aparatu) albo wybierasz w systemowym selektorze zdjęć. Pismo jest odczytywane przez Google ML Kit bezpośrednio w telefonie, a zdjęcie jest usuwane zaraz po sprawdzeniu; zdjęcia i teksty nie są do nas wysyłane. ML Kit może wysyłać do Google techniczne dane diagnostyczne (informacje o urządzeniu i aplikacji, wydajność, identyfikator instalacji), aby rozpoznawanie działało; te dane nie trafiają do nas.",
    "fr": "Les mots sont lus à voix haute par la synthèse vocale du téléphone, directement sur l’appareil. Les pages se photographient avec le scanner de documents des services Google Play (l’app n’a pas l’autorisation d’accès à l’appareil photo) ou se choisissent dans le sélecteur de photos du système. L’écriture est lue avec Google ML Kit directement sur le téléphone et la photo est supprimée juste après la correction ; photos et textes ne nous sont pas envoyés. ML Kit peut envoyer à Google des données techniques de diagnostic (informations sur l’appareil et l’app, performances, un identifiant d’installation) pour que la reconnaissance fonctionne ; ces données ne nous parviennent pas.",
    "de": "Die Wörter liest die Sprachausgabe deines Handys direkt auf dem Gerät vor. Seiten fotografierst du mit dem Dokumentenscanner der Google-Play-Dienste (die App selbst hat keine Kameraberechtigung) oder wählst sie in der Fotoauswahl des Systems. Die Handschrift wird mit Google ML Kit direkt auf deinem Handy gelesen und das Foto gleich nach der Kontrolle gelöscht; Fotos und Texte werden nicht an uns gesendet. ML Kit kann Google technische Diagnosedaten senden (Geräte- und App-Informationen, Leistungswerte, eine Installationskennung), damit die Erkennung funktioniert; diese Daten erreichen uns nicht.",
    "en": "Words are read aloud by your phone's text-to-speech engine on the device itself. You photograph pages with the document scanner in Google Play services (the app itself has no camera permission) or choose them in the system photo picker. Handwriting is read with Google ML Kit on your phone itself and the photo is deleted right after the check; photos and texts are not sent to us. ML Kit may send Google technical diagnostics (device and app information, performance data, an installation identifier) so that recognition works; this data does not reach us.",
}
for _k, _d in [("mlkit_dictilo", MLKIT_DICTILO), ("mlkit_fachweise", MLKIT_FACHWEISE), ("mlkit_declino", MLKIT_DECLINO), ("scan_jaktpass", SCAN_JAKTPASS), ("camera_dactyla", CAMERA_DACTYLA)]:
    for _l, _v in _d.items():
        L[_l][_k] = _v



# Kormilo (2026-12-27): Croatian page section.
L["hr"] = dict(about="Aplikacija i izdavač", also="također kao",
    ident="Ova pravila o privatnosti vrijede za Android aplikaciju {play} na Google Playu (paket {pkg}) i za iPhone aplikaciju {ios} u App Storeu. Na Google Playu aplikaciju izdaje Baytech B.V., a u App Storeu Mustafa Utku Bayık. Kontakt: {mail}.",
    intro="Android verzija s Google Playa ne sadrži nikakav SDK za analitiku ili oglašavanje i ne šalje statistiku korištenja: ono što uneseš ostaje na tvom uređaju i ništa se ne šalje nama. Dijelovi ovih pravila o statistici korištenja (Google Analytics for Firebase), kupnjama putem Applea i ocjenama putem Applea vrijede samo za iPhone verziju.",
    backup="Ako je u postavkama telefona uključeno sigurnosno kopiranje, Android može uključiti podatke aplikacije u sigurnosnu kopiju na tvom Google računu; tom kopijom upravlja Google, a ne mi.",
    nobackup="Na Androidu su podaci aplikacije isključeni iz sigurnosne kopije telefona na tvom Google računu.",
    buy=f"Kupnje se obavljaju putem Google Play Billinga; ne primamo nikakve podatke o plaćanju. Primjenjuju se {gp('Googleova pravila o privatnosti')}.",
    share="Izvozi i tekstovi napuštaju telefon samo kad ih sam pošalješ putem izbornika za dijeljenje na Androidu.",
    review="Ocjenjivanje koristi Google Playev dijalog za ocjenu unutar aplikacije, kojim upravlja Google.",
    notif="Podsjetnici su lokalne obavijesti na tvom uređaju; od Androida 13 aplikacija najprije traži dopuštenje za prikaz obavijesti.")

def t(lang, key):
    v = L[lang].get(key) or AT.get(lang, {}).get(key)
    if not v:
        raise KeyError(f"{lang}.{key}")
    return v


def q(s):
    return f"“{s}”"


def play_names(a, lang):
    own = a["play"].get(lang) or a["play"].get("en") or next(iter(a["play"].values()))
    others = [x for x in dict.fromkeys(a["play"].values()) if x != own]
    s = f"<b>{q(own)}</b>"
    if others:
        s += f" ({t(lang, 'also')} " + ", ".join(q(x) for x in others) + ")"
    return own, s


def ios_name(a, lang):
    return a["ios"].get(lang) or a["ios"]["*"]


def ident(a, lang):
    _, play = play_names(a, lang)
    return t(lang, "ident").format(play=play, pkg=a["pkg"], ios=f"<b>{q(ios_name(a, lang))}</b>", mail=MAIL)


def android(a, lang):
    s = [t(lang, "intro")]
    s += [t(lang, k) for k in a["extra"] if k != "share"]
    if "share" in a["extra"]:
        s.append(t(lang, "share"))
    s.append(t(lang, "backup") if a["backup"] else t(lang, "nobackup"))
    s.append(t(lang, "buy") + (" " + t(lang, "subs") if a.get("subs") else ""))
    if a.get("review", True):
        s.append(t(lang, "review"))
    if a["notif"] == "reminder":
        s.append(t(lang, "notif"))
    elif a["notif"] == "labour":
        s.append(t(lang, "labour"))
    return " ".join(s)


MONTH = {"en": "November", "sv": "november", "nb": "november", "da": "november", "de": "November", "nl": "november"}
DATE_EL = re.compile(r"<p class='mu'>[^<]*</p>|<p><em>[^<]*</em></p>|<p class=\"d\">[^<]*</p>")


def new_date(el, lang):
    el2 = re.sub(r"2026-\d\d-\d\d", UPDATED, el)
    el2 = re.sub(r"\d{1,2}\.\d{1,2}\.2026", "28.11.2026", el2)
    el2 = re.sub(r"\d{1,2}(\.?) [A-Za-zäöåæø]+ 2026", lambda m: f"28{m.group(1)} {MONTH[lang]} 2026", el2)
    assert el2 != el, el
    return el2


def patch_section(slug, a, lang, sec):
    own, _ = play_names(a, lang)
    ios = ios_name(a, lang)
    # h1: the Play title when it does not already contain the iPhone name, with the iPhone name in brackets
    if ios not in own and ios.split(" – ")[0] not in own:
        sec = re.sub(r"(<h1>[^<]*)" + re.escape(ios), lambda m: f"{m.group(1)}{own} ({ios})", sec, count=1)
    d = DATE_EL.search(sec)
    sec = sec[:d.start()] + new_date(d.group(0), lang) + sec[d.end():]
    sec = sec.replace(CTRL_OLD, CTRL_NEW)
    who = re.search(r"<p>[^<]*Mustafa Utku Bayık[^<]*(<a href='mailto:[^']*'>[^<]*</a>\.)?</p>", sec)
    vakt = 'class="d"' in d.group(0)
    if vakt:
        block = f"<p>{ident(a, lang)}</p><p data-play='1'><b>{HEAD}:</b> {android(a, lang)}</p>"
    else:
        block = f"<h2 data-play='1'>{HEAD}</h2><p>{android(a, lang)}</p>"
    if who:  # "Who we are" paragraph (build.py / fodsel / glp1 pages, vaktplan)
        sec = sec[:who.start()] + (block if vakt else f"<p>{ident(a, lang)}</p>{block}") + sec[who.end():]
    else:
        d = DATE_EL.search(sec)
        sec = sec[:d.end()] + f"<h2>{t(lang, 'about')}</h2><p>{ident(a, lang)}</p>{block}" + sec[d.end():]
    return sec


def patch(slug):
    a = APPS[slug]
    path = f"{slug}/index.html"
    h = open(path, encoding="utf-8").read()
    if "data-play=" in h:
        return False
    parts = re.split(r"(<section id=['\"][a-z]+['\"] lang=['\"][a-z]+['\"]>.*?</section>)", h, flags=re.S)
    out, langs = [], []
    for p in parts:
        m = re.match(r"<section id=['\"]([a-z]+)['\"]", p)
        if m:
            langs.append(m.group(1))
            p = patch_section(slug, a, m.group(1), p)
        out.append(p)
    h = "".join(out)
    # <title>: same rule as the h1, in the first language
    own, _ = play_names(a, langs[0])
    ios = ios_name(a, langs[0])
    if ios not in own and ios.split(" – ")[0] not in own:
        h = re.sub(r"<title>([^<]*?)" + re.escape(ios), lambda m: f"<title>{m.group(1)}{own} ({ios})", h, count=1)
    assert CTRL_OLD not in h and "Baytech BV / " not in h, slug
    assert h.count("data-play=") == len(langs), slug
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(h)
    return langs


# TV Sync for Hue exists only on Google Play (Android TV), published by Baytech B.V.
TVSYNC = [("Controller: Mustafa Utku Bayık (BaytechBV).", "Controller: Baytech B.V."),
          ("Verwerkingsverantwoordelijke: Mustafa Utku Bayık (BaytechBV).", "Verwerkingsverantwoordelijke: Baytech B.V."),
          ("Verantwortlicher: Mustafa Utku Bayık (BaytechBV).", "Verantwortlicher: Baytech B.V."),
          ("Veri sorumlusu: Mustafa Utku Bayık (BaytechBV).", "Veri sorumlusu: Baytech B.V."),
          ("Last updated: 22 November 2026", "Last updated: 28 November 2026"),
          ("Laatst bijgewerkt: 22 november 2026", "Laatst bijgewerkt: 28 november 2026"),
          ("Zuletzt aktualisiert: 22. November 2026", "Zuletzt aktualisiert: 28. November 2026")]


def patch_tvsync():
    path = "tvsync-hue/index.html"
    h = open(path, encoding="utf-8").read()
    if "Bayık" not in h:
        return False
    for old, new in TVSYNC:
        h = h.replace(old, new)
    h = re.sub(r"22 Kasım 2026", "28 Kasım 2026", h)
    assert "Bayık" not in h and "22 November" not in h, "tvsync-hue: " + re.findall(r".{80}Bayık.{40}", h)[0]
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(h)
    return True


# ---------------------------------------------------------------------------------------------------------------------
# The 42 older Play apps (android_privacy.PLAY; pages by build.py, hafta46_pages.py, indfodsretsprove_dk.py,
# statsborgerprove_no.py or by hand). Their pages already carry the "Android (Google Play)" paragraph from
# android_privacy.android_html: Firebase Analytics usage statistics on Android for the 35 builds that ship
# app/google-services.json, "no usage statistics" for the 7 in android_privacy.NOFB (re-checked 2026-11-28 against
# <repo>/android/app/google-services.json and firebase-analytics in app/build.gradle.kts). They named only Mustafa Utku
# Bayık, so every language section gets:
#   - a data-play paragraph naming the exact Google Play title(s) (from <repo>/android/store/listing.json; first the
#     listing in the page language, then the other listings) and the package, Baytech B.V. as the Google Play
#     publisher and Mustafa Utku Bayık as the App Store publisher; placed after the section's first paragraph that
#     names Mustafa Utku Bayık, else right before the Android paragraph,
#   - "Mustafa Utku Bayık (BaytechBV)" -> CTRL_NEW,
#   - the 2026-11-22 "last updated" date -> 2026-11-28.
OLD_PLAY = {
    "abonnement-nordic": {"sv-SE": "Abonnemang – säg upp enkelt", "no-NO": "Abonnementer – si opp", "da-DK": "Abonnementer – opsig nemt", "fi-FI": "Tilaukset – irtisano helposti", "en-GB": "Abonnement – Subscriptions"},
    "airfryer-nordic": {"sv-SE": "Krispa – airfryer & recept", "no-NO": "Krispa – airfryer & oppskrift", "da-DK": "Krispa – airfryer & opskrifter", "fi-FI": "Krispa – airfryer & reseptit", "en-GB": "Krispa – air fryer & recipes"},
    "ajokortti-teoria-fi": {"fi-FI": "Ajokortti teoria – teoriakoe B", "sv-SE": "Körkortsteori Finland", "en-GB": "Ajokortti – Driving Theory B"},
    "alkohol-servering-eu": {"fi-FI": "Serveringsklar: anniskelupassi", "no-NO": "Serveringsklar – alkoholloven", "sv-SE": "Serveringsklar – alkohollagen", "nl-NL": "Serveringsklar – horeca examen", "en-GB": "Serveringsklar – Alcohol Test"},
    "anhuker-nordic": {"no-NO": "Anhukerklar – anhuker G11", "da-DK": "Lyftklar – anhuggerkursus", "fi-FI": "Lyftklar – taakankiinnitys", "sv-SE": "Lyftklar – lyftkort teori", "de-DE": "Lyftklar – Anschläger & Kran", "en-US": "Anhukerklar – slinger theory"},
    "antincendio-it": {"it-IT": "Antincendio Pronto – livello 3", "en-US": "Antincendio Pronto – livello 3"},
    "ap-traener-dk": {"da-DK": "AP-klar: almen sprogforståelse", "en-US": "AP-klar: Danish AP trainer"},
    "ausbilderpruefung-at": {"de-DE": "Ausbilderklar Ausbilderprüfung", "en-US": "Ausbilderklar – trainer exam"},
    "babytegn-nordic": {"no-NO": "Babyhender – babytegn", "fi-FI": "Babyhender – vauvaviittomat", "nl-NL": "Babyhender – babygebaren", "sv-SE": "Babyhender – babytecken", "da-DK": "Tegnbaby – babytegn", "de-DE": "Babyhender – Babyzeichen", "en-GB": "Babyhender: Baby Sign Language"},
    "bhv-examen-nl": {"nl-NL": "BHV Klaar – BHV examen oefenen", "en-GB": "BHV Klaar – Dutch BHV exam"},
    "bloeddonor-nl": {"nl-NL": "Bloedmaatje – donorlogboek", "en-GB": "Bloedmaatje – donorlogboek", "sv-SE": "Bloedmaatje – blodgivning", "no-NO": "Bloedmaatje – blodgiver", "da-DK": "Bloedmaatje – bloddonor", "fi-FI": "Bloedmaatje – verenluovutus"},
    "blutgas-eu": {"fi-FI": "Gasklar – verikaasutulkinta", "nl-NL": "Gasklar – bloedgassen leren", "de-DE": "Blutgasklar – BGA lernen", "no-NO": "Blodgassklar – tolkning", "sv-SE": "Gasklar – blodgastolkning", "da-DK": "Gasklar – blodgasfortolkning", "en-GB": "Gasklar – blood gas practice"},
    "botekalk-nordic": {"sv-SE": "Böteskoll – fartböter", "no-NO": "Bøtekalk – fartsbot og bøter", "da-DK": "Bøtekalk – fartbøder og bøder", "fi-FI": "Sakkolaskuri – ylinopeussakko", "nl-NL": "Bøtekalk – verkeersboetes", "de-DE": "Bøtekalk – Verkehrsbussen", "en-US": "Bøtekalk – Nordic speed fines"},
    "dosering-nordic": {"da-DK": "Dosisklar – medicinregning", "fi-FI": "Dosisklar – lääkelaskenta", "no-NO": "Dosisklar – legemiddelregning", "sv-SE": "Dosisklar: läkemedelsberäkning", "nl-NL": "Dosisklar – medisch rekenen", "fr-FR": "Dosisklar – calcul de dose", "en-GB": "Dosisklar – Drug Calculations"},
    "duelighedsbevis-dk": {"da-DK": "Duelighedsbevis – Teori & Test", "en-GB": "Duelighedsbevis: Boat Licence", "de-DE": "Duelighedsbevis: Bootsschein"},
    "enummer-nordic": {"sv-SE": "E-nummer – E-koll", "no-NO": "E-nummer – E-koll", "da-DK": "E-numre – E-tjek", "fi-FI": "E-koodit – lisäaineet", "de-DE": "E-Check – Zusatzstoffe", "en-GB": "E-numbers – E-koll"},
    "fischerpruefung-at": {"de-DE": "Fischerprüfung Österreich", "en-GB": "Fischerprüfung Österreich"},
    "forarintyg-se": {"sv-SE": "Båtkörkort – Förarintyg 2026", "en-GB": "Båtkörkort – Boat Licence SE"},
    "golf-greencard-nordic": {"en-GB": "Golf Green Card: Rules Test", "no-NO": "Green Card – golfregler", "sv-SE": "Grönt kort golf – teoriprov", "fi-FI": "Golf Green Card – sääntökoe", "de-DE": "Green Card – Golf Österreich"},
    "hestegym-eu": {"no-NO": "Hestegym – Øvelser fra bakken", "da-DK": "Hestegym – Øvelser fra jorden", "fi-FI": "Hestegym – hevosen jumppa", "de-DE": "Pferdegym – Bodenarbeit", "nl-NL": "Hestegym – grondwerk", "sv-SE": "Hestegym – markarbete", "en-GB": "Hestegym – Horse Groundwork"},
    "hygieniapassi-fi": {"fi-FI": "Hygieniapassi Treeni – testi", "sv-SE": "Hygieniapassi – hygienpass", "en-GB": "Hygieniapassi Treeni"},
    "indfodsretsprove-dk": {"da-DK": "Indfødsretsprøven 2026/2027", "en-GB": "Danish Citizenship Test Prep", "de-DE": "Dänischer Einbürgerungstest", "pl-PL": "Test na obywatelstwo Danii", "tr-TR": "Danimarka Vatandaşlık Testi", "ar": "اختبار الجنسية الدنماركية"},
    "jagdpruefung-at": {"de-DE": "Jagdprüfung Österreich 2027", "en-GB": "Jagdprüfung Österreich"},
    "karta-wedkarska-pl": {"pl-PL": "Karta Wędkarska Test", "en-GB": "Karta Wędkarska Test – Atlas"},
    "korkortsteori-sprak-nordic": {"sv-SE": "Rattvia – körkort teoriprov", "no-NO": "Rattvia: teoriprøven førerkort", "da-DK": "Rattvia: teoriprøven kørekort", "fi-FI": "Rattvia – ajokortti teoriakoe", "en-GB": "Rattvia – driving theory"},
    "lastbil-c-nordic": {"fi-FI": "Rekkaklar – C-luokan teoriakoe", "no-NO": "Lastebilklar – teoriprøve C", "da-DK": "Tungbilklar – teoriprøve C", "sv-SE": "Tungbilklar – C-teori", "en-US": "Rekkaklar – truck theory C"},
    "lesestart-nordic": {"no-NO": "Lesestart – lær å lese", "da-DK": "Læsestart – lær at læse", "en-GB": "Lesestart – knekk lesekoden"},
    "medborgarskapsprov-se": {"sv-SE": "Provklar – medborgarskapsprov", "en-GB": "Provklar – Citizenship Test"},
    "metsastajatutkinto-fi": {"fi-FI": "Metsästäjätutkinto 2026/2027", "sv-SE": "Jägarexamen Finland 2026/2027", "en-GB": "Metsästäjätutkinto/Jägarexamen"},
    "moped-am-eu": {"da-DK": "AM-Klar – knallertkørekort", "fi-FI": "AM-Klar – mopokortti AM120", "nl-NL": "AM-Klar – bromfiets theorie", "de-DE": "AM-Klar – Mopedausweis", "sv-SE": "AM-Klar – mopedkörkort", "no-NO": "AM-Klar – mopedlappen", "en-US": "AM-Klar – Moped AM theory"},
    "motorsaege-dach": {"de-DE": "Sägeschein – Motorsägenkurs", "en-GB": "Sägeschein – Kettensägenkurs"},
    "onskelista-nordic": {"sv-SE": "Önskelista – julklappar", "fi-FI": "Toivelista – lahjalista", "nl-NL": "Verlanglijstje & Lootjes", "da-DK": "Ønskeseddel – julegaver", "no-NO": "Ønskeliste – julegaver", "de-DE": "Wunschzettel & Wichteln", "fr-FR": "Liste de souhaits – Noël", "en-GB": "Wishlist – Gift Lists"},
    "ovningskorning-nordic": {"sv-SE": "Körbok – övningskörning", "fi-FI": "Opetusajo – ajokortti, ajoloki", "da-DK": "Kørelog – kørekort som 17-årig", "en-GB": "Körbok – practice driving log"},
    "skismoring-nordic": {"no-NO": "Smørklar – smøreguide langrenn", "sv-SE": "Vallaklar – vallaguide längd", "fi-FI": "Smørklar – suksen voitelu", "en-GB": "Smørklar – XC ski wax guide"},
    "snoskoter-nordic": {"sv-SE": "Skoterklar – förarbevis skoter", "no-NO": "Skoterklar – klasse S", "fi-FI": "Skoterklar – moottorikelkka", "en-GB": "Skoterklar – snowmobile theory"},
    "src-vhf-nordic": {"sv-SE": "SRC Klar – VHF-certifikat", "no-NO": "SRC Klar – VHF-sertifikat", "da-DK": "SRC Klar – VHF-certifikat", "fi-FI": "SRC Klar – VHF-todistus", "nl-NL": "SRC Klar – marifoon examen", "de-DE": "SRC Klar – Prüfung, Funkschein", "en-GB": "SRC Klar – VHF Radio Exam"},
    "statsborgerprove-no": {"no-NO": "Statsborgerprøven 2026/2027", "en-GB": "Norwegian Citizenship Test", "de-DE": "Norwegischer Einbürgerungstest", "pl-PL": "Test na obywatelstwo Norwegii", "ar": "اختبار الجنسية النرويجية 2026"},
    "taxiprov-eu": {"sv-SE": "Taxiklar – taxikörkort", "nl-NL": "Taxiklar – chauffeurskaart", "da-DK": "Taxiklar – taxikørekort", "no-NO": "Taxiklar – kjøreseddel taxi", "de-DE": "Taxiklar – Taxischein", "en-GB": "Taxiklar – Swedish taxi test"},
    "trailerklar-nordic": {"fi-FI": "Kärryklar – BE-teoriakoe", "da-DK": "Trailerklar – kørekort B/E", "sv-SE": "Släpklar – BE-teori", "no-NO": "Trailerklar – hengervekt", "en-US": "Trailerklar – BE theory"},
    "traktor-eu": {"no-NO": "Traktorklar – klasse T", "sv-SE": "Traktorklar – traktorkort", "fi-FI": "Traktorklar – T-kortti", "da-DK": "Traktorklar – traktorkørekort", "de-DE": "Traktorklar – Führerschein F", "en-US": "Traktorklar – tractor licence"},
    "verkeersexamen-eu": {"nl-NL": "Verkeersheld – verkeersexamen", "da-DK": "Cykelhelt – cyklistprøven", "de-DE": "Radheld – Fahrradprüfung", "pl-PL": "Verkeersheld – karta rowerowa", "en-US": "Verkeersheld – cycling test"},
    "tirelire": {"fr-FR": "Tirelire – argent de poche", "fr-CA": "Tirelire – argent de poche", "en-GB": "Tirelire – Pocket Money", "fi-FI": "Tirelire – viikkoraha", "da-DK": "Tirelire – lommepenge", "sv-SE": "Tirelire – veckopeng", "no-NO": "Tirelire – lommepenger"},
}

OLD_IDENT = {
    "en": "This privacy policy applies to the Android app {play} on Google Play (package {pkg}) and to the iPhone version of the same app on the App Store. On Google Play the app is published by Baytech B.V.; on the App Store it is published by Mustafa Utku Bayık. Contact: {mail}.",
    "sv": "Den här integritetspolicyn gäller Androidappen {play} på Google Play (paket {pkg}) och iPhone-versionen av samma app i App Store. På Google Play ges appen ut av Baytech B.V. och i App Store av Mustafa Utku Bayık. Kontakt: {mail}.",
    "nb": "Denne personvernerklæringen gjelder Android-appen {play} på Google Play (pakke {pkg}) og iPhone-versjonen av den samme appen i App Store. På Google Play utgis appen av Baytech B.V., i App Store av Mustafa Utku Bayık. Kontakt: {mail}.",
    "da": "Denne privatlivspolitik gælder Android-appen {play} på Google Play (pakke {pkg}) og iPhone-versionen af den samme app i App Store. På Google Play udgives appen af Baytech B.V., i App Store af Mustafa Utku Bayık. Kontakt: {mail}.",
    "fi": "Tämä tietosuojaseloste koskee Android-sovellusta {play} Google Playssa (paketti {pkg}) ja saman sovelluksen iPhone-versiota App Storessa. Google Playssa sovelluksen julkaisija on Baytech B.V., App Storessa Mustafa Utku Bayık. Yhteystiedot: {mail}.",
    "de": "Diese Datenschutzerklärung gilt für die Android-App {play} bei Google Play (Paket {pkg}) und für die iPhone-Version derselben App im App Store. Bei Google Play wird die App von Baytech B.V. veröffentlicht, im App Store von Mustafa Utku Bayık. Kontakt: {mail}.",
    "nl": "Dit privacybeleid geldt voor de Android-app {play} op Google Play (pakket {pkg}) en voor de iPhone-versie van dezelfde app in de App Store. Op Google Play wordt de app uitgegeven door Baytech B.V.; in de App Store door Mustafa Utku Bayık. Contact: {mail}.",
    "fr": "Cette politique de confidentialité s’applique à l’app Android {play} sur Google Play (package {pkg}) et à la version iPhone de la même app sur l’App Store. Sur Google Play, l’app est publiée par Baytech B.V. ; sur l’App Store, par Mustafa Utku Bayık. Contact : {mail}.",
    "pl": "Niniejsza polityka prywatności dotyczy aplikacji na Androida {play} w Google Play (pakiet {pkg}) oraz wersji tej samej aplikacji na iPhone'a w App Store. W Google Play aplikację publikuje Baytech B.V., a w App Store Mustafa Utku Bayık. Kontakt: {mail}.",
    "it": "La presente informativa si applica all'app Android {play} su Google Play (pacchetto {pkg}) e alla versione per iPhone della stessa app sull'App Store. Su Google Play l'app è pubblicata da Baytech B.V., sull'App Store da Mustafa Utku Bayık. Contatto: {mail}.",
    "tr": "Bu gizlilik politikası, Google Play'deki {play} Android uygulaması (paket {pkg}) ve aynı uygulamanın App Store'daki iPhone sürümü için geçerlidir. Uygulamayı Google Play'de Baytech B.V., App Store'da Mustafa Utku Bayık yayımlar. İletişim: {mail}.",
    "ar": "تنطبق سياسة الخصوصية هذه على تطبيق Android {play} على Google Play (الحزمة <bdi>{pkg}</bdi>) وعلى نسخة iPhone من التطبيق نفسه على App Store. تنشر Baytech B.V. التطبيق على Google Play، وينشره Mustafa Utku Bayık على App Store. للتواصل: {mail}.",
}
OLD_ABOUT = {"tr": "Uygulama ve yayıncı", "ar": "التطبيق والناشر"}
OLD_ALSO = {"tr": "diğer adlarıyla", "ar": "وأيضًا باسم"}
OLD_DATES = [("2026-11-22", "2026-11-28"), ("22 November 2026", "28 November 2026"), ("22. November 2026", "28. November 2026"),
             ("22 november 2026", "28 november 2026"), ("22. november 2026", "28. november 2026"), ("22.11.2026", "28.11.2026")]
# a language unit: <section id lang>…</section>, or on the one-page multilingual pages <h2 id="xx">… up to the next one
OLD_UNIT = re.compile(r"<section id=['\"][a-z]+['\"] lang=['\"]([a-z]+)['\"][^>]*>.*?</section>"
                      r"|<h2 id=['\"]([a-z]+)['\"]>.*?(?=<h2 id=|</body>)", re.S)
OLD_ANDROID = re.compile(r"<h[23]>" + re.escape(HEAD) + r"</h[23]>|<li><strong>" + re.escape(HEAD) + r"\s?:</strong>")
OLD_WHO = re.compile(r"<p(?: [^>]*)?>(?:(?!</p>).)*Mustafa Utku Bayık(?:(?!</p>).)*</p>", re.S)
OLD_TOP = re.compile(r"</h1>\s*<p(?: [^>]*)?>(?:<em>)?[^<]*2026[^<]*(?:</em>)?</p>")  # h1 + "last updated" line


def old_title(titles, lang):
    pre = {"nb": "no"}.get(lang, lang)
    keys = [k for k in titles if k.split("-")[0] == pre]
    own = titles[keys[0]] if keys else next(iter(titles.values()))
    others = [x for x in dict.fromkeys(titles.values()) if x != own]
    s = f"<b>{q(own)}</b>"
    if others:
        s += f" ({OLD_ALSO.get(lang) or t(lang, 'also')} " + ", ".join(q(x) for x in others) + ")"
    return s


def old_ident(slug, lang, mail):
    from android_privacy import PLAY
    about = OLD_ABOUT.get(lang) or t(lang, "about")
    body = OLD_IDENT[lang].format(play=old_title(OLD_PLAY[slug], lang), pkg=PLAY[slug], mail=mail)
    colon = " :" if lang == "fr" else ":"
    return f"<p data-play='1'><b>{about}{colon}</b> {body}</p>"


def patch_old(slug):
    path = f"{slug}/index.html"
    h = open(path, encoding="utf-8").read()
    if "data-play=" in h:
        return False
    m = re.search(r"mailto:([^'\"?]+)", h)
    mail = f"<a href='mailto:{m.group(1)}'>{m.group(1)}</a>" if m else MAIL
    out, pos, langs = [], 0, []
    for u in OLD_UNIT.finditer(h):
        lang = u.group(1) or u.group(2)
        sec = u.group(0)
        a = OLD_ANDROID.search(sec)
        assert a, (slug, lang)
        w = OLD_WHO.search(sec)
        d = OLD_TOP.search(sec)
        at = w.end() if w and w.end() <= a.start() else d.end() if d and d.end() <= a.start() else a.start()
        sec = sec[:at] + old_ident(slug, lang, mail) + sec[at:]
        out += [h[pos:u.start()], sec.replace(CTRL_OLD, CTRL_NEW)]
        pos = u.end()
        langs.append(lang)
    h = "".join(out) + h[pos:]
    for old, new in OLD_DATES:
        h = h.replace(old, new)
    assert langs and h.count("data-play=") == len(langs) == len(OLD_ANDROID.findall(h)), (slug, langs)
    assert CTRL_OLD not in h, slug
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(h)
    return langs


# Glattis (2026-12-20): precise location only during a tour on screen, photos via camera app / picker, OSM tiles, geocoder.
LOC_GLATTIS = {'nb': 'Den nøyaktige posisjonen brukes bare mens en runde pågår og Glattis er åpen på skjermen; appen har ingen bakgrunnsposisjon. Bilder tas med telefonens kameraapp eller velges i Androids bildevelger (appen har ingen kameratillatelse) og lagres bare i appen. Kartet på adressesiden lastes fra OpenStreetMap (tile.openstreetmap.org), som da ser IP-adressen din; når du søker etter en adresse, slår Androids geokodingstjeneste opp teksten du skrev. Posisjoner, bilder og loggen sendes ikke til oss.', 'sv': 'Den exakta positionen används bara medan en runda pågår och Glattis är öppen på skärmen; appen har ingen bakgrundsplats. Bilder tas med telefonens kameraapp eller väljs i Androids bildväljare (appen har ingen kamerabehörighet) och sparas bara i appen. Kartan på adressidan laddas från OpenStreetMap (tile.openstreetmap.org), som då ser din IP-adress; när du söker efter en adress slår Androids geokodningstjänst upp texten du skrev. Positioner, bilder och loggen skickas inte till oss.', 'fi': 'Tarkkaa sijaintia käytetään vain kierroksen aikana, kun Glattis on auki näytöllä; sovelluksella ei ole taustasijaintia. Kuvat otetaan puhelimen kamerasovelluksella tai valitaan Androidin kuvavalitsimella (sovelluksella ei ole kameralupaa), ja ne tallennetaan vain sovellukseen. Kohdesivun kartta ladataan OpenStreetMapista (tile.openstreetmap.org), joka näkee silloin IP-osoitteesi; kun haet osoitetta, Androidin geokoodauspalvelu hakee kirjoittamasi tekstin. Sijainteja, kuvia ja lokia ei lähetetä meille.', 'nl': "De precieze locatie wordt alleen gebruikt tijdens een ronde terwijl Glattis open op het scherm staat; de app heeft geen locatie op de achtergrond. Foto's maak je met de camera-app van je telefoon of kies je in de fotokiezer van Android (de app heeft geen cameratoestemming); ze worden alleen in de app bewaard. De kaart op de adrespagina wordt geladen van OpenStreetMap (tile.openstreetmap.org), dat daarbij je IP-adres ziet; zoek je een adres, dan zoekt de geocoderingsdienst van Android de tekst op die je typte. Posities, foto's en het logboek worden niet naar ons gestuurd.", 'pl': 'Dokładna lokalizacja jest używana tylko podczas objazdu, gdy Glattis jest otwarty na ekranie; aplikacja nie korzysta z lokalizacji w tle. Zdjęcia robisz aparatem telefonu lub wybierasz w selektorze zdjęć Androida (aplikacja nie ma uprawnienia do aparatu) i są zapisywane tylko w aplikacji. Mapa na stronie adresu jest pobierana z OpenStreetMap (tile.openstreetmap.org), który widzi wtedy Twój adres IP; gdy szukasz adresu, usługa geokodowania Androida wyszukuje wpisany tekst. Pozycje, zdjęcia i dziennik nie są do nas wysyłane.', 'de': 'Der genaue Standort wird nur während einer Tour genutzt, solange Glattis auf dem Bildschirm geöffnet ist; die App nutzt keinen Standort im Hintergrund. Fotos nimmst du mit der Kamera-App des Handys auf oder wählst sie in der Fotoauswahl von Android (die App hat keine Kameraberechtigung); sie werden nur in der App gespeichert. Die Karte auf der Objektseite wird von OpenStreetMap (tile.openstreetmap.org) geladen, das dabei deine IP-Adresse sieht; suchst du eine Adresse, schlägt der Geocoding-Dienst von Android den eingegebenen Text nach. Positionen, Fotos und das Protokoll werden nicht an uns gesendet.', 'en': "Precise location is used only while a tour runs and Glattis is open on screen; the app has no background location. Photos are taken with your phone's camera app or chosen in Android's photo picker (the app has no camera permission) and are kept only inside the app. The map on the address page is loaded from OpenStreetMap (tile.openstreetmap.org), which sees your IP address; when you search for an address, Android's geocoding service looks up the text you typed. Positions, photos and the log are not sent to us."}
for _l, _v in LOC_GLATTIS.items():
    L[_l]["loc_glattis"] = _v


def main():
    for slug in APPS:
        r = patch(slug)
        print("play_identity", slug, r if r else "already done")
    print("play_identity tvsync-hue", patch_tvsync() or "already done")
    for slug in OLD_PLAY:
        r = patch_old(slug)
        print("play_identity", slug, r if r else "already done")


if __name__ == "__main__":
    main()
