# Privacy and support pages for Hemmsaum (hemmsaum-dach/), de.
#   python3 hemmsaum_dach.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-31"
SLUG = "hemmsaum-dach"
NAME = "Hemmsaum"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"
REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"

P = [("Datenschutzerklärung", "Zuletzt aktualisiert"),
  ("Wer wir sind", f"Die App wird herausgegeben von {OWNER}. Kontakt: {M}."),
  ("Welche Daten die App verarbeitet", "Die App erfordert kein Konto bei uns und sammelt keine Namen, Orte oder E-Mail-Adressen. Deine Antworten, dein Übungsstand und deine Einstellungen werden nur auf deinem Gerät gespeichert. "
   "Alle Inhalte (Platten, Zeichen, Fälle, Aufgaben und Erklärungen) sind in der App enthalten und werden von keinem Server geladen. Die App kennt keine Patientendaten und liest keine Fotos von Platten ein; sie fragt weder Kamera, Mikrofon, Standort, Fotos noch Kontakte an. Wir betreiben keinen Server und erhalten nie Zugriff auf deinen Übungsstand."),
  ("Widget", "Das Widget zeigt eine Platte des Tages aus den Inhalten der App. Dafür nutzt die App eine App-Gruppe, die nur zwischen App und Widget auf deinem Gerät teilt; es wird nichts an uns gesendet."),
  ("Nutzungsstatistik (Google Analytics for Firebase)", "Um zu sehen, welche Teile der App genutzt werden, sendet die App anonyme Nutzungsereignisse an Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): welche Bildschirme du öffnest, Schritte wie das erste Verschieben einer Scheibe, die erste Antwort, das Öffnen eines Zeichens sowie die Anzeige des Kaufbildschirms und der Kauf. "
   "Firebase erfasst dabei auch technische Daten wie App-Version, iOS-Version, Gerätemodell, Land/Region (aus der IP-Adresse abgeleitet, die nicht gespeichert wird) und eine zufällige App-Instanz-ID. "
   "Du kannst die Messung jederzeit in den Einstellungen der App ausschalten; dann wird nichts mehr gesendet. Deine Antworten und der Inhalt der Platten werden nie gesendet. Die Daten werden nicht mit deiner Identität verknüpft, die App verwendet keine Werbe-ID (IDFA) und verfolgt dich nicht. "
   "Rechtsgrundlage: unser berechtigtes Interesse an der Verbesserung der App (Art. 6 Abs. 1 lit. f DSGVO); du kannst in den Einstellungen widersprechen. Google kann Daten in den USA verarbeiten (EU-US Data Privacy Framework). Ereignisdaten werden nach 14 Monaten gelöscht."),
  ("Kauf", "Der Einmalkauf wird vollständig von Apple über den App Store abgewickelt. Wir erhalten keine Zahlungsdaten."),
  ("Daten löschen", "Wenn du die App löschst, werden die App-Daten auf dem Gerät gelöscht. Sicherungen verwaltest du in den iOS-Einstellungen."),
  ("Deine Rechte", "Bei Fragen zur Erklärung oder zu deinen Daten (Art. 15–21 DSGVO) kontaktiere uns unter der oben genannten Adresse. Wir speichern keine Daten über dich auf eigenen Servern."),
  ("Änderungen", "Wir können diese Erklärung ändern. Das Datum oben zeigt die gültige Fassung.")]

S = ("Support", f"Fragen oder Probleme? Schreib an {M}. Wir antworten in der Regel innerhalb von 2 Werktagen.", "Häufige Fragen", [
  ("Brauche ich Internet?", "Nein. Alle Inhalte sind in der App und funktionieren offline."),
  ("Ersetzt die App einen Kurs oder die Behandlung?", "Nein. Hemmsaum ist ein Übungswerkzeug zum Lesen gezeichneter Antibiogramm-Platten. Die App liest keine echten Befunde, gibt keine Diagnose und keine Therapieempfehlung, vergibt kein Zertifikat und ersetzt weder Ausbildung noch Laborstandards."),
  ("Was ist kostenlos, was gehört zum Kauf?", "Der kostenlose Teil enthält eine Auswahl an Platten, Zeichen, Fällen und Aufgaben. Der Einmalkauf schaltet alle Inhalte frei, ohne Abo und ohne Konto."),
  ("Wie stelle ich den Kauf wieder her?", "Einstellungen in der App → „Kauf wiederherstellen“. Nutze dieselbe Apple-ID wie beim Kauf."),
  ("Wie bekomme ich mein Geld zurück?", f"Erstattungen bearbeitet Apple: {REFUND}."),
  ("Wie setze ich meinen Übungsstand zurück?", "Lösche die App und installiere sie neu; dann werden die Daten auf dem Gerät gelöscht.")], "Datenschutzerklärung")

def page(title, body):
    return (f"<!doctype html><html lang='de'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>")

(h, upd), *rest = P
priv = f"<section id='de' lang='de'><h1>{h} – {NAME}</h1><p class='mu'>{upd}: {UPDATED}</p>" + "".join(f"<h2>{a}</h2><p>{b}</p>" for a, b in rest) + "</section>"
h, contact, faq, qs, back = S
sup = f"<section id='de' lang='de'><h1>{h} – {NAME}</h1><p>{contact}</p><h2>{faq}</h2>" + "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in qs) + f"<p><a href='../'>{back}</a></p></section>"
os.makedirs(f"{SLUG}/support", exist_ok=True)
os.makedirs(f"{SLUG}/app", exist_ok=True)
open(f"{SLUG}/index.html", "w").write(page(f"{NAME} – Datenschutz", priv))
open(f"{SLUG}/support/index.html", "w").write(page(f"{NAME} – Support", sup))
open(f"{SLUG}/app/index.html", "w").write(
    f"<!doctype html><html lang='de'><head><meta charset='utf-8'><title>{NAME} – Antibiogramm üben</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – Antibiogramm üben</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "CloudKit" not in s, f
print("ok", SLUG)
