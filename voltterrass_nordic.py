# Privacy and support pages for Voltterrass (voltterrass-nordic/), sv/da/fi.
#   python3 voltterrass_nordic.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-30"
SLUG = "voltterrass-nordic"
NAME = "Voltterrass"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"

P = {
 "sv": [("Integritetspolicy", "Senast uppdaterad"),
  ("Vem vi är", f"Appen ges ut av {OWNER}. Kontakt: {M}."),
  ("Vilka data appen hanterar", "Appen kräver inget konto hos oss. Dina lösta elkretsar, framsteg och inställningar sparas på din enhet. "
   "Allt innehåll (elkretsar, förklaringar och källor) finns i appen och hämtas inte från någon server. Appen synkar inte data till någon molntjänst. Har du slagit på säkerhetskopiering av enheten ingår appens data i din egen säkerhetskopia. "
   "Vi har ingen server och får aldrig tillgång till dessa data."),
  ("Användningsstatistik (Google Analytics for Firebase)", "Användningsstatistiken är avstängd från början. Slår du på den i Inställningar skickar appen anonyma användningshändelser till Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): vilka skärmar du öppnar och steg som första lösta kretsen, visning av köpskärmen och köp. "
   "Firebase registrerar även tekniska data som appversion, iOS-version, enhetsmodell, land/region (härlett ur IP-adressen, som inte sparas) och ett slumpmässigt app-instans-ID. "
   "Dina svar skickas aldrig; appen använder inte mikrofon eller kamera. Data kopplas inte till din identitet, appen använder inte reklam-ID (IDFA) och spårar dig inte. "
   "Rättslig grund: ditt samtycke (GDPR art. 6.1 a), som du kan dra tillbaka när som helst i Inställningar. Google kan behandla data i USA (EU-US Data Privacy Framework). "
   "Händelsedata raderas efter 14 månader."),
  ("Köp", "Engångsköpet hanteras helt av Apple via App Store. Vi får inte dina betalningsuppgifter."),
  ("Radera dina data", "När du tar bort appen raderas appens data på enheten. Säkerhetskopior hanterar du i iOS Inställningar."),
  ("Dina rättigheter", "Har du frågor om policyn eller dina data (GDPR art. 15–21), kontakta oss på adressen ovan. Vi lagrar inga data om dig på egna servrar."),
  ("Ändringar", "Vi kan ändra denna policy. Datumet ovan visar gällande version.")],
 "da": [("Privatlivspolitik", "Sidst opdateret"),
  ("Hvem vi er", f"Appen udgives af {OWNER}. Kontakt: {M}."),
  ("Hvilke data appen behandler", "Appen kræver ingen konto hos os. Dine løste kredsløb, fremskridt og indstillinger gemmes på din enhed. "
   "Alt indhold (kredsløb, forklaringer og kilder) ligger i appen og hentes ikke fra nogen server. Appen synkroniserer ikke data til nogen skytjeneste. Har du slået sikkerhedskopiering af enheden til, indgår appens data i din egen sikkerhedskopi. "
   "Vi har ingen server og får aldrig adgang til disse data."),
  ("Brugsstatistik (Google Analytics for Firebase)", "Brugsstatistik er slået fra som standard. Slår du den til i Indstillinger, sender appen anonyme brugshændelser til Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): hvilke skærme du åbner, og trin som første løste kredsløb, visning af købsskærmen og køb. "
   "Firebase registrerer også tekniske data som appversion, iOS-version, enhedsmodel, land/område (udledt af IP-adressen, som ikke gemmes) og et tilfældigt app-instans-id. "
   "Dine svar sendes aldrig; appen bruger ikke mikrofon eller kamera. Data kobles ikke til din identitet, appen bruger ikke reklame-id (IDFA) og sporer dig ikke. "
   "Retsgrundlag: dit samtykke (GDPR art. 6, stk. 1, litra a), som du kan trække tilbage når som helst i Indstillinger. Google kan behandle data i USA (EU-US Data Privacy Framework). "
   "Hændelsesdata slettes efter 14 måneder."),
  ("Køb", "Engangskøbet håndteres helt af Apple via App Store. Vi får ikke dine betalingsoplysninger."),
  ("Slet dine data", "Når du sletter appen, slettes appens data på enheden. Sikkerhedskopier administrerer du i iOS Indstillinger."),
  ("Dine rettigheder", "Har du spørgsmål om politikken eller dine data (GDPR art. 15–21), så kontakt os på adressen ovenfor. Vi gemmer ingen data om dig på egne servere."),
  ("Ændringer", "Vi kan ændre denne politik. Datoen ovenfor viser den gældende version.")],
 "fi": [("Tietosuojakäytäntö", "Päivitetty viimeksi"),
  ("Keitä olemme", f"Sovelluksen julkaisee {OWNER}. Yhteystiedot: {M}."),
  ("Mitä tietoja sovellus käsittelee", "Sovellus ei vaadi meillä tiliä. Ratkaisemasi virtapiirit, edistymisesi ja asetuksesi tallennetaan laitteellesi. "
   "Kaikki sisältö (virtapiirit, selitykset ja lähteet) on sovelluksessa, eikä sitä haeta miltään palvelimelta. Sovellus ei synkronoi tietoja pilvipalveluun. Jos laitteen varmuuskopiointi on päällä, sovelluksen tiedot kuuluvat omaan varmuuskopioosi. "
   "Meillä ei ole palvelinta, emmekä saa näitä tietoja koskaan käyttöömme."),
  ("Käyttötilastot (Google Analytics for Firebase)", "Käyttötilastot ovat oletuksena pois päältä. Jos otat ne käyttöön Asetuksissa, sovellus lähettää nimettömiä käyttötapahtumia Google Analytics for Firebaseen "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irlanti): mitkä näytöt avaat sekä vaiheet kuten ensimmäinen ratkaistu piiri, ostonäytön katselu ja osto. "
   "Firebase tallentaa myös teknisiä tietoja kuten sovellusversion, iOS-version, laitemallin, maan/alueen (johdettu IP-osoitteesta, jota ei tallenneta) ja satunnaisen sovellusinstanssin tunnuksen. "
   "Vastauksiasi ei koskaan lähetetä; sovellus ei käytä mikrofonia eikä kameraa. Tietoja ei yhdistetä henkilöllisyyteesi, sovellus ei käytä mainostunnusta (IDFA) eikä seuraa sinua. "
   "Oikeusperuste: suostumuksesi (GDPR 6 artiklan 1 kohdan a alakohta), jonka voit peruuttaa milloin tahansa Asetuksissa. Google voi käsitellä tietoja Yhdysvalloissa (EU-US Data Privacy Framework). "
   "Tapahtumatiedot poistetaan 14 kuukauden kuluttua."),
  ("Osto", "Kertaosto käsitellään kokonaan Applen kautta App Storessa. Emme saa maksutietojasi."),
  ("Tietojen poistaminen", "Kun poistat sovelluksen, sen tiedot poistuvat laitteelta. Varmuuskopioita hallitset iOS:n Asetuksissa."),
  ("Oikeutesi", "Jos sinulla on kysyttävää käytännöstä tai tiedoistasi (GDPR 15–21 artikla), ota yhteyttä yllä olevaan osoitteeseen. Emme tallenna sinusta tietoja omille palvelimillemme."),
  ("Muutokset", "Voimme muuttaa tätä käytäntöä. Yllä oleva päiväys osoittaa voimassa olevan version.")],
}

REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"
S = {
 "sv": ("Support", f"Frågor eller problem? Skriv till {M}. Vi svarar oftast inom 2 vardagar.", "Vanliga frågor", [
  ("Behöver jag internet?", "Nej. Allt innehåll finns i appen och fungerar offline."),
  ("Vad ingår gratis och vad ingår i köpet?", "Gratisdelen innehåller ett urval elkretsar. Engångsköpet öppnar alla 420 elkretsar, utan prenumeration."),
  ("Hur återställer jag köpet?", "Inställningar i appen → «Återställ köp». Använd samma Apple-ID som du köpte med."),
  ("Hur får jag pengarna tillbaka?", f"Återbetalning hanteras av Apple: {REFUND}."),
  ("Är appen en kurs som ger behörighet?", "Nej. Appen är en övning i kretslösning och ersätter varken utbildning eller behörighet för elinstallationer."),
  ("Hur nollställer jag mina framsteg?", "Ta bort appen och installera den igen; då raderas data på enheten.")], "Integritetspolicy"),
 "da": ("Support", f"Spørgsmål eller problemer? Skriv til {M}. Vi svarer som regel inden for 2 hverdage.", "Ofte stillede spørgsmål", [
  ("Skal jeg have internet?", "Nej. Alt indhold ligger i appen og virker offline."),
  ("Hvad er gratis, og hvad er med i købet?", "Gratisdelen indeholder et udvalg af kredsløb. Engangskøbet åbner alle 420 kredsløb, uden abonnement."),
  ("Hvordan gendanner jeg mit køb?", "Indstillinger i appen → »Gendan køb«. Brug det samme Apple-id, som du købte med."),
  ("Hvordan får jeg pengene tilbage?", f"Refusion håndteres af Apple: {REFUND}."),
  ("Er appen et kursus, der giver autorisation?", "Nej. Appen er en øvelse i kredsløbsløsning og erstatter hverken uddannelse eller autorisation til elinstallationer."),
  ("Hvordan nulstiller jeg mine fremskridt?", "Slet appen og installer den igen; så slettes data på enheden.")], "Privatlivspolitik"),
 "fi": ("Tuki", f"Kysyttävää tai ongelmia? Kirjoita osoitteeseen {M}. Vastaamme yleensä 2 arkipäivän kuluessa.", "Usein kysytyt kysymykset", [
  ("Tarvitsenko internetyhteyden?", "Et. Kaikki sisältö on sovelluksessa ja toimii offline-tilassa."),
  ("Mikä on ilmaista ja mitä osto sisältää?", "Ilmainen osa sisältää valikoiman virtapiirejä. Kertaosto avaa kaikki 420 virtapiiriä ilman tilausta."),
  ("Miten palautan ostoksen?", "Sovelluksen Asetukset → ”Palauta ostokset”. Käytä samaa Apple-tunnusta, jolla ostit."),
  ("Miten saan rahani takaisin?", f"Hyvitykset käsittelee Apple: {REFUND}."),
  ("Antaako sovellus pätevyyden?", "Ei. Sovellus on virtapiirien ratkaisuharjoitus, eikä se korvaa koulutusta tai sähköasennusten pätevyyttä."),
  ("Miten nollaan edistymiseni?", "Poista sovellus ja asenna se uudelleen; silloin laitteen tiedot poistuvat.")], "Tietosuojakäytäntö"),
}
LANGS = ["sv", "da", "fi"]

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
    f"<!doctype html><html lang='sv'><head><meta charset='utf-8'><title>{NAME} – elkretsar</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – elkretsar</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "CloudKit" not in s, f
print("ok", SLUG)
