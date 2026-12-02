"""8.1 : vraie appli hors écran avec DEUX écrans virtuels (Linux) : le labo sur 2 écrans puis changement de mode ne doit
détruire aucun panneau (crash.log de Clément 27/11/2026 : « Internal C++ object already deleted » en boucle), et le
bouton « 🧪 Simuler » lance bien tinySA démo + SDR démo. Sauté sous Windows (pas de plateforme offscreen à 2 écrans)."""
import os, sys, json, tempfile, importlib.util, traceback, time
if sys.platform == "win32":
    print("sauté sous Windows\nÉCHECS: 0")
    sys.exit(0)
tmp = tempfile.mkdtemp(prefix="tsm_ecrans_")
cfgf = os.path.join(tmp, "ecrans.json")
json.dump({"synchronousWindowSystemEvents": False, "windowFrameMargins": False, "screens": [
    {"name": "S1", "x": 0, "y": 0, "width": 1920, "height": 1080, "logicalDpi": 96, "logicalBaseDpi": 96, "dpr": 1},
    {"name": "S2", "x": 1920, "y": 0, "width": 1920, "height": 1080, "logicalDpi": 96, "logicalBaseDpi": 96, "dpr": 1}]},
    open(cfgf, "w"))
os.environ["QT_QPA_PLATFORM"] = "offscreen:configfile=" + cfgf
os.environ["APPDATA"] = tmp
os.environ["TSM_NO_BROWSER"] = "1"
import faulthandler, threading  # noqa: E401,E402


def _stuck():
    """CI : test bloqué -> dire OÙ (pile de chaque fil) et sortir, au lieu d'attendre la limite de 15 min."""
    import traceback as _tb
    main_ = sys._current_frames().get(threading.main_thread().ident)
    where = " > ".join(f"{os.path.basename(f.filename)}:{f.lineno} {f.name}" for f in _tb.extract_stack(main_)[-7:]) \
        if main_ is not None else "?"
    print("Error: test_ecrans bloqué depuis 240 s dans : " + where, flush=True)
    faulthandler.dump_traceback(all_threads=True)
    sys.stdout.flush()
    os._exit(1)


_wd = threading.Timer(240, _stuck)
_wd.daemon = True
_wd.start()
errs = []
sys.excepthook = lambda t, v, tb: errs.append("".join(traceback.format_exception(t, v, tb)))
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
spec = importlib.util.spec_from_file_location("tsm", os.path.join(ROOT, "tinysa_monitor.py"))
m = importlib.util.module_from_spec(spec)
sys.modules["tsm"] = m
spec.loader.exec_module(m)
from PySide6 import QtWidgets, QtCore  # noqa: E402
import shiboken6  # noqa: E402
app = QtWidgets.QApplication(sys.argv)
m.install_gc_main_thread(app)
problems = []
m.ProblemDialog.exec = lambda self, *a: problems.append(self.windowTitle()) or 0   # jamais de fenêtre bloquante
win = m.MainWindow()
win.set_sdr_ui(True, quiet=True)                 # 8.2.1 : une config neuve cache les outils SDR ; les tests les veulent
win.show()
fails = 0


def wait(ms):
    lp = QtCore.QEventLoop()
    QtCore.QTimer.singleShot(ms, lp.quit)
    lp.exec()


def check(label, cond, extra=""):
    global fails
    fails += not cond
    print(("OK  " if cond else "FAIL"), label, "" if cond else extra, flush=True)
    sys.stdout.flush()


def dead():
    return [k for k, w in win._sdrlab.panels.items() if not shiboken6.isValid(w)]


wait(800)
check("deux écrans vus", len(QtWidgets.QApplication.screens()) == 2)
win.open_sdr_lab(0)
wait(300)
for seq in (("dual", "mode:tiny"), ("dual", "close"), ("dual", "grid", "mode:sdr"), ("dual", "off", "dual", "tabs"),
            ("dual", "mode:both", "dual", "viewoff")):
    for st in seq:
        if st in ("dual", "grid", "tabs"):
            win.lab_view(True, st)
        elif st == "viewoff":
            win.lab_view(False)
        elif st.startswith("mode:"):
            getattr(win, "rf_mode_" + st[5:])()
        elif st == "close":
            for h in list(win.screen_hosts.values()):
                h.close()
        elif st == "off":
            win.screens_off()
        wait(500)
    check("labo sur 2 écrans : " + " → ".join(seq) + " : aucun panneau détruit", not dead() and not errs,
          f"{dead()} {errs[:1]}")
check("labo : 2ᵉ fenêtre d'écran refermée à la fin", not win.screen_hosts or win.lab_view_on)

# ---- focus, graphe masqué, rien ne bouge en direct (retours de Clément 27/11)
lab = win.open_sdr_lab("cmp")
wait(400)
ps_ = [q for q in lab.panels["cmp"].findChildren(m.pg.PlotWidget) if not q.isHidden()]
g0_ = [q.size().toTuple() for q in ps_]
lab.plot_focus(lab.p_eq)
wait(300)
big_ = lab.p_eq.size().toTuple()
lab.plot_focus(lab.p_eq)
wait(300)
check("focus : le graphe s'agrandit, puis chacun reprend SA place", big_[0] > g0_[ps_.index(lab.p_eq)][0]
      and [q.size().toTuple() for q in ps_] == g0_, f"{g0_} {big_} {[q.size().toTuple() for q in ps_]}")
lab.plot_hide(lab.p_ph)
wait(200)
rb_ = lab.restore_btns["cmp"]
check("graphe masqué : bouton « ↺ 1 graphe(s) masqué(s) » visible dans son panneau", not rb_.isHidden() and "1" in rb_.text(),
      rb_.text())
rb_.click()
wait(300)
check("… et un clic le remet", not lab.p_ph.isHidden() and rb_.isHidden() and not win.sdr_cfg.get("lab_hidden")
      and [q.size().toTuple() for q in ps_] == g0_)
win.screens_off()
win.lab_view(False)
win.simulate(True)
wait(4000)
e = win.sdr_eng
check("🧪 Simuler : tinySA démo + SDR démo, surveillance lancée, mode combiné", win.simulating() and win.is_running()
      and e.running() and win.rf_mode == "both", f"sim={win.simulating()} run={win.is_running()} sdr={e.running()} "
      f"mode={win.rf_mode}")
check("🧪 Simuler : marqué simulé", win.simulated())
e_ = win.sdr_eng
wait(1500)
if e_.audio is not None:
    e_.side.clear()
    time.sleep(1.5)                     # l'interface est bloquée 1,5 s (labo, graphes, 2ᵉ écran…)
    got_ = sum(len(b_) for b_ in list(e_.side)) / (m.LISTEN_RATE * 4.0)
    check("son du SDR : continue d'arriver à la carte son pendant que l'interface est bloquée (vidéo de Clément)",
          got_ >= 1.0, f"{got_:.2f} s de son en 1,5 s")
else:
    check("son du SDR : fil du son démarré", False, "pas de AudioPump")
_lv0 = win.ui_level
win.set_level("expert")
rxd_ = [d_ for d_ in win.docks if d_.objectName() == "dock_sdr_rx"][0]
win.resizeDocks([rxd_], [260], QtCore.Qt.Orientation.Vertical)
win.resizeDocks([rxd_], [420], QtCore.Qt.Orientation.Horizontal)
wait(1200)
sc_ = rxd_.widget()
hs_ = []
long_ = "charge 65 % · saturation 0.0 % · spectre 7 · démod 24 · reste 0 ms/50 (mix 0 · filtre 8 · FM) " * 3
for i_ in range(10):                     # texte d'état qui s'allonge / raccourcit à chaque image (vidéo de Clément)
    sc_.panel.stats.setText(long_ if i_ % 2 else "charge 61 %")
    sc_.panel.row_pil.setVisible(bool(i_ % 3 == 1))
    wait(350)
    hs_.append((sc_.horizontalScrollBar().isVisible(), sc_.verticalScrollBar().value(), sc_.widget().height()))
check("Récepteur : un texte qui s'allonge ne fait plus apparaître de barre horizontale ni sauter le panneau",
      not any(h_[0] for h_ in hs_) and len({h_[1] for h_ in hs_}) == 1
      and all(b_[2] >= a_[2] for a_, b_ in zip(hs_, hs_[1:])), str(hs_))
win.set_level(_lv0)
win.home.refresh(win.home_info())
check("🧪 Simuler : le bouton de l'accueil suit", win.home.sim_btn.isChecked())
win.simulate(False)
wait(2500)
win.lab_view(True, "grid")
wait(500)
win.simulate(True)
wait(2500)
check("🧪 Simuler depuis l'affichage Labo : le labo reste affiché", win.lab_view_on and lab._shown("chain"))
lab.live_frames = 0
lab.chain_live(True)
wait(7000)
check("labo : chaîne complète EN DIRECT sur le SDR démo (graphes mis à jour en continu, marqué simulé)",
      lab.live_frames >= 3 and lab.res_chain.get("real") and lab.badges["chain"].property("prov") == "sim"
      and len(lab.p_const.getPlotItem().listDataItems()) > 0, f"images={lab.live_frames} {lab.ch_res.text()[:120]}")
print("images en direct :", lab.live_frames, "en 7 s", flush=True)
check("8.2.1 : badge de validité de la chaîne en direct (signal reçu : sans référence ou incomplet)",
      lab.valids["chain"].isVisible() and lab.valids["chain"].property("valid") in ("ref", "partial"),
      str(lab.valids["chain"].property("valid")))
mb_ = getattr(lab.p_afft, "_tsm_more", None)
if mb_ is not None:
    mb_.menu().aboutToShow.emit()
check("8.2.1 : constellation au rapport 1:1 (un cercle reste rond)", lab.p_const.getPlotItem().vb.state["aspectLocked"])
check("8.2.1 : chaque panneau du labo défile s'il manque de place (Clément : « coupé, je peux pas descendre »)",
      all(isinstance(win.lab_docks[k_].widget(), m.LabScroll) for k_ in win.lab_docks)
      and lab.panels["chain"].minimumSizeHint().width() <= 960, str(lab.panels["chain"].minimumSizeHint().toTuple()))
bx_ = m.show_panel_help(win, "lab:chain")
check("8.2.1 : « ❓ C'est quoi ? » sur chaque panneau du labo, fiche complète", len(lab.help_btns) == 5
      and "Comment faire" in bx_.text() and all(b_.toolTip() for b_ in lab.help_btns.values()))
bx_.hide()
check("8.2.1 : « ❓ » dans le coin de chaque panneau SDR, résumé au survol",
      all(getattr(win.dock_widget(d_), "_tsm_help", None) is not None and win.dock_widget(d_)._tsm_help.toolTip()
          for d_ in win.all_sdr_docks()))
check("8.2.1 : bouton « ⋯ » dans le coin du graphe (agrandir, aide, exporter, détacher, masquer, graphes)",
      mb_ is not None and mb_.isVisible() and len([a_ for a_ in mb_.menu().actions() if a_.text()]) >= 6
      and mb_.x() > lab.p_afft.width() - 40, "" if mb_ is None else str([a_.text() for a_ in mb_.menu().actions()]))
geo_ = lambda: [q.geometry().getRect() for q in lab.panels["chain"].findChildren(m.pg.PlotWidget)]
g_, moved_ = geo_(), 0
for _i in range(8):
    wait(500)
    moved_ += geo_() != g_
    g_ = geo_()
check("en direct : les graphes ne bougent pas d'une image à l'autre", moved_ == 0, f"{moved_} déplacements sur 8")
if os.environ.get("CAPTURE"):
    lab.panels["chain"].grab().save(os.environ["CAPTURE"])
cv_ = lambda p: p.getPlotItem().listDataItems()
c0_ = list(cv_(lab.p_const)) + list(cv_(lab.p_afft))
wait(2500)
c1_ = list(cv_(lab.p_const)) + list(cv_(lab.p_afft))
check("en direct : courbes réutilisées d'une image à l'autre (pas recréées), FFT du son dessinée",
      c0_ and c0_ == c1_ and len(cv_(lab.p_afft)) >= 1, f"{len(c0_)} / {len(c1_)}")
for i_ in range(min(3, lab.lv_list.count())):
    lab.lv_list.item(i_).setCheckState(QtCore.Qt.CheckState.Checked)
lab._live_reset()
win.lab_docks["live"].show()
win.lab_docks["live"].raise_()
win.lab_docks["live"].widget().ensureWidgetVisible(lab.p_lfft)   # 8.2.1 : panneau qui défile -> graphe à l'écran
wait(3000)
n_items_ = len(cv_(lab.p_lfft))
wait(2500)
check("panneau En direct : FFT du son 20 Hz – 20 kHz (son reçu + chaque modèle), sans courbe en plus au fil du temps",
      n_items_ >= 2 and len(cv_(lab.p_lfft)) == n_items_ and len(cv_(lab.p_lph)) >= 1, f"{n_items_} {len(cv_(lab.p_lfft))}")
g_l = lab._grids["live"]
pos_ = lambda: {lab._plot_key(g_l.itemAt(i).widget()): g_l.getItemPosition(i)[:2] for i in range(g_l.count())}
dl_ = lab.open_graphs("live")
fk0_ = lab._plot_key(lab.p_lfft)                    # la FFT remonte en tête
dl_.lst.setCurrentRow(next(i for i in range(dl_.lst.count())
                           if dl_.lst.item(i).data(QtCore.Qt.ItemDataRole.UserRole) == fk0_))
for _ in range(dl_.lst.count()):
    dl_.move(-1)
dl_.cols.setValue(3)
next(dl_.lst.item(i) for i in range(dl_.lst.count()) if dl_.lst.item(i).data(QtCore.Qt.ItemDataRole.UserRole)
     == lab._plot_key(lab.p_lvl)).setCheckState(QtCore.Qt.CheckState.Unchecked)
wait(200)
pp_ = pos_()
fk_ = lab._plot_key(lab.p_lfft)
check("📊 Graphes : FFT placée en haut à gauche, 3 colonnes, graphe décoché masqué, retenu dans la config",
      pp_[fk_] == (0, 0) and win.sdr_cfg["lab_layout"]["live"]["cols"] == 3
      and lab._plot_key(lab.p_lvl) in win.sdr_cfg["lab_hidden"] and lab.p_lvl.isHidden(), str(pp_))
dl_.reset()
wait(200)
check("📊 Graphes : disposition d'origine retrouvée", pos_()[fk_] == (2, 0) and not lab.p_lvl.isHidden()
      and "live" not in (win.sdr_cfg.get("lab_layout") or {}), str(pos_()))
dl_.close()
lab.chain_live(False)
n_ = lab.live_frames
wait(1500)
check("labo : en direct arrêté = plus de mise à jour", lab.live_frames == n_)
win.simulate(False)
wait(2500)
check("🧪 Simuler encore : simulation coupée, surveillance arrêtée sans relance ni fenêtre d'erreur",
      not win.simulating() and not win.sdr_cfg.get("demo") and not win.is_running() and not problems, str(problems))
# 8.1 (Clément 30/11 : « pour juste repasser en monitoring, il faut enlever chaque fenêtre ») : un clic range tout le labo
win.space_btns["lab"].click()
wait(800)
win.panel_window(win.lab_docks["live"], True)
lab.plot_detach(lab.p_afft)
wait(300)
n_top_ = lambda: [w_ for w_ in QtWidgets.QApplication.topLevelWidgets() if w_.isVisible() and w_ is not win
                  and not isinstance(w_, QtWidgets.QMenu)]
had_ = len(n_top_())
win.space_btns["tiny"].click()
wait(1000)
check("un clic sur « Surveillance » : labo rangé en entier (panneaux, vraie fenêtre, graphe détaché), surveillance affichée",
      had_ >= 2 and not n_top_() and not any(d_.isVisible() for d_ in win.lab_docks.values())
      and win.dock_spec.isVisible() and win.space_now() == "tiny" and win.space_btns["tiny"].isChecked(),
      f"{had_} fenêtres avant, {[w_.windowTitle() for w_ in n_top_()]} après")
win.space_btns["lab"].click()
wait(800)
check("un clic sur « Labo » : le labo revient", win.lab_view_on and win.space_btns["lab"].isChecked() and lab._shown("chain"))
win.space_btns["tiny"].click()
wait(800)
# 8.1 (Clément : « affecter le générateur à un IEM stéréo ») : IEM stéréo simulé, son à gauche seulement -> le labo
# voit la séparation des voies
win._append_watch("IEM test", 606.5)
wi_ = win.watch[-1]
kk_ = str(int(round(wi_["freq"] * 1000)))
win.sdr_cfg["demo_kind"] = {kk_: "stereo"}
win.sdr_cfg.setdefault("demo_snd", {})[kk_] = dict(src="tone", f=1000.0, chan="l")
win.simulate(True)
wait(2500)
win.sdr_tune_mic(wi_)
wait(1500)
win.space_btns["lab"].click()
wait(1000)
win.lab_docks["live"].show()
win.lab_docks["live"].raise_()
win.lab_docks["live"].widget().ensureWidgetVisible(lab.p_lst)    # défile jusqu'au graphe stéréo (sinon : pas dessiné)
wait(6000)
st_txt = lab.lv_stereo.text()
check("IEM stéréo simulé : écouté en stéréo, son à gauche seulement -> séparation mesurée dans le labo",
      win.mic_demod(wi_)[0] == "iem" and "pilote 19 kHz" in st_txt and "séparation" in st_txt
      and len(lab.p_lst.getPlotItem().listDataItems()) == 2,
      f"{win.mic_demod(wi_)} {len(lab.p_lst.getPlotItem().listDataItems())} {st_txt[:160]}")
check("IEM stéréo : le Récepteur dit « stéréo : pilote 19 kHz reçu »", (win.sdr_eng.pil_v or ("",))[0] == "stereo",
      str(win.sdr_eng.pil_v))
win.simulate(False)
wait(2500)
win.space_btns["tiny"].click()
wait(800)
# 8.1 (Clément : « je suis en gauche puis droite et je ne l'ai pas à la démodulation ») : le type se règle depuis
# « Son de ce micro… », et des voies autres que G + D font passer un micro mono en IEM / FM stéréo
win._append_watch("MIC mono", 607.25)
wm_ = win.watch[-1]
wm_["demod"] = "senn_ana" if m.demod_preset("senn_ana") else next(k_ for k_, *_r in m.DEMOD_PRESETS if k_ != "iem")
dp_ = m.AudioPickDialog(win, dict(src="tone", f=1000.0), mic=wm_)
k0_ = dp_.kind()
dp_.chan.setCurrentIndex(dp_.chan.findData("alt"))
win.demo_sound(wm_, dp_.spec())
win.set_demo_kind(wm_, dp_.kind())
dp_.close()
check("« Son de ce micro… » : le type de signal y est, « Gauche puis droite » passe le micro en IEM / FM stéréo, "
      "l'écoute repasse en stéréo", k0_ == "auto" and dp_.kind() == "stereo" and win.demo_kind(wm_) == "stereo"
      and win.mic_demod(wm_)[0] == "iem" and any(s_["kind"] == "fm_st" for s_ in m.demo_sdr_plan(win.demo_mics())),
      f"{k0_} {dp_.kind()} {win.mic_demod(wm_)}")
# 8.1 : démarrage précédent planté en rouvrant les autres écrans (crash.log de Clément 27/11) -> pas de 2ᵉ essai
mk_ = m.CFG_PATH.parent / "ecrans_en_cours.txt"
win.screens_cfg = {"on": True, "plan": {"dock_sdr_rx": 1, "dock_sdr_spec": 1}, "full": False, "hosts": {}}
mk_.parent.mkdir(parents=True, exist_ok=True); mk_.write_text("x")
win.screens_restore(); wait(200)
check("témoin de plantage : les autres écrans ne sont pas rouverts, témoin effacé, plan coupé",
      not win.screen_hosts and not mk_.exists() and not win.screens_cfg.get("on"))
win.screens_cfg = {"on": True, "plan": {"dock_sdr_rx": 1, "dock_sdr_spec": 1}, "full": False, "hosts": {}}
win.screens_restore(); wait(300)
check("sans témoin : les écrans sont rouverts et le témoin retiré à la fin", bool(win.screen_hosts) and not mk_.exists())
win.screens_off(); wait(200)
# 8.2.1 : menus rangés, TNT dans la barre, en direct du labo explicite, lissage
win.mode_btn.menu().aboutToShow.emit()
_ts = [a.text() for a in win.mode_btn.menu().actions() if a.isSeparator() and a.text()]
check("menu 📡 SDR rangé en rubriques", len(_ts) >= 4 and "SDR" in win.mode_btn.text(), str(_ts))
check("bouton TNT dans la barre du haut", win.tnt_btn.isVisible() and "TNT" in win.tnt_btn.text())
check("Fenêtres : panneaux SDR et labo dans leur sous-menu", all(d.toggleViewAction() in win.win_family_menu("lab").actions()
      for d in win.lab_docks.values()))
win.lab_view(True, "tabs"); wait(300)
win.lab_docks["live"].raise_(); wait(400)
win._sdrlab._tick(); wait(100)
check("labo : bandeau « en direct » (état affiché, accueil masqué)", bool(win._sdrlab.lv_live.text())
      and not win.home_bar.isVisible(), win._sdrlab.lv_live.text()[:80])
_p = win._sdrlab.p_lfft
win._sdrlab.plot_filter(_p, "7", "10")
check("lissage d'un graphe du labo retenu", win.sdr_cfg.get("lab_filters", {}).get(_p._tsm_title) == ["7", "10"])
win._sdrlab.plot_filter(_p, "0", "0")
check("lissage retiré = rien gardé", _p._tsm_title not in (win.sdr_cfg.get("lab_filters") or {}))
# 8.2.1 : couper le son / arrêter le SDR de partout
_e = win.sdr_eng
if not _e.running():
    win.set_sdr_demo(True); _e.start(); wait(1500)
win._sdrlab._tick(); wait(100)
check("SDR en marche : 🔇 et ■ visibles dans la barre du haut et le labo", win.sdr_mute_btn.isVisible()
      and win.sdr_stop_btn.isVisible() and win._sdrlab.lv_stop.isVisible(),
      f"{win.sdr_running_any()} {win.sdr_mute_btn.isVisible()} {win.sdr_stop_btn.isVisible()} {win._sdrlab.lv_stop.isVisible()}")
_vol0 = _e.vol
win.sdr_set_mute(True)
check("🔇 son coupé partout, volume choisi gardé", _e._listen("a") is None or (_e._listen("a")["volume"] == 0.0
      and _e.vol == _vol0))
win.sdr_set_mute(False)
check("🔊 son remis", _e._listen("a") is None or _e._listen("a")["volume"] == float(_vol0))
win.sdr_stop_all(); wait(600); win._update_sdr_ctl()
check("■ SDR arrêté : plus aucun poste, boutons cachés", not win.sdr_running_any() and not win.sdr_mute_btn.isVisible())
win.lab_view(True, "tabs"); wait(200)
win.go_space("tiny"); wait(300)
check("Labo -> Surveillance (barre d'espaces) : l'accueil revient", win.home_bar.isVisible() == bool(getattr(win, "home_on", True)))
win.lab_view(False); wait(200)
check("hors du labo : l'accueil revient", win.home_bar.isVisible() == bool(getattr(win, "home_on", True)))
# 8.2.1 : premier contact
win.set_sdr_ui(False); wait(300)
check("sans SDR : SDR · Combiné · Labo et « SDR ▾ » cachés, mode tinySA", not win.space_btns["sdr"].isVisible()
      and not win.mode_btn.isVisible() and win.rf_mode == "tiny")
win.lab_view(True, "tabs"); wait(300)
check("ouvrir le labo réaffiche les outils SDR", win.mode_btn.isVisible() and win.sdr_cfg.get("ui") is True)
win.lab_view(False); wait(200)
_w0 = list(win.watch)
win.watch = []
win.empty_hint.refresh()
check("liste vide : les gros boutons pour la remplir", win.empty_hint.isVisible())
win.watch = _w0
win.empty_hint.refresh()
check("liste remplie : les gros boutons disparaissent", not win.empty_hint.isVisible() or not win.watch)
# 8.2.1 : 🎓 aide à la lecture + ❓ des panneaux de base
import numpy as _np
_F = _np.arange(470.0, 520.0, 0.025); _L = -105 + _np.random.default_rng(1).normal(0, 1, len(_F))
for _f, _lv in ((500.0, -40.0), (502.0, -42.0), (498.0, -70.0)):
    _L[_np.argmin(abs(_F - _f))] = _lv
win.go_space("tiny"); wait(300)
win._last_xy = (_F, _L)
win.set_guide(True); wait(100)
check("🎓 aide à la lecture : zones + étiquettes + intermod probable dessinées", win._rguide is not None
      and len(win._rguide["ims"]) == 1 and len(win._guide_zitems) >= 6 and len(win._guide_lbls) >= 3)
win.set_guide(False); wait(100)
check("🎓 éteinte : plus rien sur le spectre", not win._guide_zitems and not win._guide_lbls)
check("❓ dans le coin des panneaux de base", all(getattr(d.widget(), "_tsm_help", None) is not None
      for d in (win.dock_spec, win.dock_wf, win.dock_freq, win.dock_alarm, win.dock_log, win.dock_wall)))
# 8.2.1 : suite du test « débutant »
_wz = m.ShowWizard(win)
check("assistant : 6 étapes dont « Brancher le tinySA »", _wz.lst.count() == 6 and "tinySA" in _wz.lst.item(1).text())
_wz.close()
check("tutos SDR et labo : des étapes", len(m.tour_steps(win, "sdr")) == 5 and len(m.tour_steps(win, "labo")) == 5)
_al = m.AlertsDialog(win)
_al.service.setCurrentIndex(_al.service.findData("ntfy")); wait(50)
_h1 = _al._nf.isRowVisible(_al.tg_token)
_al.service.setCurrentIndex(_al.service.findData("telegram")); wait(50)
check("alertes : seulement les champs du service choisi", not _h1 and _al._nf.isRowVisible(_al.tg_token)
      and not _al._nf.isRowVisible(_al.topic))
_al.close()
_np = m.NetProfilesDialog(win)
check("adresses réseau : bouton « Trouver mon Pi »", _np.find_btn.isEnabled())
_np.close()
check("colonnes secondaires cachées d'office", win.watch_table.isColumnHidden(m.C_OCC) and not win.watch_table.isColumnHidden(m.C_SIG))
check("aucune exception", not errs, errs[:1])
win._closing = True
try:
    win.close()
except Exception:  # noqa: BLE001
    pass
_wd.cancel()
print("ÉCHECS:", fails)
os._exit(1 if fails else 0)
