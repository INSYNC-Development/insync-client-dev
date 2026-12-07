"""E-Mail-Signaturen CuP Advisory (Design wie Signatur Johannes, Imam 27.08.2026),
als HTML-Tabelle statt SVG, damit Outlook, Apple Mail und Gmail sie darstellen.
Bilder per jsDelivr aus insync-client-dev (clients/cup-advisory/email-signatur/)."""
import html, sys
CDN = sys.argv[1] if len(sys.argv) > 1 else "."
FONT = "'IBM Plex Sans',Arial,Helvetica,sans-serif"
BG = "#0A3637"; MUTED = "#8FB3A8"; LINE = "#24504F"; WHITE = "#FFFFFF"
ZENTRALE = ("03841 243 91 75", "+4938412439175")
PEOPLE = [
  dict(slug="astrid-hueckelkamp", name="Astrid Hückelkamp", title="Gründerin CuP Advisory",
       rows=[("E-Mail", "a.hueckelkamp@cupadvisory.de", "mailto:a.hueckelkamp@cupadvisory.de"), ("Telefon", *ZENTRALE)]),
  dict(slug="johannes-reinders", name="Johannes Reinders", title="COO CuP Advisory",
       rows=[("E-Mail", "j.reinders@cupadvisory.de", "mailto:j.reinders@cupadvisory.de"), ("Mobil", "0160 72 72 600", "+491607272600")]),
  dict(slug="dominique-von-viebahn", name="Dominique von Viebahn", title="Inside Growth &amp; Marketing Expert",
       rows=[("E-Mail", "[E-MAIL DOMINIQUE]", None), ("Telefon", *ZENTRALE)]),
  dict(slug="susanne-von-hugo", name="Susanne von Hugo", title="Creative Coordinator",
       rows=[("E-Mail", "s.vonhugo@cupadvisory.de", "mailto:s.vonhugo@cupadvisory.de"), ("Telefon", *ZENTRALE)]),
]
FIRMA = ["CuP Advisory Astrid Hückelkamp e.K.", "Gerberstraße 30, 23966 Wismar", "Registergericht: Amtsgericht Schwerin, HRA 4886", "USt-IdNr.: DE362091611"]
HINWEIS = ("Diese E-Mail enthält vertrauliche und/oder rechtlich geschützte Informationen. Wenn Sie nicht der richtige Adressat sind "
           "oder diese E-Mail irrtümlich erhalten haben, informieren Sie bitte sofort den Absender und vernichten Sie diese Mail. "
           "Das unerlaubte Kopieren sowie die unbefugte Weitergabe dieser Mail ist nicht gestattet.")

def link(text, href):
    if not href: return text
    if href.startswith("+"): href = "tel:" + href
    return f'<a href="{href}" style="color:{WHITE};text-decoration:none;">{text}</a>'

def sig(p):
    rows = "".join(
        f'<tr><td style="padding:0 16px 6px 0;font-family:{FONT};font-size:13px;line-height:18px;color:{MUTED};white-space:nowrap;vertical-align:top;">{l}</td>'
        f'<td style="padding:0 0 6px 0;font-family:{FONT};font-size:13px;line-height:18px;color:{WHITE};vertical-align:top;">{link(v, h)}</td></tr>'
        for l, v, h in p["rows"] + [("Adresse", "Gerberstraße 30, 23966 Wismar", None)])
    firma = "<br>".join(html.escape(x) for x in FIRMA)
    return f'''<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="600" bgcolor="{BG}" style="width:600px;max-width:600px;background-color:{BG};border-collapse:separate;border-radius:12px;">
  <tr>
    <td style="padding:24px 0 20px 24px;vertical-align:top;width:96px;" width="96">
      <img src="{CDN}/portrait-{p["slug"]}.png" width="96" height="96" alt="{p["name"]}" style="display:block;width:96px;height:96px;border:0;border-radius:48px;">
    </td>
    <td style="padding:24px 24px 20px 20px;vertical-align:top;">
      <div style="font-family:{FONT};font-size:22px;line-height:28px;font-weight:bold;color:{WHITE};">{p["name"]}</div>
      <div style="font-family:{FONT};font-size:14px;line-height:20px;color:{MUTED};padding:2px 0 12px 0;">{p["title"]}</div>
      <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-top:1px solid {LINE};"><tr><td style="padding-top:12px;">
        <table role="presentation" cellpadding="0" cellspacing="0" border="0">{rows}</table>
      </td></tr></table>
    </td>
  </tr>
  <tr>
    <td colspan="2" style="padding:0 24px 22px 24px;">
      <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-top:1px solid {LINE};">
        <tr>
          <td style="padding:14px 12px 0 0;vertical-align:top;width:34px;" width="34"><img src="{CDN}/logo-mark.png" width="30" height="35" alt="CuP Advisory" style="display:block;width:30px;height:35px;border:0;"></td>
          <td style="padding:14px 20px 0 0;vertical-align:top;font-family:{FONT};font-size:11px;line-height:16px;color:{MUTED};width:250px;" width="250">{firma}</td>
          <td style="padding:14px 0 0 0;vertical-align:top;font-family:{FONT};font-size:10px;line-height:14px;color:{MUTED};"><span style="color:{WHITE};font-weight:bold;">Rechtlicher Hinweis</span><br>{HINWEIS}</td>
        </tr>
      </table>
    </td>
  </tr>
</table>'''

for p in PEOPLE:
    body = sig(p)
    doc = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>E-Mail-Signatur {p["name"]}, CuP Advisory</title></head>
<body style="margin:0;padding:24px;background:#ffffff;">
<!-- Signatur: im Browser öffnen, alles markieren (Cmd/Strg + A), kopieren und in die Signatur-Einstellungen einfügen. -->
{body}
</body></html>'''
    open(f"cup-email-signatur-{p['slug']}.html", "w").write(doc)
print("ok")
