# Privacy and support pages for Kochwäsche (kochwaesche-de/), de.
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-30"
SLUG = "kochwaesche-de"
NAME = "Kochwäsche"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"
REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"

P = [("Datenschutzerklärung", "Zuletzt aktualisiert"),
 ("Wer wir sind", f"Die App wird herausgegeben von {OWNER}. Kontakt: {M}."),
 ("Welche Daten die App verarbeitet", "Die App erfordert kein Konto bei uns. Deine Arbeitspläne, Antworten, Probeprüfungs-Ergebnisse und Einstellungen werden auf deinem Gerät gespeichert. "
  "Alle Inhalte (Arbeitsaufgaben, Fragen, Rechenaufgaben und Fachkarten) sind in der App enthalten und werden von keinem Server geladen. Die App synchronisiert keine Daten mit einem Cloud-Dienst. "
  "Erinnerungen sind lokale Benachrichtigungen auf deinem Gerät. Den Arbeitsplan als PDF teilst du selbst über das Teilen-Menü von iOS. Hast du die Geräte-Sicherung aktiviert, sind die App-Daten Teil deiner eigenen Sicherung. "
  "Wir betreiben keinen Server und erhalten nie Zugriff auf diese Daten."),
 ("Nutzungsstatistik (Google Analytics for Firebase)", "Um zu sehen, welche Teile der App genutzt werden, sendet die App anonyme Nutzungsereignisse an Google Analytics for Firebase "
  "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): welche Bildschirme du öffnest sowie Schritte wie die erste Arbeitsaufgabe, die Anzeige des Kaufbildschirms und der Kauf. "
  "Firebase erfasst außerdem technische Daten wie App-Version, iOS-Version, Gerätemodell, Land/Region (aus der IP-Adresse abgeleitet, die nicht gespeichert wird) und eine zufällige App-Instanz-ID. "
  "Deine eingetragenen Antworten und Texte werden nie gesendet; die App nutzt weder Mikrofon noch Kamera. Die Daten werden nicht mit deiner Identität verknüpft, die App verwendet keine Werbe-ID (IDFA) und trackt dich nicht. "
  "Rechtsgrundlage: unser berechtigtes Interesse an der Verbesserung der App (Art. 6 Abs. 1 lit. f DSGVO). Google kann Daten in den USA verarbeiten (EU-US Data Privacy Framework). "
  "Ereignisdaten werden nach 14 Monaten gelöscht. Du kannst die Statistik in den Einstellungen ausschalten."),
 ("Kauf", "Der Einmalkauf wird vollständig von Apple über den App Store abgewickelt. Wir erhalten keine Zahlungsdaten."),
 ("Daten löschen", "Wenn du die App löschst, werden die App-Daten auf dem Gerät gelöscht. Sicherungen verwaltest du in den iOS-Einstellungen."),
 ("Deine Rechte", "Bei Fragen zur Erklärung oder zu deinen Daten (Art. 15–21 DSGVO) kontaktiere uns unter der oben genannten Adresse. Wir speichern keine Daten über dich auf eigenen Servern."),
 ("Änderungen", "Wir können diese Erklärung ändern. Das Datum oben zeigt die gültige Fassung.")]

S = ("Support", f"Fragen oder Probleme? Schreib an {M}. Wir antworten meist innerhalb von 2 Werktagen.", "Häufige Fragen", [
 ("Brauche ich Internet?", "Nein. Alle Inhalte sind in der App und funktionieren offline."),
 ("Was ist kostenlos, was gehört zum Kauf?", "Zum Ausprobieren sind 3 Arbeitsaufgaben, 60 Fragen, 8 Rechenaufgaben, 12 Fachkarten, 1 Probeprüfung und 1 Auftragsübung offen. Der Einmalkauf öffnet alles, ohne Abo."),
 ("Wie stelle ich meinen Kauf wieder her?", "Einstellungen in der App → „Kauf wiederherstellen“. Nutze dieselbe Apple-ID, mit der du gekauft hast."),
 ("Wie bekomme ich mein Geld zurück?", f"Erstattungen bearbeitet Apple: {REFUND}."),
 ("Wie setze ich meinen Fortschritt zurück?", "Lösche die App und installiere sie neu; dann werden die Daten auf dem Gerät gelöscht."),
 ("Ist die App offiziell?", "Nein. Kochwäsche ist eine unabhängige Lernhilfe und gehört zu keiner Kammer, Schule oder Behörde. Deine Prüfungsvorgaben gelten immer vor den Hinweisen der App.")], "Datenschutzerklärung")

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
    f"<!doctype html><html lang='de'><head><meta charset='utf-8'><title>{NAME} – Hauswirtschaft üben</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – Hauswirtschaft üben</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "CloudKit" not in s, f
print("ok", SLUG)
