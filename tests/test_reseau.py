"""Chemin réseau de bout en bout : faux tinySA (port série virtuel) → SerialRelay → TCP → classe TinySA.
Linux / macOS seulement (pty) ; sous Windows le test est sauté. Nécessite pyserial (vrai) et numpy.

    python tests/test_reseau.py
"""
import os
import sys
import threading
import socket
import time
import types

if not hasattr(os, "openpty"):
    print("pty indisponible (Windows) : test sauté\n\nÉCHECS: 0")
    sys.exit(0)

import numpy as np
import serial

fails = 0


def check(label, cond, extra=""):
    global fails
    fails += (not cond)
    print(("OK  " if cond else "FAIL"), label, "" if cond else extra, flush=True)


# --- on charge seulement ce qu'il faut du gros fichier (pas de Qt) : section PURE + TinySA + SerialRelay
SRC = __import__("_src").source()


def chunk(start, end):
    a = SRC.index(start)
    return SRC[a:SRC.index(end, a)]


ns = dict(__name__="tsm_net")
exec("import bisect, csv, io, itertools, math, os, re, select, socket, threading, time, unicodedata\n"
     "from collections import deque\nimport numpy as np\nimport serial\n", ns)
ns.update(MIN_PTS=51, HYST=3.0, RBW_LIST=[1, 3, 10, 30, 100], APP_NAME="t", TINYSA_VID=0, TINYSA_PID=0)
exec(chunk("# ===== PURE-BEGIN", "# ===== PURE-END"), ns)
exec(chunk("class TinySA:", "# ----"), ns)
exec(chunk("def pi_probe(", "class Notifier:"), ns)   # 8.2.1 : + 🔎 Trouver mon Pi
TinySA, SerialRelay = ns["TinySA"], ns["SerialRelay"]


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from faketinysa import open_fake  # noqa: E402

fake, slave_path = open_fake()

relay = SerialRelay(slave_path, tcp_port=0, host="127.0.0.1")
relay.start()
relay.ready.wait(3)
check("relais démarré", relay.is_alive() and relay.serial_ok and relay.tcp_port > 0, relay.error)

kind, url = ns["parse_device_addr"](f"127.0.0.1:{relay.tcp_port}")
check("adresse réseau → url socket://", kind == "net" and url == f"socket://127.0.0.1:{relay.tcp_port}", url)
# 8.2.1 : 🔎 Trouver mon Pi (le relais répond à « version » comme un tinySA ; un port fermé = rien)
_rep = ns["pi_probe"]("127.0.0.1", relay.tcp_port, timeout=1.0)
check("Trouver mon Pi : le relais répond comme un tinySA", _rep and "tinysa" in _rep.lower(), repr(_rep))
check("Trouver mon Pi : port fermé = rien", ns["pi_probe"]("127.0.0.1", 9, timeout=0.3) is None)
_fp = ns["find_pis"]([("127.0.0.1", relay.tcp_port), ("127.0.0.1", 9)])
check("Trouver mon Pi : seule l'adresse du relais est trouvée", len(_fp) == 1 and _fp[0]["tinysa"]
      and _fp[0]["addr"] == f"127.0.0.1:{relay.tcp_port}", str(_fp))
_pc = ns["pi_candidates"](["192.168.1.20", "8.8.8.8"])
check("Trouver mon Pi : noms habituels puis le /24 privé (sans ce PC, sans réseau public)",
      _pc[0][0] == "tinysa-sac.local" and ("192.168.1.20", 5025) not in _pc and ("192.168.1.42", 5025) in _pc
      and not any(h.startswith("8.8.8.") for h, _p in _pc) and len(_pc) == len(ns["PI_NAMES"]) + 253, str(len(_pc)))

t0 = time.time()
dev = TinySA(url)
check("connexion au tinySA via le réseau", True)
ver = dev.version()
check("version via le relais", ver == "tinySA4_v1.4-fake", repr(ver))
time.sleep(0.2)
check("le relais voit le client", relay.client == "127.0.0.1", str(relay.client))
fr, lv = dev.scan(470e6, 530e6, 301)
check("scan via le relais : 301 points", len(lv) == 301 and fr is not None and len(fr) == 301, str(len(lv)))
check("scan : porteuse à 500 MHz retrouvée", abs(fr[int(np.argmax(lv))] - 500e6) < 300e3 and lv.max() > -50)
check("🌐 compteur réseau : octets reçus / envoyés, délai de réponse", dev.rx_bytes > 5000 and dev.tx_bytes > 10
      and dev.rtt is not None and 0 <= dev.rtt < 2, f"rx={dev.rx_bytes} tx={dev.tx_bytes} rtt={dev.rtt}")
ok, msg = dev.try_cmd("rbw 100")
check("commande de réglage via le relais", ok, msg)
dt = time.time() - t0
check(f"rapide en local ({dt:.2f} s)", dt < 5)

# --- coupure réseau côté appli : un nouveau client remplace l'ancien
dev.ser.close()
dev2 = TinySA(url)
check("reconnexion après coupure", dev2.version() == "tinySA4_v1.4-fake")
time.sleep(0.2)
check("toujours un seul client", relay.client == "127.0.0.1")
# --- l'ancien client encore ouvert est remplacé par le nouveau
dev3 = TinySA(url)
check("un 2e client prend la main", dev3.version() == "tinySA4_v1.4-fake")
_e2 = ""
try:
    dev2.cmd("version", timeout=4)
except Exception as e:  # noqa: BLE001
    _e2 = str(e)
check("8.2.10 : l'ancien client sait qu'un autre appareil a pris le tinySA", "pris par un autre appareil" in _e2, _e2)
# 8.2.10 : 🔎 Trouver mon Pi / 🔌 Tester pendant la surveillance ne coupent plus rien
_rp = ns["pi_probe"]("127.0.0.1", relay.tcp_port, timeout=1)
check("sonde pendant la surveillance : « occupé », rien coupé", ns["relay_probe_parse"](_rp)["busy"] == "127.0.0.1"
      and dev3.version() == "tinySA4_v1.4-fake", repr(_rp))
_mute = socket.create_connection(("127.0.0.1", relay.tcp_port), timeout=2)
time.sleep(0.3)
check("connexion muette (ancien « Tester ») : la surveillance continue", dev3.version() == "tinySA4_v1.4-fake")
_mute.close()
dev2.close()
dev3.close()
check("compteurs de trafic", relay.rx > 1000 and relay.tx > 10, f"rx={relay.rx} tx={relay.tx}")

# --- liste d'adresses autorisées (audit 7.44) : 127.0.0.1 pas dedans -> connexion refusée
r3 = SerialRelay(slave_path, tcp_port=0, host="127.0.0.1", allow=["10.9.9.9"])
r3.start()
r3.ready.wait(3)
try:
    TinySA(f"socket://127.0.0.1:{r3.tcp_port}").version()
    _ok3 = False
except Exception:  # noqa: BLE001
    _ok3 = True
time.sleep(0.2)
check("relais Windows : adresse non autorisée refusée", _ok3 and r3.refused == "127.0.0.1", r3.refused)
r3.stop()
r3.join(4)

# --- port série introuvable : le relais reste vivant et réessaie
r2 = SerialRelay("/dev/inexistant_tinysa", tcp_port=0, host="127.0.0.1")
r2.start()
r2.ready.wait(3)
check("port USB absent : relais vivant, erreur affichée", r2.is_alive() and not r2.serial_ok and "inexistant" in r2.error,
      r2.error)
r2.stop()
r2.join(4)
check("arrêt du relais", not r2.is_alive())

# --- pas de relais : erreur claire et rapide
t0 = time.time()
try:
    TinySA("socket://127.0.0.1:1")
    check("adresse sans relais : erreur", False)
except Exception as e:  # noqa: BLE001
    check("adresse sans relais : erreur", True)
    check(f"… rapide ({time.time() - t0:.1f} s)", time.time() - t0 < 8)

relay.stop()
relay.join(4)
fake.stop = True
check("relais arrêté proprement", not relay.is_alive())
# --- délai de silence toléré (scan long en RBW auto = pas fin = RBW étroite)
import types
_d = types.SimpleNamespace(NET_IDLE_MIN=TinySA.NET_IDLE_MIN)
TinySA.expect_scan(_d, 450, None)
idle_old = _d.idle
TinySA.expect_scan(_d, 450, None, 7.5)              # 30 000 pts sur 470–694 MHz : pas ≈ 7,5 kHz
check("RBW auto, pas fin : délai allongé (plus de « muet » à tort)", _d.idle > idle_old * 3, f"{idle_old} → {_d.idle}")
TinySA.expect_scan(_d, 450, None, 500.0)            # pas large : RBW large, scan rapide
check("RBW auto, pas large : délai court", _d.idle < idle_old + 1, str(_d.idle))
TinySA.expect_scan(_d, 450, 30, 7.5)                # RBW imposée : c'est elle qui compte
check("RBW imposée : inchangé", abs(_d.idle - (TinySA.NET_IDLE_MIN + 450 * 0.1)) < 1e-6, str(_d.idle))
print("\nÉCHECS:", fails)
sys.exit(1 if fails else 0)
