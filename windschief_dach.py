# Privacy and support pages for Windschief (windschief-dach/), de.
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-30"
SLUG = "windschief-dach"
NAME = "Windschief"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"
REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"

P = [("Datenschutzerklärung", "Zuletzt aktualisiert"),
 ("Wer wir sind", f"Die App wird herausgegeben von {OWNER}. Kontakt: {M}."),
 ("Welche Daten die App verarbeitet", "Die App erfordert kein Konto bei uns. Dein Fortschritt, deine Entscheidungen, ein optionales Prüfungsdatum und deine Einstellungen werden auf deinem Gerät gespeichert. "
  "Alle Szenen, Rechenaufgaben und Lektionen sind in der App enthalten und werden von keinem Server geladen. Die App synchronisiert keine Daten mit einem Cloud-Dienst. "
  "Hast du die Geräte-Sicherung aktiviert, sind die App-Daten Teil deiner eigenen Sicherung. Wir betreiben keinen Server und erhalten nie Zugriff auf diese Daten."),
 ("Berechtigungen", "Die App fragt weder nach Kamera, Standort, Mikrofon, Mitteilungen, Fotos noch Bluetooth."),
 ("Nutzungsstatistik (Google Analytics for Firebase)", "Die Nutzungsstatistik ist standardmäßig ausgeschaltet. Schaltest du in den Einstellungen „Nutzungsdaten teilen“ ein, sendet die App anonyme Nutzungsereignisse an Google Analytics for Firebase "
  "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): welche Bildschirme du öffnest sowie Schritte wie eine abgeschlossene Szene, die Anzeige des Kaufbildschirms und der Kauf. "
  "Firebase erfasst dabei technische Daten wie App-Version, iOS-Version, Gerätemodell, Land/Region (aus der IP-Adresse abgeleitet, die nicht gespeichert wird) und eine zufällige App-Instanz-ID. "
  "Deine Antworten und dein Fortschritt werden nie gesendet. Die Daten werden nicht mit deiner Identität verknüpft, die App verwendet keine Werbe-ID (IDFA) und trackt dich nicht. "
  "Du kannst die Einstellung jederzeit wieder ausschalten. Google kann Daten in den USA verarbeiten (EU-US Data Privacy Framework). Ereignisdaten werden nach 14 Monaten gelöscht."),
 ("Kauf", "Der Einmalkauf wird vollständig von Apple über den App Store abgewickelt. Wir erhalten keine Zahlungsdaten."),
 ("Daten löschen", "Wenn du die App löschst, werden die App-Daten auf dem Gerät gelöscht. Sicherungen verwaltest du in den iOS-Einstellungen."),
 ("Deine Rechte", "Bei Fragen zur Erklärung oder zu deinen Daten (Art. 15–21 DSGVO) kontaktiere uns unter der oben genannten Adresse. Wir speichern keine Daten über dich auf eigenen Servern."),
 ("Änderungen", "Wir können diese Erklärung ändern. Das Datum oben zeigt die gültige Fassung.")]

S = ("Support", f"Fragen oder Probleme? Schreib an {M}. Wir antworten meist innerhalb von 2 Werktagen.", "Häufige Fragen", [
 ("Brauche ich Internet?", "Nein. Alle Inhalte sind in der App und funktionieren offline."),
 ("Was ist kostenlos, was gehört zum Kauf?", "Zum Ausprobieren sind 50 Szenen, 20 Rechenaufgaben und 3 Lektionen offen. Der Einmalkauf öffnet alles (600 Szenen, 300 Rechenaufgaben, 32 Lektionen), ohne Abo."),
 ("Wie stelle ich meinen Kauf wieder her?", "Einstellungen in der App → „Käufe wiederherstellen“. Nutze dieselbe Apple-ID, mit der du gekauft hast."),
 ("Wie bekomme ich mein Geld zurück?", f"Erstattungen bearbeitet Apple: {REFUND}."),
 ("Ersetzt die App Unterricht oder ein Schulbuch?", "Nein. Windschief ist eine Übungshilfe für das Erkennen der Lage von Geraden und Ebenen im Raum; sie ersetzt weder Unterricht noch Schulbuch noch Formelsammlung."),
 ("Ist die App offiziell?", "Nein. Windschief ist eine unabhängige Übungshilfe und gehört zu keinem Ministerium, keiner Schule und keinem Verlag.")], "Datenschutzerklärung")

def page(title, body):
    return (f"<!doctype html><html lang='de'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>")

(h, upd), *rest = P
os.makedirs(f"{SLUG}/support", exist_ok=True)
os.makedirs(f"{SLUG}/app", exist_ok=True)
open(f"{SLUG}/index.html", "w").write(page(f"{NAME} – Datenschutz",
    f"<section lang='de'><h1>{h} – {NAME}</h1><p class='mu'>{upd}: {UPDATED}</p>" + "".join(f"<h2>{a}</h2><p>{b}</p>" for a, b in rest) + "</section>"))
h, contact, faq, qs, priv = S
open(f"{SLUG}/support/index.html", "w").write(page(f"{NAME} – Support",
    f"<section lang='de'><h1>{h} – {NAME}</h1><p>{contact}</p><h2>{faq}</h2>" + "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in qs) + f"<p><a href='../'>{priv}</a></p></section>"))
open(f"{SLUG}/app/index.html", "w").write(
    f"<!doctype html><html lang='de'><head><meta charset='utf-8'><title>{NAME} – Vektorgeometrie</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – Vektorgeometrie</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "CloudKit" not in s, f
print("ok", SLUG)
