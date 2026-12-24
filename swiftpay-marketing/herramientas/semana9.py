"""Semana 9 (4-8 ene 2027): SwiftMart Restaurante cocina (carrusel 3), SwiftGo cuotas (reel 6 escenas), SwiftRent clientes (imagen)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from lib import *

I["clock"] = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
I["list"] = '<svg viewBox="0 0 24 24"><path d="M9 6h11M9 12h11M9 18h11"/><path d="m3 6 1.5 1.5L7 5M3 12l1.5 1.5L7 11M3 18l1.5 1.5L7 17"/></svg>'
I["lock"] = '<svg viewBox="0 0 24 24"><rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3M12 14v3"/></svg>'
I["users"] = '<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.6 3-6 7-6s7 2.4 7 6"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14c2.8 0 5 1.8 5 4.5"/></svg>'
I["bell"] = '<svg viewBox="0 0 24 24"><path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/></svg>'
I["percent"] = '<svg viewBox="0 0 24 24"><path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/></svg>'
I["link"] = '<svg viewBox="0 0 24 24"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>'
I["key"] = '<svg viewBox="0 0 24 24"><circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3M15 8l2 2"/></svg>'
I["card"] = '<svg viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/></svg>'
I["user"] = '<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.5 3.5-7 8-7s8 2.5 8 7"/></svg>'

def chip(t, fs=28):
    return f'<div style="background:#e8f1fe;color:#0b2d6b;font-weight:700;border-radius:999px;padding:12px 24px;font-size:{fs}px">{t}</div>'

P = {}

# ---------- Lunes 4: SwiftMart Restaurante, cocina, carrusel (3) ----------
P["2027-01-04_cocina_1.png"] = (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}
 <div class="label" style="font-size:54px;margin-top:6px">¿Pedidos que se<br>pierden en cocina?</div>
 <div class="box" style="font-size:36px">Tu cocina en orden con <b>SwiftMart</b></div></div>
<div class="col" style="top:540px;gap:20px">
 {card("chef","Comandas por tiempos","Entrada, plato fuerte y postre",38,27)}
 {card("list","Pantalla de cocina","Cada orden con su estado",38,27)}
 {card("clock","Alertas de demora","Para que ningún plato se quede atrás",38,27)}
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

estados = '<div style="display:flex;flex-wrap:wrap;gap:14px;justify-content:center">' + "".join(
    f'<div class="pill" style="font-size:30px;font-weight:700;color:#0b2d6b;padding:14px 28px">{t}</div>'
    for t in ["Pendiente", "En preparación", "Lista", "Entregada"]) + "</div>"
P["2027-01-04_cocina_2.png"] = lam3(2, "list", "Pantalla de cocina",
    "Las órdenes llegan por tiempos (entrada, plato fuerte, postre), con impresión de comandas. "
    "En la pantalla de cocina cada una avanza de estado, y hay alertas de demora.",
    estados, top=340)
P["2027-01-04_cocina_3.png"] = lam3(3, "lock", "Cuentas claras",
    "Modificadores como «término de la carne», «sin cebolla» o «queso extra»: los extras con precio se suman solos.<br><br>"
    "Las anulaciones se hacen con motivo y PIN de supervisor.",
    f'<div class="yel" style="font-size:36px">30 días gratis · sin tarjeta</div>{wa_box()}', top=290)

# ---------- Miércoles 6: SwiftGo, cuotas, reel (6 escenas acumulativas 1080x1920) ----------
reel_cards = [
    card("users", "Colegios, gimnasios y condominios", "Mensualidades, membresías y cuotas", 40, 29),
    card("bell", "Recordatorios automáticos", "Antes y después del vencimiento", 42, 29),
    card("percent", "Mora calculada sola", "Por porcentaje o monto fijo, con días de gracia", 42, 29),
    card("link", "Tu cliente paga en un clic", "Sin usuario ni contraseña, en tu portal con tu marca", 42, 29),
]
def reel_scene(k):
    cards = "".join(reel_cards[:min(k, 4)])
    cta = (f'<div class="box" style="font-size:36px">Planes desde <b>USD 8</b> al mes<br>'
           f'<span style="font-size:28px">Cobro automático a tarjeta desde el plan Profesional</span></div>'
           f'<div class="yel" style="font-size:38px">Afíliate en swiftpay.one</div>{wa_box(38)}') if k >= 5 else ""
    return (1080, 1920, page(1080, 1920, None, f"""
<div class="col" style="top:130px">{logo_pill(62)}
 <div class="label" style="font-size:58px;margin-top:10px">¿Cobras cuotas<br>cada mes?</div>
 <div class="box" style="font-size:38px">Cobra sin perseguir con <b>SwiftGo</b></div></div>
<div class="col" style="top:660px;gap:26px">{cards}</div>
<div class="col" style="bottom:100px;gap:22px">{cta}</div>""", shade=False))
for k in range(6):
    P[f"_reel_{k}.png"] = reel_scene(k)

# ---------- Viernes 8: SwiftRent, imagen ----------
P["2027-01-08_swiftrent.png"] = (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}
 <div class="label" style="font-size:52px;margin-top:6px">Tus clientes reservan<br>y pagan en la app</div>
 <div class="box" style="font-size:36px"><b>SwiftRent:</b> US$3 por usuario al mes</div></div>
<div class="col" style="top:520px;gap:18px">
 {card("user","App para tu personal","Renta, cobra y controla tu negocio de alquiler",36,26)}
 {card("card","App para tus clientes","Reservan y pagan con tarjeta, procesado por SwiftPay",36,26)}
 {card("key","Una sola cuenta","La misma para todas las empresas de alquiler afiliadas",36,26)}
</div>
<div class="col" style="bottom:56px"><div class="yel" style="font-size:36px">30 días gratis · sin tarjeta</div>{wa_box(32)}</div>""", shade=False))

render(P, sys.argv[1])
print("\n".join(P))
