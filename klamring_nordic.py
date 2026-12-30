# Privacy and support pages for Klämring (klamring-nordic/), sv/nb/fi.
#   python3 klamring_nordic.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-30"
SLUG = "klamring-nordic"
NAME = "Klämring"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"
G = "Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4"

P = {
 "sv": [("Integritetspolicy", "Senast uppdaterad"),
  ("Vem vi är", f"Appen ges ut av {OWNER}. Kontakt: {M}."),
  ("Vilka data appen hanterar", "Appen kräver inget konto hos oss. Dina svar, dina byggen, återkallningstider och inställningar sparas på din enhet. "
   "Alla frågor, övningsprov och byggen finns i appen och hämtas inte från någon server. Appen använder inte plats, kamera, mikrofon eller dina bilder. "
   "Widgeten med dagens fråga läser bara data som appen själv delar med den på din enhet. Appen synkar inte data till någon molntjänst. Vi har ingen server och får aldrig tillgång till dessa data."),
  ("Användningsstatistik (Google Analytics for Firebase)", f"För att se vilka delar av appen som används skickar appen anonyma användningshändelser till Google Analytics for Firebase ({G}, Irland): vilka skärmar du öppnar och steg som första bygget, visning av köpskärmen och köp. "
   "Firebase registrerar även tekniska data som appversion, iOS-version, enhetsmodell, land/region (härlett ur IP-adressen, som inte sparas) och ett slumpmässigt app-instans-ID. "
   "Dina svar och byggen skickas aldrig. Data kopplas inte till din identitet, appen använder inte reklam-ID (IDFA) och spårar dig inte. "
   "Rättslig grund: vårt berättigade intresse av att förbättra appen (GDPR art. 6.1 f). Google kan behandla data i USA (EU-US Data Privacy Framework). Händelsedata raderas efter 14 månader. Du kan stänga av statistiken i Inställningar."),
  ("Köp", "Engångsköpet hanteras helt av Apple via App Store. Vi får inte dina betalningsuppgifter."),
  ("Radera dina data", "När du tar bort appen raderas appens data på enheten."),
  ("Viktigt om användning", "Klämring är en övning och ersätter varken branschregler, tillverkarens monteringsanvisning eller behörig utbildning. Följ alltid gällande regler och tillverkarens anvisning vid verkligt arbete."),
  ("Dina rättigheter", "Har du frågor om policyn eller dina data (GDPR art. 15–21), kontakta oss på adressen ovan. Vi lagrar inga data om dig på egna servrar."),
  ("Ändringar", "Vi kan ändra denna policy. Datumet ovan visar gällande version.")],
 "nb": [("Personvernerklæring", "Sist oppdatert"),
  ("Hvem vi er", f"Appen er utgitt av {OWNER}. Kontakt: {M}."),
  ("Hvilke data appen behandler", "Appen krever ingen konto hos oss. Svarene dine, byggene dine, repetisjonstider og innstillinger lagres på enheten din. "
   "Alle spørsmål, prøveeksamener og bygg ligger i appen og hentes ikke fra noen server. Appen bruker ikke posisjon, kamera, mikrofon eller bildene dine. "
   "Widgeten med dagens spørsmål leser bare data som appen selv deler med den på enheten din. Appen synkroniserer ikke data til noen skytjeneste. Vi har ingen server og får aldri tilgang til disse dataene."),
  ("Bruksstatistikk (Google Analytics for Firebase)", f"For å se hvilke deler av appen som brukes, sender appen anonyme brukshendelser til Google Analytics for Firebase ({G}, Irland): hvilke skjermer du åpner, og trinn som første bygg, visning av kjøpsskjermen og kjøp. "
   "Firebase registrerer også tekniske data som appversjon, iOS-versjon, enhetsmodell, land/region (utledet fra IP-adressen, som ikke lagres) og en tilfeldig app-instans-ID. "
   "Svarene og byggene dine sendes aldri. Data kobles ikke til identiteten din, appen bruker ikke reklame-ID (IDFA) og sporer deg ikke. "
   "Rettslig grunnlag: vår berettigede interesse i å forbedre appen (GDPR art. 6 nr. 1 bokstav f). Google kan behandle data i USA (EU-US Data Privacy Framework). Hendelsesdata slettes etter 14 måneder. Du kan slå av statistikken i Innstillinger."),
  ("Kjøp", "Engangskjøpet håndteres helt av Apple via App Store. Vi får ikke betalingsopplysningene dine."),
  ("Slette dataene dine", "Når du sletter appen, slettes appens data på enheten."),
  ("Viktig om bruk", "Klämring er en øvelse og erstatter verken bransjeregler, produsentens monteringsanvisning eller godkjent opplæring. Følg alltid gjeldende regler og produsentens anvisning i faktisk arbeid."),
  ("Dine rettigheter", "Har du spørsmål om erklæringen eller dataene dine (GDPR art. 15–21), kontakt oss på adressen ovenfor. Vi lagrer ingen data om deg på egne servere."),
  ("Endringer", "Vi kan endre denne erklæringen. Datoen ovenfor viser gjeldende versjon.")],
 "fi": [("Tietosuojaseloste", "Päivitetty viimeksi"),
  ("Keitä olemme", f"Sovelluksen julkaisija on {OWNER}. Yhteys: {M}."),
  ("Mitä tietoja sovellus käsittelee", "Sovellus ei vaadi meillä tiliä. Vastauksesi, rakennustehtäväsi, kertausajat ja asetukset tallennetaan laitteellesi. "
   "Kaikki kysymykset, koekokeet ja tehtävät ovat sovelluksessa, eikä niitä haeta miltään palvelimelta. Sovellus ei käytä sijaintia, kameraa, mikrofonia eikä kuviasi. "
   "Päivän kysymys -widget lukee vain tietoja, jotka sovellus itse jakaa sille laitteellasi. Sovellus ei synkronoi tietoja pilvipalveluun. Meillä ei ole palvelinta, emmekä koskaan saa näitä tietoja."),
  ("Käyttötilastot (Google Analytics for Firebase)", f"Nähdäksemme, mitä sovelluksen osia käytetään, sovellus lähettää anonyymejä käyttötapahtumia Google Analytics for Firebaseen ({G}, Irlanti): mitkä näkymät avaat sekä vaiheita, kuten ensimmäinen tehtävä, ostonäkymän avaus ja osto. "
   "Firebase tallentaa myös teknisiä tietoja, kuten sovellusversion, iOS-version, laitemallin, maan/alueen (johdettu IP-osoitteesta, jota ei tallenneta) ja satunnaisen sovellusinstanssin tunnuksen. "
   "Vastauksiasi ja tehtäviäsi ei koskaan lähetetä. Tietoja ei yhdistetä henkilöllisyyteesi, sovellus ei käytä mainostunnusta (IDFA) eikä seuraa sinua. "
   "Oikeusperuste: oikeutettu etumme parantaa sovellusta (GDPR 6 artiklan 1 kohdan f alakohta). Google voi käsitellä tietoja Yhdysvalloissa (EU-US Data Privacy Framework). Tapahtumatiedot poistetaan 14 kuukauden kuluttua. Voit kytkeä tilastot pois Asetuksista."),
  ("Ostot", "Kertaostoa käsittelee kokonaan Apple App Storen kautta. Emme saa maksutietojasi."),
  ("Tietojesi poistaminen", "Kun poistat sovelluksen, sen tiedot poistuvat laitteeltasi."),
  ("Tärkeää käytöstä", "Klämring on harjoitus, eikä se korvaa alan ohjeita, valmistajan asennusohjetta eikä pätevää koulutusta. Noudata todellisessa työssä aina voimassa olevia määräyksiä ja valmistajan ohjetta."),
  ("Oikeutesi", "Jos sinulla on kysyttävää selosteesta tai tiedoistasi (GDPR 15–21 artikla), ota yhteyttä yllä olevaan osoitteeseen. Emme tallenna sinusta tietoja omille palvelimillemme."),
  ("Muutokset", "Voimme muuttaa tätä selostetta. Yllä oleva päivämäärä näyttää voimassa olevan version.")],
}

REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"
S = {
 "sv": ("Support", f"Frågor eller problem? Skriv till {M}. Vi svarar oftast inom 2 vardagar.", "Vanliga frågor", [
  ("Behöver jag internet?", "Nej. Allt innehåll finns i appen och fungerar offline."),
  ("Vad ingår gratis och vad ingår i köpet?", "Gratisdelen innehåller ett urval frågor, byggen och ett övningsprov. Engångsköpet öppnar allt innehåll, utan prenumeration."),
  ("Hur återställer jag köpet?", "Inställningar i appen → «Återställ köp». Använd samma Apple-ID som du köpte med."),
  ("Hur får jag pengarna tillbaka?", f"Återbetalning hanteras av Apple: {REFUND}."),
  ("Ersätter appen branschreglerna?", "Nej. Appen är en övning. Följ alltid gällande branschregler och tillverkarens anvisning."),
  ("Hur nollställer jag mina framsteg?", "Ta bort appen och installera den igen; då raderas data på enheten.")], "Integritetspolicy"),
 "nb": ("Support", f"Spørsmål eller problemer? Skriv til {M}. Vi svarer som regel innen 2 virkedager.", "Vanlige spørsmål", [
  ("Trenger jeg internett?", "Nei. Alt innhold ligger i appen og fungerer offline."),
  ("Hva er gratis, og hva er med i kjøpet?", "Gratisdelen har et utvalg spørsmål, bygg og én prøveeksamen. Engangskjøpet åpner alt innhold, uten abonnement."),
  ("Hvordan gjenoppretter jeg kjøpet?", "Innstillinger i appen → «Gjenopprett kjøp». Bruk samme Apple-ID som du kjøpte med."),
  ("Hvordan får jeg pengene tilbake?", f"Refusjon håndteres av Apple: {REFUND}."),
  ("Erstatter appen bransjereglene?", "Nei. Appen er en øvelse. Følg alltid gjeldende bransjeregler og produsentens anvisning."),
  ("Hvordan nullstiller jeg fremgangen min?", "Slett appen og installer den på nytt; da slettes dataene på enheten.")], "Personvernerklæring"),
 "fi": ("Tuki", f"Kysyttävää tai ongelmia? Kirjoita osoitteeseen {M}. Vastaamme yleensä 2 arkipäivän kuluessa.", "Usein kysyttyä", [
  ("Tarvitsenko internetin?", "Et. Kaikki sisältö on sovelluksessa ja toimii offline-tilassa."),
  ("Mikä on ilmaista ja mitä ostoon kuuluu?", "Ilmainen osa sisältää valikoiman kysymyksiä, tehtäviä ja yhden koekokeen. Kertaosto avaa koko sisällön ilman tilausta."),
  ("Miten palautan oston?", "Sovelluksen Asetukset → «Palauta osto». Käytä samaa Apple-tunnusta kuin ostaessasi."),
  ("Miten saan rahani takaisin?", f"Hyvityksen käsittelee Apple: {REFUND}."),
  ("Korvaako sovellus alan ohjeet?", "Ei. Sovellus on harjoitus. Noudata aina voimassa olevia ohjeita ja valmistajan ohjetta."),
  ("Miten nollaan edistymiseni?", "Poista sovellus ja asenna se uudelleen; tällöin laitteen tiedot poistuvat.")], "Tietosuojaseloste"),
}
LANGS = ["sv", "nb", "fi"]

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
    f"<!doctype html><html lang='sv'><head><meta charset='utf-8'><title>{NAME} – våtrum</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – våtrum</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "CloudKit" not in s, f
print("ok", SLUG)
