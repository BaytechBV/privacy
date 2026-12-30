# Datenschutz und Support für Viersteller (viersteller-at/), de.
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-30"
SLUG = "viersteller-at"
NAME = "Viersteller"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"
REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"

P = [("Wer wir sind", f"Die App wird herausgegeben von {OWNER}. Kontakt: {M}."),
 ("Welche Daten die App verarbeitet", "Die App erfordert kein Konto bei uns. Dein Lernfortschritt und deine Einstellungen werden auf deinem Gerät gespeichert. "
  "Alle Inhalte (Übungsfälle, Codes und Regeln) sind in der App enthalten und werden von keinem Server geladen. Es gibt kein Eingabefeld für Patientendaten; alle Fälle sind frei erfundene Übungsbeispiele. Die App synchronisiert keine Daten mit einem Cloud-Dienst. Hast du die Geräte-Sicherung aktiviert, sind die App-Daten Teil deiner eigenen Sicherung. "
  "Wir betreiben keinen Server und erhalten nie Zugriff auf diese Daten."),
 ("Nutzungsstatistik (Google Analytics for Firebase)", "Um zu sehen, welche Teile der App genutzt werden, sendet die App anonyme Nutzungsereignisse an Google Analytics for Firebase "
  "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): welche Bildschirme du öffnest sowie Schritte wie der erste gelöste Fall, die Anzeige des Kaufbildschirms und der Kauf. "
  "Firebase erfasst außerdem technische Daten wie App-Version, iOS-Version, Gerätemodell, Land/Region (aus der IP-Adresse abgeleitet, die nicht gespeichert wird) und eine zufällige App-Instanz-ID. "
  "Die App nutzt weder Mikrofon noch Kamera und enthält keine Patientendaten. Die Daten werden nicht mit deiner Identität verknüpft, die App verwendet keine Werbe-ID (IDFA) und trackt dich nicht. "
  "Rechtsgrundlage: unser berechtigtes Interesse an der Verbesserung der App (Art. 6 Abs. 1 lit. f DSGVO). Google kann Daten in den USA verarbeiten (EU-US Data Privacy Framework). "
  "Ereignisdaten werden nach 14 Monaten gelöscht. Du kannst die Statistik in den Einstellungen ausschalten."),
 ("Fehler melden", "„Fehler melden“ öffnet die Mail-App auf deinem Gerät. Nur was du dort selbst absendest, erreicht uns."),
 ("Kauf", "Der Einmalkauf wird vollständig von Apple über den App Store abgewickelt. Wir erhalten keine Zahlungsdaten."),
 ("Daten löschen", "Wenn du die App löschst, werden die App-Daten auf dem Gerät gelöscht. Sicherungen verwaltest du in den iOS-Einstellungen."),
 ("Deine Rechte", "Bei Fragen zur Erklärung oder zu deinen Daten (Art. 15–21 DSGVO) kontaktiere uns unter der oben genannten Adresse. Wir speichern keine Daten über dich auf eigenen Servern."),
 ("Änderungen", "Wir können diese Erklärung ändern. Das Datum oben zeigt die gültige Fassung.")]
QS = [("Brauche ich Internet?", "Nein. Alle Inhalte sind in der App und funktionieren offline."),
 ("Was ist kostenlos, was gehört zum Kauf?", "Der kostenlose Teil enthält eine Auswahl an Fällen. Der Einmalkauf schaltet alle Inhalte frei, ohne Abo."),
 ("Wie stelle ich den Kauf wieder her?", "Einstellungen in der App → „Käufe wiederherstellen“. Nutze dieselbe Apple-ID wie beim Kauf."),
 ("Wie bekomme ich mein Geld zurück?", f"Erstattungen bearbeitet Apple: {REFUND}."),
 ("Wie setze ich meinen Fortschritt zurück?", "Lösche die App und installiere sie neu; dann werden die Daten auf dem Gerät gelöscht."),
 ("Ersetzt die App eine Schulung?", "Nein. Sie dient nur zum Üben, nicht für echte Patientinnen und Patienten.")]

def page(title, body):
    return (f"<!doctype html><html lang='de'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>")

os.makedirs(f"{SLUG}/support", exist_ok=True)
os.makedirs(f"{SLUG}/app", exist_ok=True)
open(f"{SLUG}/index.html", "w").write(page(f"{NAME} – Datenschutz",
    f"<section id='de' lang='de'><h1>Datenschutzerklärung – {NAME}</h1><p class='mu'>Zuletzt aktualisiert: {UPDATED}</p>"
    + "".join(f"<h2>{a}</h2><p>{b}</p>" for a, b in P) + "<p><a href='support/'>Support</a></p></section>"))
open(f"{SLUG}/support/index.html", "w").write(page(f"{NAME} – Support",
    f"<section id='de' lang='de'><h1>Support – {NAME}</h1><p>Fragen oder Probleme? Schreib an {M}. Wir antworten in der Regel innerhalb von 2 Werktagen.</p><h2>Häufige Fragen</h2>"
    + "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in QS) + "<p><a href='../'>Datenschutzerklärung</a></p></section>"))
open(f"{SLUG}/app/index.html", "w").write(
    f"<!doctype html><html lang='de'><head><meta charset='utf-8'><title>{NAME} – ICD-10 üben</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – ICD-10 üben</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s, f
print("ok", SLUG)
