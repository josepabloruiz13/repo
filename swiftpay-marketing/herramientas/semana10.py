"""Semana 10 (11-15 ene 2027): SwiftMart sin equipos caros (carrusel 3), SwiftPOS afiliación (reel 6 escenas), SwiftMove usuarios (imagen)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from lib import *

I["user"] = '<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.5 3.5-7 8-7s8 2.5 8 7"/></svg>'
I["users"] = '<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.6 3-6 7-6s7 2.4 7 6"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14c2.8 0 5 1.8 5 4.5"/></svg>'
I["printer"] = '<svg viewBox="0 0 24 24"><path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M6 14h12v7H6z"/></svg>'
I["book"] = '<svg viewBox="0 0 24 24"><path d="M4 4h6a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4z"/><path d="M20 4h-6a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h6z"/></svg>'
I["form"] = '<svg viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h4"/><path d="m14 16 1.5 1.5L18 15"/></svg>'
I["id"] = '<svg viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="2"/><circle cx="8" cy="12" r="2.5"/><path d="M13 10h5M13 14h4"/></svg>'
I["building"] = '<svg viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="1"/><path d="M8 7h2M14 7h2M8 11h2M14 11h2M8 15h2M14 15h2M10 21v-3h4v3"/></svg>'
I["clock"] = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
I["key"] = '<svg viewBox="0 0 24 24"><circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3M15 8l2 2"/></svg>'
I["bolt"] = '<svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>'

def chip(t, fs=30):
    return f'<div style="background:#e8f1fe;color:#0b2d6b;font-weight:700;border-radius:999px;padding:12px 26px;font-size:{fs}px">{t}</div>'

P = {}

# ---------- Lunes 11: SwiftMart, sin equipos caros, carrusel (3) ----------
P["2027-01-11_celular_1.png"] = (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}
 <div class="label" style="font-size:54px;margin-top:6px">Tu punto de venta,<br>en tu celular</div>
 <div class="box" style="font-size:36px">Sin equipos caros con <b>SwiftMart</b></div></div>
<div class="col" style="top:540px;gap:20px">
 {card("phone","Celular o tablet","Sin instalaciones, en App Store y Google Play",38,27)}
 {card("printer","Recibos con tu logo","Impresoras de recibos configurables",38,27)}
 {card("book","Guías de uso","Dentro del portal y de la app",38,27)}
</div>
<div class="col" style="bottom:66px"><div class="yel" style="font-size:34px">Desliza →</div></div>
<div class="num">1/3</div>""", shade=False))

def lam3(n, icon, title, sub, extra="", top=290):
    return (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}</div>
<div class="col" style="top:{top}px;gap:30px">
 <div class="card" style="flex-direction:column;align-items:flex-start;padding:50px;gap:28px">
  <div class="ico" style="width:150px;height:150px;border-radius:34px">{I[icon].replace('<svg','<svg style="width:90px;height:90px"')}</div>
  <div class="ct" style="font-size:58px">{title}</div>
  <div class="cs" style="font-size:34px;color:#2b3752;font-weight:500">{sub}</div>
 </div>{extra}</div>
<div class="num">{n}/3</div>""", shade=False))

P["2027-01-11_celular_2.png"] = lam3(2, "phone", "Sin equipos caros",
    "Vende, factura y controla tu negocio desde una sola app en tu celular o tablet, sin equipos caros ni instalaciones. "
    "Descárgala en App Store o Google Play.",
    '<div class="card" style="flex-wrap:wrap;justify-content:center;gap:14px;padding:26px 20px">'
    + chip("Comercio") + chip("Supermercado") + chip("Restaurante") + '</div>', top=290)
P["2027-01-11_celular_3.png"] = lam3(3, "printer", "Recibos con tu logo",
    "Configura tus impresoras de recibos con el logo de tu negocio.<br><br>"
    "Y si te surge una duda, tienes guías de uso dentro del portal y de la app.",
    f'<div class="yel" style="font-size:36px">30 días gratis · sin tarjeta</div>{wa_box()}', top=290)

# ---------- Miércoles 13: SwiftPOS, cómo afiliarte, reel (6 escenas acumulativas 1080x1920) ----------
reel_cards = [
    card("form", "Afíliate en línea, en 5 pasos", "Productos, datos personales, datos del comercio, datos bancarios y documentos", 40, 28),
    card("id", "Persona física", "Copia de la cédula, fotos del local y el formulario", 42, 28),
    card("building", "Persona jurídica", "Cédula de los representantes, personería actualizada y fotos del local", 42, 28),
    card("clock", "Aprobación en 5 días hábiles", "De lunes a viernes", 42, 28),
]
def reel_scene(k):
    cards = "".join(reel_cards[:min(k, 4)])
    cta = (f'<div class="box" style="font-size:34px"><b>US$10</b> al mes · <b>4,16 %</b> por transacción<br>'
           f'<span style="font-size:28px">US$0,50 por transferencia a cualquier banco. Sin más costos.</span></div>'
           f'<div class="yel" style="font-size:38px">Afíliate en swiftpay.one</div>{wa_box(38)}') if k >= 5 else ""
    return (1080, 1920, page(1080, 1920, None, f"""
<div class="col" style="top:130px">{logo_pill(62)}
 <div class="label" style="font-size:58px;margin-top:10px">¿Quieres cobrar con<br>tarjeta en tu local?</div>
 <div class="box" style="font-size:38px">Así te afilias a <b>SwiftPOS</b></div></div>
<div class="col" style="top:640px;gap:24px">{cards}</div>
<div class="col" style="bottom:100px;gap:22px">{cta}</div>""", shade=False))
for k in range(6):
    P[f"_reel_{k}.png"] = reel_scene(k)

# ---------- Viernes 15: SwiftMove, usuarios, imagen ----------
P["2027-01-15_swiftmove.png"] = (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}
 <div class="label" style="font-size:52px;margin-top:6px">Paga solo<br>por tu equipo</div>
 <div class="box" style="font-size:36px"><b>SwiftMove:</b> US$3 por usuario al mes</div></div>
<div class="col" style="top:520px;gap:18px">
 {card("key","Acceso propio","Cada usuario recibe el suyo",36,26)}
 {card("users","Agrega o quita usuarios","Cuando quieras, y cancela en cualquier momento",36,26)}
 {card("bolt","Se activa de inmediato","Al registrarte, sin esperar aprobación",36,26)}
</div>
<div class="col" style="bottom:56px"><div class="yel" style="font-size:36px">30 días gratis · sin tarjeta</div>{wa_box(32)}</div>""", shade=False))

render(P, sys.argv[1])
print("\n".join(P))
