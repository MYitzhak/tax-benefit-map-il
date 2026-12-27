# מפת הטבות מס - יישובים מוטבים בישראל 2026

> [🌐 לאתר החי](https://myitzhak.github.io/tax-benefit-map-il/) · [English below](#english)

![Preview](./preview.png)

מפה אינטראקטיבית של **554 היישובים המוטבים** בישראל לשנת המס 2026, כולל מחשבון אישי שמראה כמה אפשר לחסוך בכל יישוב.

על פי סעיף 11 לפקודת מס הכנסה, תושבי יישובים מוטבים זכאים לזיכוי ממס בשיעור של **7% עד 20%** מההכנסה מיגיעה אישית, עד לתקרה שנתית. החיסכון יכול להגיע ל-**53,568₪ בשנה**.

## מה יש באתר

- 🗺️ **מפה אינטראקטיבית** של כל 554 היישובים, צבועה לפי שיעור ההטבה
- 🧮 **מחשבון מס** - הכנס/י משכורת חודשית ובחר/י יישוב, וקבל/י את החיסכון השנתי
- 🏆 **Top 10** היישובים עם החיסכון הגדול ביותר
- 🔍 חיפוש וסינון לפי שיעור הטבה
- 📱 רספונסיבי, עובד במובייל ובדסקטופ

## מקור הנתונים

[רשות המסים - לוח עזר לחישוב מס הכנסה ממשכורת ושכר עבודה, ינואר 2026](https://www.gov.il/he/pages/income-tax-monthly-deductions-booklet) - פרק ח', רשימת היישובים המוטבים (491 יישובים).

הודעת רשות המסים מ-2 באוגוסט 2026 (2026-000935), הטבות מס ליישוב אזור קו עימות מזרחי (63 יישובים).

הקואורדינטות של היישובים מבוססות על המאגר הפתוח [yuvadm/geolocations-il](https://github.com/yuvadm/geolocations-il) ועל [OpenStreetMap](https://www.openstreetmap.org/copyright) (© OpenStreetMap contributors, ODbL), אחרי השוואה ל-Wikidata. לשלושה יישובים (מחנה טלי, מחנה יוכבד ומחנה יפה) לא נמצא מיקום ברור, ולכן הם נמצאים רק במחשבון.

## כלים בשימוש

- [Leaflet](https://leafletjs.com/) - ספריית המפות
- [OpenStreetMap](https://www.openstreetmap.org/) - אריחי המפה
- HTML/CSS/JavaScript - ללא frameworks, ללא תלויות build

## תרומה ועדכונים

מצאת/ תקרה שגויה, יישוב חסר או טעות בנתונים? פתח/י Issue או Pull Request.

מבנה הנתונים ב-`data.js`:
```js
[שם, שיעור_הטבה_באחוזים, תקרה_שנתית_בשקלים, lat, lng]
```

כשאין מיקום ידוע, `lat` ו-`lng` הם `null`.

לקראת שנת המס הבאה - יש לבדוק עדכונים בלוח העזר של רשות המסים ולעדכן את `data.js` בהתאם.

## רישיון

[MIT](./LICENSE) - חופשי לשימוש, שינוי והפצה.

## ⚠️ הבהרה

האתר נועד למידע כללי בלבד ואינו מהווה תחליף לייעוץ מס מקצועי. הסתמכות על המידע באתר היא באחריות המשתמש בלבד. לחישוב מדויק של זכאות והטבה - יש להתייעץ עם רואה חשבון או יועץ מס מוסמך.

נתונים מעודכנים ל-**2 באוגוסט 2026**.

---

## English

Interactive map of **554 preferred-tax settlements in Israel** for tax year 2026, with a personal calculator that shows how much you'd save in each one.

Under section 11 of Israel's Income Tax Ordinance, residents of designated "preferred settlements" are entitled to an income-tax credit of **7%–20%** of earned income, up to an annual ceiling. The maximum saving is around **₪53,568 / year**.

### Features

- 🗺️ Interactive map of all 554 settlements, color-coded by benefit rate
- 🧮 Personal tax-saving calculator (monthly salary × settlement → annual saving)
- 🏆 Top 10 settlements by maximum saving
- 🔍 Search and filter by benefit rate
- 📱 Mobile-friendly, RTL Hebrew UI

### Data source

[Israel Tax Authority - Income Tax Monthly Deductions Booklet, January 2026](https://www.gov.il/he/pages/income-tax-monthly-deductions-booklet), Chapter 8 (491 settlements), and the Authority's notice of 2 August 2026 (2026-000935) on the eastern confrontation line (63 settlements).

Settlement coordinates from [yuvadm/geolocations-il](https://github.com/yuvadm/geolocations-il), and from [OpenStreetMap](https://www.openstreetmap.org/copyright) (© OpenStreetMap contributors, ODbL), checked against Wikidata. Three settlements have no clear location, so they appear in the calculator only.

### Stack

Vanilla HTML/CSS/JS + [Leaflet](https://leafletjs.com/) + [OpenStreetMap](https://www.openstreetmap.org/). No build step, no dependencies.

### License

[MIT](./LICENSE)

### Disclaimer

For general information only. Not tax advice. Consult a licensed accountant or tax advisor for actual eligibility and calculations.
