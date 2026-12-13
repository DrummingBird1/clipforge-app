<div dir="rtl">

<div align="center">

![הסמל של ClipForge](docs/images/logo.svg)

# ClipForge

**סטודיו וידאו לקליפים ממשחקים ולסרטוני נתונים, שרץ על מחשב ה-Windows שלכם.**<br>
עורכים, ממתגים ומייצאים סרטונים ל-Shorts, ל-TikTok וליוטיוב מהדפדפן, ושום דבר לא עולה לשום מקום אם לא ביקשתם.

[הורדה](https://github.com/DrummingBird1/clipforge-app/releases/latest) · [התקנה עם Scoop](#או-עם-scoop) · [הסרטון הראשון שלכם (באנגלית)](docs/getting_started.md) · [אתר התיעוד (באנגלית)](https://drummingbird1.github.io/clipforge-app/) · [English](README.md)

[![Latest release](https://img.shields.io/github/v/release/DrummingBird1/clipforge-app)](https://github.com/DrummingBird1/clipforge-app/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/DrummingBird1/clipforge-app/total)](https://github.com/DrummingBird1/clipforge-app/releases)
[![CI](https://github.com/DrummingBird1/clipforge-app/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/DrummingBird1/clipforge-app/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
![Platform: Windows](https://img.shields.io/badge/platform-Windows-0078D6)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB)

![קליפ נטען לסטודיו, בוחרים סגנון, מריצים, וה-Short מופיע בתוצרים](docs/images/he/demo.gif)

</div>

## למה ClipForge

- 🔒 **מקומי קודם.** הקליפים שלכם לא עוזבים את המחשב. הסטודיו, סרטוני הנתונים ומסך התוצרים לא צריכים חשבון ולא מפתח.
- 🎯 **ריצה אחת, כל היעדים.** גרסאות ל-Shorts, ל-TikTok, לאינסטגרם וליוטיוב יוצאות מריצה אחת, כל אחת בפורמט שלה.
- ⚡ **מהיר עם כרטיס מסך, וגם בלעדיו.** הייצוא משתמש במקודד של הכרטיס (NVIDIA, AMD או Intel) כשיש כזה, ובמעבד כשאין.
- 🧰 **אין מה להתקין.** מחלצים, לוחצים פעמיים על `ClipForge.vbs`, והוא נפתח בדפדפן. כדי להסיר מוחקים את התיקייה.
- 🆓 **חינמי ופתוח.** רישיון MIT.
- 🤝 **נבנתה בעזרת AI.** ClipForge נבנתה בעזרת AI ונסקרה בידי המפתח.

## מה הוא עושה

| | |
|---|---|
| 🎞️ **סטודיו**<br>עורך וידאו בדפדפן. מצב **פשוט** מוביל מתיקייה לסרטונים מוכנים בארבעה צעדים, ומצבי **רגיל** ו**מומחה** פותחים כל הגדרה. | 📊 **סרטוני נתונים**<br>הופכים טבלה לסרטון גרף מונפש (מרוץ עמודות, קווים, מפות), עם כותרות, קריינות וכתוביות. |
| 📂 **תוצרים**<br>כל הסרטונים שיצרתם במקום אחד, עם נגן ופעולות מהירות. | 📱 **מסך טלפון**<br>רואים מה רץ, מאשרים קליפים ומריצים שוב מהטלפון. |
| 🔔 **מרכז ההתראות**<br>ריצות שהסתיימו, כישלונות, וכל מה שמחכה לכם. | 🤖 **אוטומציה, לבחירתכם**<br>זיהוי קליפים, כותרות ותיאורים עם AI, העלאה ליוטיוב, בוט דיסקורד, ייבוא קליפים מ-Twitch ומעקב אחרי ה-Replay של OBS. כל אחד מהם כבוי עד שמגדירים אותו (ראו [תכונות אופציונליות](#תכונות-אופציונליות)). |
| 🔴 **הקלטה**<br>מקליטים את המסך, משחק במחשב, או קונסולה דרך כרטיס לכידה. אפשר להחזיק replay buffer ולשמור את הרגעים האחרונים כקליפ, או לשלוט ב-OBS מאותו מסך. | 📥 **ייבוא**<br>מביאים קליפים מ-NVIDIA, ‏AMD, ‏Xbox Game Bar, ‏Steam, ‏OBS ו-Elgato, ומ-PlayStation, ‏Xbox או Switch. |

בסטודיו אפשר:

- לחתוך, להמיר לאנכי ולהוסיף שכבות: טקסט, תמונות, לוגו או סימן מים, מסגרת, שם הקובץ.
- להוסיף כתוביות ולנרמל את העוצמה.
- לייצא לכמה יעדים (Shorts, ‏TikTok, אינסטגרם, יוטיוב, ‏Twitch, ‏Kick, דיסקורד) בריצה אחת, עם נגן חי שמראה את התוצאה בזמן העריכה.
- לערבב את המיקרופון מעל המשחק בהקלטה עם ערוצים נפרדים, ולחתוך הקלטה ארוכה לכמה שורטס.
- לשמור פרויקט נפרד לכל תיקייה, ולשמור את המראה כסגנון או כתבנית.

## מבט מבפנים

![הסטודיו: תור הקליפים, הנגן החי וציר הזמן](docs/images/he/studio.png)

| | |
|---|---|
| ![מצב פשוט: תיקייה, יעדים, מראה והרצה](docs/images/he/simple.png) | ![מסגרת עם פינות מעוגלות, שם הקובץ וכתוביות שנשברות בשורות בנגן החי](docs/images/he/branding.png) |
| מצב פשוט: תיקייה, לאן הסרטונים הולכים, מראה והרצה | מיתוג, חי בנגן: מסגרת עם פינות מעוגלות, שם הקובץ וכתוביות שנשברות בשורות |
| ![עורך הגרפים](docs/images/he/dataviz.png) | ![תוצרים](docs/images/he/outputs.png) |
| עורך הגרפים | תוצרים |
| ![מסך הטלפון](docs/images/he/phone.png) | ![מרכז ההתראות](docs/images/he/notifications.png) |
| מסך הטלפון | מרכז ההתראות |

### הקלטה ופרסום

![מסך ההקלטה: replay buffer, הקלטה מלאה, המקור, המיקרופון והמצלמה, וייבוא](docs/images/he/recording.png)

| | |
|---|---|
| ![קונסולה דרך כרטיס לכידה, עם הפרופיל של PlayStation 5](docs/images/he/recording_console.png) | ![תוצר נבחר עם פרסום ב-YouTube וב-TikTok, שליחה לדיסקורד וחבילת העלאה](docs/images/he/packages.png) |
| קונסולה דרך כרטיס לכידה: PlayStation, ‏Xbox או Switch, לכל אחת פרופיל משלה. הכרטיס נמדד קודם, וההקלטה לפי מה שהוא באמת נותן | פרסום ממסך התוצרים: YouTube, ‏TikTok, שליחה לדיסקורד, וחבילת העלאה ל-Reels, ל-Twitch ול-Kick |
| ![הקלטה ארוכה לכמה שורטס: כמה, באיזה אורך, המיקרופון, זום, הילוך איטי ומעקב פנים](docs/images/he/shorts.png) | ![מקודד הווידאו בהגדרות הכלליות: מה נמצא במחשב ומה בשימוש](docs/images/he/encoders.png) |
| הקלטה ארוכה הופכת לכמה שורטס, עם זום והילוך איטי על השיא ו-Facecam שעוקב אחרי הפנים | המקודד נבחר לפי כרטיס המסך: NVIDIA, ‏AMD או Intel |

## התקנה

1. מורידים את קובץ ה-zip של ClipForge מה-[Release האחרון](../../releases/latest).
2. מחלצים אותו לתיקייה שבוחרים, למשל `C:\ClipForge`.
3. לוחצים לחיצה כפולה על `ClipForge.vbs`. ‏ClipForge נפתח בדפדפן.

אין תוכנת התקנה ולא צריך הרשאות מנהל. הכל נשאר באותה תיקייה, ולכן כדי להסיר את ClipForge פשוט מוחקים אותה.

### או עם Scoop

מי שמשתמש ב-[Scoop](https://scoop.sh):

```powershell
scoop bucket add clipforge https://github.com/DrummingBird1/scoop-clipforge
scoop install clipforge
```

אחר כך מפעילים את ClipForge מתפריט התחל. ‏`scoop update clipforge` מתקין גרסה חדשה, וההגדרות והסרטונים (`data` ו-`workspace`) נשמרים בין עדכונים.

### דרישות

- ‏Windows 10 או 11, ‏64 ביט.
- כרטיס מסך לא חובה. עם כרטיס של NVIDIA, ‏AMD או Intel הייצוא משתמש במקודד של הכרטיס ומסתיים הרבה יותר מהר. בלעדיו ClipForge מקודד על המעבד.
- מקום בדיסק לתוכנה (בערך 1GB) ולסרטונים שלכם.

## הסרטון הראשון שלכם

1. לוחצים על **סטודיו** בסרגל הצד, אחר כך על **בחר תיקייה**, ובוחרים תיקייה עם כמה קליפים.
2. תחת **לאן הסרטונים הולכים?** מסמנים Shorts, ‏TikTok או יוטיוב, ובוחרים **מראה**.
3. לוחצים **הרץ**. הסרטונים מופיעים ב**תוצרים**.

הדרכה מלאה עם צילומי מסך (באנגלית): [Your first video in 5 minutes](docs/getting_started.md).

## תכונות אופציונליות

הסטודיו, עורך הגרפים ומסך התוצרים עובדים בלי חשבון ובלי מפתח. כל אחת מהתכונות למטה צריכה חשבון או מפתח משלכם. בלעדיהן ClipForge עובד אותו דבר, רק בלי התכונה הזו.

| תכונה | מה צריך | איך מגדירים |
|---|---|---|
| בוט דיסקורד: אישור קליפים והרצת משימות מדיסקורד | טוקן של בוט דיסקורד | `DISCORD_TOKEN` |
| כותרות, תיאורים וזיהוי קליפים עם AI ‏(Gemini) | מפתח API של Gemini | `GEMINI_API_KEY` |
| העלאה ליוטיוב ונתוני הערוץ | לקוח OAuth מסוג "Desktop app" ל-YouTube Data API v3, מ-Google Cloud | שומרים אותו בשם `client_secret.json` בתיקיית ClipForge. בהעלאה הראשונה תתבקשו להתחבר. |
| ייבוא קליפים מ-Twitch | אפליקציה של Twitch (מזהה וסוד) ושם הערוץ | `TWITCH_CLIENT_ID`, ‏`TWITCH_CLIENT_SECRET`, ‏`TWITCH_CHANNEL_NAME` |
| OBS: שליטה ממסך ההקלטה, ומעקב Replay | ‏OBS עם שרת ה-WebSocket דלוק (Tools, ‏WebSocket Server Settings) | `OBS_WEBSOCKET_PORT` (ברירת מחדל 4455), ו-`OBS_WEBSOCKET_PASSWORD` אם הגדרתם סיסמה |
| שליחה לדיסקורד ממסך התוצרים | בוט הדיסקורד רץ, ו-`/clip_channel` בערוץ הרצוי | `DISCORD_TOKEN` |

המפתחות נכנסים לקובץ טקסט בשם `.env` בתיקיית ClipForge, אחד בכל שורה, למשל `GEMINI_API_KEY=המפתח-שלכם`. מוסיפים רק את מה שמשתמשים בו. מסך האבחון 🩺 מראה אילו מפתחות מוגדרים, ויכול לבדוק שהם עדיין עובדים.

## פרטיות

- הכל רץ על המחשב שלכם. הסרטונים, הפרויקטים וההגדרות נשארים בתיקיית ClipForge (`data/` ו-`workspace/`).
- מסך הדפדפן זמין רק בכתובת `127.0.0.1` (localhost), ונדרש בו טוקן גישה שמתחלף בכל הפעלה של ClipForge. פתיחה מהטלפון או מהרשת המקומית כבויה עד שמדליקים אותה.
- ‏ClipForge מתחבר לאינטרנט רק בשביל התכונות שהגדרתם (Gemini, יוטיוב, דיסקורד, Twitch), כדי לבדוק ב-GitHub אם יש גרסה חדשה, וכדי להוריד מודל של זיהוי דיבור בפעם הראשונה שמשתמשים בכתוביות.

## פתרון בעיות

<details>
<summary><b>"Windows protected your PC" כשפותחים את <code>ClipForge.vbs</code>.</b></summary>

‏ClipForge לא חתום בתעודת חתימת קוד, ולכן Windows SmartScreen מזהיר עליו כמו על כל קובץ לא חתום מהאינטרנט. לוחצים על **More info** (מידע נוסף), ואז על **Run anyway** (הפעל בכל זאת). כדי שהאזהרה לא תופיע על הקבצים שחולצו, לוחצים לחיצה ימנית על קובץ ה-zip *לפני* החילוץ, בוחרים **Properties** (מאפיינים), מסמנים **Unblock** (בטל חסימה) ולוחצים **OK**. כדי לוודא שה-zip הוא זה שפורסם, משווים את ה-SHA-256 שלו להערות הגרסה או לקובץ `SHA256SUMS.txt` שבעמוד ה-Release. ב-PowerShell: `Get-FileHash .\ClipForge-<version>-win64.zip`.

</details>

<details>
<summary><b>האנטי-וירוס חוסם קובץ או מכניס אותו להסגר.</b></summary>

‏`ClipForge.vbs` הוא סקריפט קטן שמפעיל את הפייתון שבחבילה (`launcher.pyw`) בלי חלון קונסולה, ויש תוכנות אנטי-וירוס שמסמנות מפעילים כאלה לפי היוריסטיקה. בודקים את ה-SHA-256 של ה-zip כמו למעלה, משחזרים את הקובץ, ומוסיפים את תיקיית ClipForge כחריגה. קובצי ה-zip של הגרסאות נבנים מקוד המקור של הריפו הזה עם `dev/build_portable.py`, ואת ה-SHA-256 שלהם בודקים מול הערות הגרסה. כש-CI ירוץ בריפו הציבורי, הגרסאות ייבנו ב-GitHub Actions ויגיעו עם אישור בנייה (build attestation), שאפשר לבדוק עם `gh attestation verify`.

</details>

<details>
<summary><b>אין לי כרטיס מסך של NVIDIA.</b></summary>

לא צריך. HEVC ו-AV1 מקודדים גם בכרטיסי AMD ‏(AMF) ו-Intel ‏(Quick Sync), ובמעבד כשאין כרטיס מתאים. ב**הגדרות כלליות** רואים איזה מקודד נמצא ואיזה בשימוש. פרופילי ה-NVENC של פרסום ה-Shorts עוברים לכרטיס שיש לכם. פלט H.264 בסטודיו ופרופיל ברירת המחדל של פרסום ה-Shorts (CPU Fallback, ‏H.264) משתמשים תמיד במעבד.

</details>

<details>
<summary><b>הפורט 8878 תפוס.</b></summary>

‏ClipForge מאזין בכתובת `127.0.0.1:8878`. כשמשהו כבר עונה בפורט הזה, `ClipForge.vbs` מניח ש-ClipForge כבר רץ ורק פותח את הדפדפן. לכן אם תוכנה אחרת משתמשת בפורט, נפתח הדף שלה או שגיאה במקום ClipForge. מוצאים אותה עם `netstat -ano | findstr :8878` (העמודה האחרונה היא מזהה התהליך, שמנהל המשימות מציג בלשונית Details), סוגרים אותה ומפעילים את ClipForge שוב.

</details>

<details>
<summary><b>איפה הנתונים שלי?</b></summary>

בתיקיית ClipForge, ליד `ClipForge.vbs`: ההגדרות, מסד הנתונים והלוגים ב-`data/`, והסרטונים, התוצרים והפרויקטים ב-`workspace/` (או בתיקיית הייצוא שבחרתם בהגדרות). המפתחות ב-`.env` באותה תיקייה, וההתחברות ליוטיוב ב-`client_secret.json` וב-`youtube_token.json`.

</details>

<details>
<summary><b>איך מעדכנים לגרסה חדשה?</b></summary>

‏ClipForge מודיע כשיוצאת גרסה חדשה ומקשר לעמוד ה-Release. עוצרים את ClipForge (לחיצה ימנית על הסמל שלו במגש המערכת, **כבה שרת**), מחלצים את ה-zip החדש לתיקייה חדשה, ומעתיקים אליה מהתיקייה הישנה את `data/`, ‏`workspace/`, ‏`.env` ואת קובצי יוטיוב (`client_secret.json`, ‏`youtube_token.json`). מפעילים את `ClipForge.vbs` החדש, ומוחקים את התיקייה הישנה אחרי שהכל עובד.

כדי לחסוך את ההעתקה בפעם הבאה, אפשר לשמור את הנתונים מחוץ לתיקיית התוכנה: מעבירים את `data/` ואת `workspace/` לתיקיות שבוחרים, ומגדירים את משתני הסביבה של המשתמש `CLIPFORGE_DATA_DIR` ו-`CLIPFORGE_WORKSPACE_DIR` אליהן (בהגדרות של Windows: "עריכת משתני סביבה עבור החשבון שלך"). מאז, גרסה חדשה רק צריך לחלץ.

</details>

<details>
<summary><b>איך מסירים?</b></summary>

עוצרים את ClipForge (סמל המגש, **כבה שרת**) ומוחקים את התיקייה שלו. ‏ClipForge לא מתקין שום דבר אחר, חוץ משני מקרים:
- אם הפעלתם את טיימר ההשכמה, מכבים אותו קודם בהגדרות, או מוחקים את המשימה `ClipForge\WakeForNextTask` ב-Task Scheduler (מתזמן המשימות).
- אם הגדרתם webhook של דיסקורד להתראות על סרטוני נתונים, הוא שמור ב-Windows Credential Manager (מנהל האישורים, Windows Credentials, ברשומה שמסתיימת ב-`@RocketLauncher`).

</details>

## Code signing policy

הגרסאות עדיין לא חתומות. איך החתימה תעבוד, מי מאשר אותה ומה האפליקציה שולחת לרשת:
[Code signing policy (באנגלית)](docs/code_signing_policy.md).

## רישיון

‏ClipForge מופץ ברישיון MIT, ראו [LICENSE](LICENSE). רכיבים של צד שלישי, כולל ה-ffmpeg שמגיע עם ה-Release, נשארים ברישיונות שלהם, שמפורטים בהודעות שמגיעות איתו.

## למפתחים

הרצה מקוד המקור, טסטים ומבנה הקוד: [docs/development.md](docs/development.md). מה מתוכנן בהמשך: [ROADMAP.md](ROADMAP.md) (באנגלית).

נוצר על ידי Solvaris · [עוד משחקים, תוספים וכלים](https://solvaris-website.vercel.app/he/)

</div>
