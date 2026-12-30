# Privacy and support pages for Schwippschwager – Genogramm (genogramm-eu/), de + nl.
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
SLUG = "genogramm-eu"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"
REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"

DE = dict(lang="de", name="Schwippschwager – Genogramm", h="Datenschutzerklärung", upd="Zuletzt aktualisiert: 2026-12-30", P=[
 ("Wer wir sind", f"Die App wird herausgegeben von {OWNER}. Kontakt: {M}."),
 ("Welche Daten die App verarbeitet", "Die App erfordert kein Konto bei uns. Deine Zeichnungen, Fehler, dein Fortschritt und deine Einstellungen werden auf deinem Gerät gespeichert. "
  "Alle Familien, Fragen und Tafeln sind in der App enthalten und werden von keinem Server geladen. Die App synchronisiert keine Daten mit einem Cloud-Dienst. "
  "Hast du die Geräte-Sicherung aktiviert, sind die App-Daten Teil deiner eigenen Sicherung. Wir betreiben keinen Server und erhalten nie Zugriff auf diese Daten."),
 ("PDF und „Fehler melden“", "Dein Blatt als PDF teilst du selbst über das iOS-Teilen-Menü; die App sendet es nirgendwohin. „Fehler melden“ öffnet deine Mail-App mit einem Text, den du vor dem Senden siehst und änderst. Die App hat keinen eigenen Server dafür."),
 ("Nutzungsstatistik (Google Analytics for Firebase)", "Die App sendet anonyme Nutzungsereignisse an Google Analytics for Firebase "
  "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): welche Bildschirme du öffnest sowie Schritte wie die erste Übung, die Anzeige des Kaufbildschirms und der Kauf. "
  "Firebase erfasst dabei technische Daten wie App-Version, iOS-Version, Gerätemodell, Land/Region (aus der IP-Adresse abgeleitet, die nicht gespeichert wird) und eine zufällige App-Instanz-ID. "
  "Deine Zeichnungen und Antworten werden nie gesendet. Die Daten werden nicht mit deiner Identität verknüpft, die App verwendet keine Werbe-ID (IDFA) und trackt dich nicht. "
  "Du kannst die Nutzungsstatistik jederzeit in den Einstellungen der App ausschalten. Google kann Daten in den USA verarbeiten (EU-US Data Privacy Framework). Ereignisdaten werden nach 14 Monaten gelöscht."),
 ("Kauf", "Der Einmalkauf wird vollständig von Apple über den App Store abgewickelt. Wir erhalten keine Zahlungsdaten."),
 ("Keine echten Fälle", "Alle Familien in der App sind erfunden. Gib keine echten Personen oder Fälle ein; die App ist kein Werkzeug für echte Akten."),
 ("Daten löschen", "Wenn du die App löschst, werden die App-Daten auf dem Gerät gelöscht. Sicherungen verwaltest du in den iOS-Einstellungen."),
 ("Deine Rechte", "Bei Fragen zur Erklärung oder zu deinen Daten (Art. 15–21 DSGVO) kontaktiere uns unter der oben genannten Adresse. Wir speichern keine Daten über dich auf eigenen Servern."),
 ("Änderungen", "Wir können diese Erklärung ändern. Das Datum oben zeigt die gültige Fassung.")],
 S=("Support", f"Fragen oder Probleme? Schreib an {M}. Wir antworten meist innerhalb von 2 Werktagen.", "Häufige Fragen", [
 ("Brauche ich Internet?", "Nein. Alle Inhalte sind in der App und funktionieren offline."),
 ("Was ist kostenlos, was gehört zum Kauf?", "Zum Ausprobieren sind 20 Familien, 30 Fragen und 10 schiefe Tafeln offen. Der Einmalkauf öffnet alles, ohne Abo und ohne Konto."),
 ("Wie stelle ich meinen Kauf wieder her?", "Einstellungen in der App → „Kauf wiederherstellen“. Nutze dieselbe Apple-ID, mit der du gekauft hast."),
 ("Wie bekomme ich mein Geld zurück?", f"Erstattungen bearbeitet Apple: {REFUND}."),
 ("Ist das ein Zeichenprogramm für echte Fälle?", "Nein. Alle Familien sind erfunden. Die App stellt keine Diagnosen und beurteilt keine Familie."),
 ("Zeichnet meine Schule anders?", "Möglich. Die App zeigt unter „Auch üblich“, wo Schulen abweichen. Es gibt kein bindendes Genogramm-Standard."),
 ("Ist die App offiziell?", "Nein. Schwippschwager ist eine unabhängige Übungshilfe und gehört zu keiner Hochschule, keinem Verband und keiner Prüfung.")], "Datenschutzerklärung"))

NL = dict(lang="nl", name="Koude kant – Genogram", h="Privacyverklaring", upd="Laatst bijgewerkt: 2026-12-30", P=[
 ("Wie wij zijn", f"De app wordt uitgegeven door {OWNER}. Contact: {M}."),
 ("Welke gegevens de app verwerkt", "De app vraagt geen account bij ons. Je tekeningen, fouten, voortgang en instellingen blijven op je toestel. "
  "Alle gezinnen, vragen en tafels zitten in de app en worden van geen enkele server geladen. De app synchroniseert niets met een clouddienst. "
  "Heb je de back-up van je toestel aan, dan zijn de appgegevens onderdeel van je eigen back-up. Wij hebben geen server en krijgen nooit toegang tot deze gegevens."),
 ("Pdf en „Fout melden“", "Je blad als pdf deel je zelf via het iOS-deelmenu; de app stuurt het nergens heen. „Fout melden“ opent je mail-app met een tekst die je vóór het versturen ziet en kunt aanpassen. De app heeft daarvoor geen eigen server."),
 ("Gebruiksstatistiek (Google Analytics for Firebase)", "De app stuurt anonieme gebruiksgebeurtenissen naar Google Analytics for Firebase "
  "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Ierland): welke schermen je opent en stappen zoals de eerste oefening, het tonen van het aankoopscherm en de aankoop. "
  "Firebase legt daarbij technische gegevens vast zoals appversie, iOS-versie, toestelmodel, land/regio (afgeleid van het IP-adres, dat niet wordt opgeslagen) en een willekeurige app-instantie-ID. "
  "Je tekeningen en antwoorden worden nooit verzonden. De gegevens worden niet aan je identiteit gekoppeld, de app gebruikt geen advertentie-ID (IDFA) en volgt je niet. "
  "Je kunt de gebruiksstatistiek altijd uitzetten in de instellingen van de app. Google kan gegevens in de VS verwerken (EU-US Data Privacy Framework). Gebeurtenisgegevens worden na 14 maanden verwijderd."),
 ("Aankoop", "De eenmalige aankoop verloopt volledig via Apple in de App Store. Wij ontvangen geen betaalgegevens."),
 ("Geen echte casussen", "Alle gezinnen in de app zijn verzonnen. Voer geen echte personen of casussen in; de app is geen hulpmiddel voor echte dossiers."),
 ("Gegevens verwijderen", "Als je de app verwijdert, worden de appgegevens op het toestel verwijderd. Back-ups beheer je in de iOS-instellingen."),
 ("Je rechten", "Voor vragen over deze verklaring of je gegevens (art. 15–21 AVG) kun je contact opnemen via het adres hierboven. Wij bewaren geen gegevens over jou op eigen servers."),
 ("Wijzigingen", "Wij kunnen deze verklaring wijzigen. De datum bovenaan toont de geldende versie.")],
 S=("Support", f"Vragen of problemen? Mail naar {M}. We antwoorden meestal binnen 2 werkdagen.", "Veelgestelde vragen", [
 ("Heb ik internet nodig?", "Nee. Alle inhoud zit in de app en werkt offline."),
 ("Wat is gratis, wat hoort bij de aankoop?", "Om te proberen staan 20 families, 30 vragen en 10 scheve tafels open. De eenmalige aankoop opent alles, zonder abonnement en zonder account."),
 ("Hoe herstel ik mijn aankoop?", "Instellingen in de app → „Aankoop herstellen”. Gebruik dezelfde Apple-ID waarmee je kocht."),
 ("Hoe krijg ik mijn geld terug?", f"Terugbetalingen handelt Apple af: {REFUND}."),
 ("Is dit een tekenprogramma voor echte casussen?", "Nee. Alle gezinnen zijn verzonnen. De app stelt geen diagnoses en beoordeelt geen gezin."),
 ("Tekent mijn opleiding anders?", "Mogelijk. De app laat onder „Ook gebruikelijk” zien waar opleidingen afwijken. Er is geen bindende genogramstandaard."),
 ("Is de app officieel?", "Nee. Koude kant is een onafhankelijk oefenhulpmiddel en hoort bij geen hogeschool, vereniging of examen.")], "Privacyverklaring"))

def page(title, body):
    return (f"<!doctype html><html lang='de'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>")

def priv(L):
    return f"<section lang='{L['lang']}'><h1>{L['h']} – {L['name']}</h1><p class='mu'>{L['upd']}</p>" + "".join(f"<h2>{a}</h2><p>{b}</p>" for a, b in L["P"]) + "</section>"

def sup(L):
    h, contact, faq, qs, p = L["S"]
    return f"<section lang='{L['lang']}'><h1>{h} – {L['name']}</h1><p>{contact}</p><h2>{faq}</h2>" + "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in qs) + f"<p><a href='../'>{p}</a></p></section>"

os.makedirs(f"{SLUG}/support", exist_ok=True)
os.makedirs(f"{SLUG}/app", exist_ok=True)
open(f"{SLUG}/index.html", "w").write(page("Schwippschwager – Genogramm – Datenschutz", priv(DE) + "<hr>" + priv(NL)))
open(f"{SLUG}/support/index.html", "w").write(page("Schwippschwager – Genogramm – Support", sup(DE) + "<hr>" + sup(NL)))
open(f"{SLUG}/app/index.html", "w").write(
    "<!doctype html><html lang='de'><head><meta charset='utf-8'><title>Schwippschwager – Genogramm</title><link rel='canonical' href='https://apps.baytech.nl/genogramm-eu/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>Schwippschwager – Genogramm</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "CloudKit" not in s, f
print("ok", SLUG)
