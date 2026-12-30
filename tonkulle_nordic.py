# Privacy and support pages for Tonkulle (tonkulle-nordic/), sv/nb/en.
#   python3 tonkulle_nordic.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-30"
SLUG = "tonkulle-nordic"
NAME = "Tonkulle"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"

P = {
 "sv": [("Integritetspolicy", "Senast uppdaterad"),
  ("Vem vi är", f"Appen ges ut av {OWNER}. Kontakt: {M}."),
  ("Vilka data appen hanterar", "Appen kräver inget konto hos oss. Dina övningsresultat och inställningar sparas på din enhet. "
   "Mikrofonen används bara medan du övar, för att mäta tonhöjden i din röst på enheten. Ljudet sparas inte och lämnar aldrig din enhet. "
   "Har du slagit på säkerhetskopiering av enheten ingår appens data i din egen iCloud-kopia hos Apple. "
   "Vi har ingen server och får aldrig tillgång till dessa data."),
  ("Användningsstatistik (Google Analytics for Firebase)", "För att se vilka delar av appen som används skickar appen anonyma användningshändelser till Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): vilka skärmar du öppnar och steg som första övningen, visning av köpskärmen och köp. "
   "Firebase registrerar även tekniska data som appversion, iOS-version, enhetsmodell, land/region (härlett ur IP-adressen, som inte sparas) och ett slumpmässigt app-instans-ID. "
   "Din röst och dina inspelningar skickas aldrig. Data kopplas inte till din identitet, appen använder inte reklam-ID (IDFA) och spårar dig inte. "
   "Rättslig grund: vårt berättigade intresse av att förbättra appen (GDPR art. 6.1 f). Google kan behandla data i USA (EU-US Data Privacy Framework). "
   "Händelsedata raderas efter 14 månader. Du kan stänga av statistiken i Inställningar."),
  ("Köp", "Engångsköpet hanteras helt av Apple via App Store. Vi får inte dina betalningsuppgifter."),
  ("Radera dina data", "När du tar bort appen raderas appens data på enheten. Säkerhetskopior hanterar du i iOS Inställningar."),
  ("Dina rättigheter", "Har du frågor om policyn eller dina data (GDPR art. 15–21), kontakta oss på adressen ovan. Vi lagrar inga data om dig på egna servrar."),
  ("Ändringar", "Vi kan ändra denna policy. Datumet ovan visar gällande version.")],
 "nb": [("Personvernerklæring", "Sist oppdatert"),
  ("Hvem vi er", f"Appen er utgitt av {OWNER}. Kontakt: {M}."),
  ("Hvilke data appen behandler", "Appen krever ingen konto hos oss. Øvingsresultatene og innstillingene dine lagres på enheten din. "
   "Mikrofonen brukes bare mens du øver, for å måle tonehøyden i stemmen din på enheten. Lyden lagres ikke og forlater aldri enheten. "
   "Har du slått på sikkerhetskopiering av enheten, inngår appens data i din egen iCloud-kopi hos Apple. "
   "Vi har ingen server og får aldri tilgang til disse dataene."),
  ("Bruksstatistikk (Google Analytics for Firebase)", "For å se hvilke deler av appen som brukes, sender appen anonyme brukshendelser til Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): hvilke skjermer du åpner, og trinn som første øvelse, visning av kjøpsskjermen og kjøp. "
   "Firebase registrerer også tekniske data som appversjon, iOS-versjon, enhetsmodell, land/region (utledet fra IP-adressen, som ikke lagres) og en tilfeldig app-instans-ID. "
   "Stemmen din og opptak sendes aldri. Data kobles ikke til identiteten din, appen bruker ikke reklame-ID (IDFA) og sporer deg ikke. "
   "Rettslig grunnlag: vår berettigede interesse i å forbedre appen (GDPR art. 6 nr. 1 bokstav f). Google kan behandle data i USA (EU-US Data Privacy Framework). "
   "Hendelsesdata slettes etter 14 måneder. Du kan slå av statistikken i Innstillinger."),
  ("Kjøp", "Engangskjøpet håndteres helt av Apple via App Store. Vi får ikke betalingsopplysningene dine."),
  ("Slette dataene dine", "Når du sletter appen, slettes appens data på enheten. Sikkerhetskopier administrerer du i iOS-innstillinger."),
  ("Dine rettigheter", "Har du spørsmål om erklæringen eller dataene dine (GDPR art. 15–21), kontakt oss på adressen ovenfor. Vi lagrer ingen data om deg på egne servere."),
  ("Endringer", "Vi kan endre denne erklæringen. Datoen ovenfor viser gjeldende versjon.")],
 "en": [("Privacy Policy", "Last updated"),
  ("Who we are", f"The app is published by {OWNER}. Contact: {M}."),
  ("What data the app handles", "The app needs no account with us. Your practice results and settings are stored on your device. "
   "The microphone is used only while you practise, to measure the pitch of your voice on the device. The audio is not saved and never leaves your device. "
   "If you have device backup turned on, the app's data is part of your own iCloud backup with Apple. "
   "We run no server and never get access to this data."),
  ("Usage statistics (Google Analytics for Firebase)", "To see which parts of the app are used, the app sends anonymous usage events to Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Ireland): which screens you open and steps such as the first exercise, viewing the purchase screen and purchase. "
   "Firebase also records technical data such as app version, iOS version, device model, country/region (derived from the IP address, which is not stored) and a random app instance ID. "
   "Your voice and recordings are never sent. Data is not linked to your identity, the app does not use the advertising ID (IDFA) and does not track you. "
   "Legal basis: our legitimate interest in improving the app (GDPR Art. 6(1)(f)). Google may process data in the USA (EU-US Data Privacy Framework). "
   "Event data is deleted after 14 months. You can turn the statistics off in Settings."),
  ("Purchase", "The one-time purchase is handled entirely by Apple through the App Store. We do not receive your payment details."),
  ("Deleting your data", "When you delete the app, its data on the device is deleted. You manage backups in iOS Settings."),
  ("Your rights", "If you have questions about this policy or your data (GDPR Art. 15–21), contact us at the address above. We store no data about you on our own servers."),
  ("Changes", "We may change this policy. The date above shows the current version.")],
}

REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"
S = {
 "sv": ("Support", f"Frågor eller problem? Skriv till {M}. Vi svarar oftast inom 2 vardagar.", "Vanliga frågor", [
  ("Behöver jag internet?", "Nej. Allt innehåll finns i appen och fungerar offline."),
  ("Vad ingår gratis och vad ingår i köpet?", "Gratisdelen innehåller ett urval ord. Engångsköpet öppnar alla ord, utan prenumeration."),
  ("Sparas min röst?", "Nej. Mikrofonen mäter tonhöjden på enheten medan du övar; ljudet sparas inte och skickas aldrig."),
  ("Hur återställer jag köpet?", "Inställningar i appen → «Återställ köp». Använd samma Apple-ID som du köpte med."),
  ("Hur får jag pengarna tillbaka?", f"Återbetalning hanteras av Apple: {REFUND}.")], "Integritetspolicy"),
 "nb": ("Support", f"Spørsmål eller problemer? Skriv til {M}. Vi svarer som regel innen 2 virkedager.", "Vanlige spørsmål", [
  ("Trenger jeg internett?", "Nei. Alt innhold ligger i appen og fungerer offline."),
  ("Hva er gratis, og hva er med i kjøpet?", "Gratisdelen har et utvalg ord. Engangskjøpet åpner alle ord, uten abonnement."),
  ("Lagres stemmen min?", "Nei. Mikrofonen måler tonehøyden på enheten mens du øver; lyden lagres ikke og sendes aldri."),
  ("Hvordan gjenoppretter jeg kjøpet?", "Innstillinger i appen → «Gjenopprett kjøp». Bruk samme Apple-ID som du kjøpte med."),
  ("Hvordan får jeg pengene tilbake?", f"Refusjon håndteres av Apple: {REFUND}.")], "Personvernerklæring"),
 "en": ("Support", f"Questions or problems? Write to {M}. We usually reply within 2 working days.", "FAQ", [
  ("Do I need internet?", "No. All content is in the app and works offline."),
  ("What is free and what is in the purchase?", "The free part has a selection of words. The one-time purchase unlocks all words, with no subscription."),
  ("Is my voice saved?", "No. The microphone measures pitch on the device while you practise; the audio is not saved and never sent."),
  ("How do I restore my purchase?", "Settings in the app → “Restore purchases”. Use the same Apple ID you bought with."),
  ("How do I get a refund?", f"Refunds are handled by Apple: {REFUND}.")], "Privacy Policy"),
}
LANGS = ["sv", "nb", "en"]

def page(title, lang, nav, body):
    return (f"<!doctype html><html lang='{lang}'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{title}</title><style>{CSS}</style></head><body><nav>{nav}</nav>{body}</body></html>")

nav = "".join(f"<a href='#{l}'>{l.upper()}</a>" for l in LANGS)
secs = []
for l in LANGS:
    (h, upd), *rest = P[l]
    secs.append(f"<section id='{l}' lang='{l}'><h1>{h} – {NAME}</h1><p class='mu'>{upd}: {UPDATED}</p>"
                + "".join(f"<h2>{a}</h2><p>{b}</p>" for a, b in rest) + "</section>")
os.makedirs(f"{SLUG}/support", exist_ok=True)
os.makedirs(f"{SLUG}/app", exist_ok=True)
open(f"{SLUG}/index.html", "w").write(page(f"{NAME} – Privacy", "sv", nav, "<hr>".join(secs)))
secs = []
for l in LANGS:
    h, contact, faq, qs, priv = S[l]
    secs.append(f"<section id='{l}' lang='{l}'><h1>{h} – {NAME}</h1><p>{contact}</p><h2>{faq}</h2>"
                + "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in qs) + f"<p><a href='../'>{priv}</a></p></section>")
open(f"{SLUG}/support/index.html", "w").write(page(f"{NAME} – Support", "sv", nav, "<hr>".join(secs)))
open(f"{SLUG}/app/index.html", "w").write(
    f"<!doctype html><html lang='sv'><head><meta charset='utf-8'><title>{NAME} – uttal och melodi</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – uttal och melodi</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "CloudKit" not in s, f
print("ok", SLUG)
