# /app landing page for elschema-nordic (Vilokontakt, sv/nb/da), same layout as hjulvett-se/app/. Text = store listing (elschema-nordic/store/metadata.json).
#   python3 elschema_app.py
import html
APP_ID = "6851774201"
CSS = ("body{font:16px/1.6 -apple-system,system-ui,sans-serif;max-width:720px;margin:0 auto;padding:24px 16px;color:#111827;background:#f3f5f8;overflow-wrap:anywhere}"
       "a{color:#1d4ed8}h1{font-size:28px;line-height:1.15}h2{font-size:18px;margin-top:24px}h3{font-size:16px;margin-bottom:0}section{border-top:2px solid #111827;margin-top:32px}nav a{margin-right:12px}"
       ".btn{display:inline-block;background:#1d4ed8;color:#fff;text-decoration:none;padding:12px 20px;font-weight:700;border-radius:12px}.shots{display:flex;gap:12px;overflow-x:auto;margin:24px 0}.shots img{width:200px;flex:none;border-radius:14px}"
       "@media (prefers-color-scheme:dark){body{background:#0b1530;color:#e5e9f2}a{color:#93b4ff}section{border-color:#26314f}}")
L = {
 "sv": dict(lab="Svenska", name="Vilokontakt – läs elschema", tag="Kopplingsscheman för elektriker",
  intro="Du får ett kretsschema och en tom tidsremsa: när drar reläet K1? När tänds lampan? Tejpa remsan, kör schemat och se var din gissning skiljer sig. Där remsorna skiljer sig åt lyser kontakten som ansvarar, och en mening säger vad den gör.",
  li=["Självhållning, fram och back, tidreläer, stjärna–triangel, nivåvakt, trappkoppling och nödstopp", "Slutande och brytande kontakter och numren 13–14, 21–22, 15–16 och 15–18",
      "Felsökning på papper: beräknad och verklig remsa bredvid varandra, och du pekar på kontakten som inte gör sitt", "90 scheman med fem uppgifter vardera (450 uppgifter) och 120 symbolkort",
      "6 scheman, 30 uppgifter och 12 symbolkort är öppna från start; betala en gång för resten, ingen prenumeration", "Fungerar utan nät, i ljust och mörkt läge och med stor text; inget konto, inga annonser", "Familjedelning: ni delar köpet i familjen"],
  note="Appen övar på att läsa styrkretsens logik vid skrivbordet och ger ingen behörighet att arbeta på elanläggningar.", btn="Hämta i App Store", sup="Support", priv="Integritet"),
 "nb": dict(lab="Norsk", name="Vilokontakt – koblingsskjema", tag="Koblingsskjema for elektrikere",
  intro="Du får et strømløpsskjema og en tom tidsstripe: når trekker reléet K1 inn? Når lyser lampen? Teip stripen, kjør skjemaet og se hvor gjetningen din avviker. Der stripene skiller lag, lyser kontakten som er ansvarlig, og én setning forklarer hva den gjør.",
  li=["Holdekrets, venstre-/høyregang, tidsreléer, stjerne-trekant, nivåvakt, trappelys og nødstopp", "Arbeidskontakt og hvilekontakt, og numrene 13–14, 21–22, 15–16 og 15–18",
      "Feilsøking på papiret: forventet og faktisk stripe side om side, og du peker på kontakten som ikke gjør jobben", "90 skjemaer med fem oppgaver hver (450 oppgaver) og 120 symbolkort",
      "6 skjemaer, 30 oppgaver og 12 symbolkort er åpne fra start; betal én gang for resten, ingen abonnement", "Fungerer uten nett, i lys og mørk modus og med stor tekst; ingen konto, ingen reklame", "Familiedeling: dere deler kjøpet i familien"],
  note="Appen øver på å lese styrestrømmens logikk ved skrivebordet og gir ingen rett til å arbeide på elektriske anlegg.", btn="Hent i App Store", sup="Support", priv="Personvern"),
 "da": dict(lab="Dansk", name="Vilokontakt – eldiagram", tag="El-diagrammer for elektrikere",
  intro="Du får et strømløbsdiagram og en tom tidsstribe: hvornår trækker relæet K1? Hvornår lyser lampen? Tape striben, kør diagrammet og se, hvor dit gæt afviger. Hvor striberne er forskellige, lyser den ansvarlige kontakt, og én sætning fortæller, hvad den gør.",
  li=["Selvhold, frem og tilbage, tidsrelæer, stjerne-trekant, niveauvagt, trappekobling og nødstop", "Sluttekontakt og brydekontakt og numrene 13–14, 21–22, 15–16 og 15–18",
      "Fejlfinding på papiret: forventet og faktisk stribe side om side, og du peger på kontakten, der ikke gør sit", "90 diagrammer med fem opgaver hver (450 opgaver) og 120 symbolkort",
      "6 diagrammer, 30 opgaver og 12 symbolkort er åbne fra start; betal én gang for resten, intet abonnement", "Virker uden net, i lyst og mørkt udseende og med stor tekst; ingen konto, ingen reklamer", "Familiedeling: I deler købet i familien"],
  note="Appen øver i at læse styrestrømmens logik ved skrivebordet og giver ingen autorisation til at arbejde på elinstallationer.", btn="Hent i App Store", sup="Support", priv="Privatliv"),
}
nav = "".join(f"<a href='#{l}'>{t['lab']}</a>" for l, t in L.items())
secs = []
for l, t in L.items():
    n = html.escape(t["name"])
    shots = "".join(f"<img src='{l}-{i}.jpg' alt='{n} {i}' loading='lazy'>" for i in (1, 2, 3))
    secs.append(f"<section id='{l}' lang='{l}'><h1>{n}</h1><p><strong>{html.escape(t['tag'])}</strong></p><p>{html.escape(t['intro'])}</p><div class='shots'>{shots}</div>"
                f"<ul>{''.join('<li>' + html.escape(x) + '</li>' for x in t['li'])}</ul><p>{html.escape(t['note'])}</p>"
                f"<a class='btn' href='https://apps.apple.com/app/id{APP_ID}?pt=322891&amp;ct=landing'>{t['btn']}</a>"
                f"<p><a href='../support/'>{t['sup']}</a> · <a href='../'>{t['priv']}</a></p></section>")
desc = html.escape(L["sv"]["intro"][:155].rsplit(" ", 1)[0], quote=True)
out = (f"<!doctype html><html lang='sv'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{html.escape(L['sv']['name'])}</title>"
       f"<meta name='description' content='{desc}'><meta name='apple-itunes-app' content='app-id={APP_ID}'><style>{CSS}</style></head><body><nav>{nav}</nav>{''.join(secs)}</body></html>")
open("elschema-nordic/app/index.html", "w", encoding="utf-8", newline="\n").write(out)
print("ok elschema-nordic/app")
