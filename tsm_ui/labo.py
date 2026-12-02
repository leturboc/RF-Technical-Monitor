# Labo SDR (RF Compander Lab).
# Partie de l'interface de RF Technical Monitor (8.1 étape 3). PAS un module à importer : exécutée dans l'espace
# de noms de tinysa_monitor.py, dans l'ordre de tsm_ui.PARTS (voir tsm_ui/__init__.py). Les noms viennent de là.


# ---- 8.2 : 🧪 Labo SDR / RF Compander Lab (Clément : « j'adoooore l'idée du labo SDR en démo », « comparer les
# compandeurs des marques en live avec phase, EQ et tout ») — un moteur de mesure commun (tsm_core : CompChain,
# measure_*, comp_compare, xfer_spectrum, stair_fit), deux usages : simulé (reproductible) et observé (SDR réel).
LAB_COLORS = ("#64d2ff", "#ff9f0a", "#30d158", "#bf5af2", "#ff453a", "#ffd60a", "#5e5ce6", "#ff375f", "#66d4cf",
              "#ac8e68")


class _LegendFit(QtCore.QObject):
    """8.2 (Clément : « les courbes du labo sont écrasées, pas très lisibles ») : la légende se cache quand le graphe est
    petit (elle recouvrait les courbes) ; les noms restent dans la bulle du graphe."""

    def eventFilter(self, obj, ev):
        if ev.type() == QtCore.QEvent.Type.Resize:
            mb = getattr(obj, "_tsm_more", None)          # 8.2.1 : le « ⋯ » reste dans le coin en haut à droite
            if mb is not None:
                mb.move(max(0, obj.width() - mb.width() - 4), 3)
            hb = getattr(obj, "_tsm_hbtn", None)          # 8.2.1 : et le « ❓ » juste à sa gauche
            if hb is not None:
                hb.move(max(0, obj.width() - (mb.width() if mb is not None else 0) - hb.width() - 8), 3)
            big = obj.height() >= LEGEND_MIN_H and obj.width() >= LEGEND_MIN_W
            _leg_vis(obj)
            try:                                          # petit graphe : pas de « s » / « Hz » sous l'axe (une ligne de
                obj.getPlotItem().getAxis("bottom").showLabel(big)   # plus pour la courbe ; l'unité est dans la bulle)
            except Exception:  # noqa: BLE001
                pass
        return False


LEGEND_MIN_H, LEGEND_MIN_W = 230, 330


def _leg_vis(p):
    """Légende montrée seulement si le graphe est assez grand ET qu'elle a des entrées (sinon un carré vide)."""
    leg = getattr(p, "_tsm_leg", None)
    if leg is not None:
        leg.setVisible(p.height() >= LEGEND_MIN_H and p.width() >= LEGEND_MIN_W and bool(getattr(leg, "items", None)))


def show_panel_help(owner, key):
    """8.2.1 : la fiche « ❓ C'est quoi ? » d'un panneau (labo, SDR), non bloquante."""
    box = QtWidgets.QMessageBox(QtWidgets.QMessageBox.Icon.Information, TR("❓ C'est quoi ce panneau ?"),
                                panel_help_html(key, TR), QtWidgets.QMessageBox.StandardButton.Ok, owner)
    box.setTextFormat(Qt.TextFormat.RichText)
    box.setModal(False)
    box.setEscapeButton(QtWidgets.QMessageBox.StandardButton.Ok)
    man = box.addButton(TR("📖 Manuel"), QtWidgets.QMessageBox.ButtonRole.HelpRole)
    man.clicked.connect(lambda *_: owner.open_manual("sdr-labo" if key.startswith("lab:") else "sdr-poste"))
    box.show()
    owner._panel_help_box = box
    return box


class _CornerFit(QtCore.QObject):
    """Garde un petit bouton dans le coin en haut à droite de son widget."""

    def eventFilter(self, obj, ev):
        if ev.type() == QtCore.QEvent.Type.Resize:
            b = getattr(obj, "_tsm_help", None)
            if b is not None:
                y = obj.height() - b.height() - 4 if getattr(obj, "_tsm_help_bottom", False) else 2
                b.move(max(0, obj.width() - b.width() - 18), max(0, y))
                b.raise_()
        return False


_CORNER_FIT = None


def help_corner(widget, key, owner, bottom=False):
    """8.2.1 : « ❓ » dans le coin d'un panneau SDR -> sa fiche ; au survol, le résumé."""
    global _CORNER_FIT
    b = QtWidgets.QToolButton(widget)
    b.setText("❓")
    b.setAutoRaise(True)
    b.setFixedSize(22, 20)
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    b.setToolTip(TR("C'est quoi ce panneau ? (clic : l'explication complète)") + "\n\n" + panel_help_tip(key, TR))
    b.setStyleSheet("QToolButton { background: rgba(20,20,24,170); border: 1px solid rgba(255,255,255,40); "
                    "border-radius: 4px; padding: 0; } QToolButton:hover { background: #0a84ff; }")
    b.clicked.connect(lambda *_: show_panel_help(owner, key))
    widget._tsm_help = b
    widget._tsm_help_bottom = bool(bottom)           # 8.2.1 : en bas à droite (le haut a déjà des contrôles)
    if _CORNER_FIT is None:
        _CORNER_FIT = _CornerFit()
    widget.installEventFilter(_CORNER_FIT)
    b.move(max(0, widget.width() - b.width() - 18), 2)
    b.show()
    return b
_LEGEND_FIT = None


def _lab_plot(title, xl, yl):
    global _LEGEND_FIT
    p = pg.PlotWidget()
    p._tsm_title = title                                 # 8.2.1 : clé du lissage / de la moyenne choisis pour ce graphe
    p.setTitle(TR(title), size="8pt", justify="left")    # 8.2.1 : à gauche, les boutons ❓ ⋯ (à droite) ne le mangent plus
    p.setLabel("bottom", TR(xl))
    p.setLabel("left", TR(yl))
    p.showGrid(x=True, y=True, alpha=0.2)
    sdr_light_axes(p)
    pi_ = p.getPlotItem()
    pi_.layout.setContentsMargins(2, 0, 4, 2)          # 8.2 : moins de bord perdu autour de la courbe
    p._tsm_leg = p.addLegend(offset=(-4, 24), labelTextSize="7pt", verSpacing=-6, horSpacing=4,
                             brush=pg.mkBrush(20, 20, 24, 200), pen=pg.mkPen(255, 255, 255, 40))
    if _LEGEND_FIT is None:
        _LEGEND_FIT = _LegendFit()
    p.installEventFilter(_LEGEND_FIT)
    for ax in ("left", "bottom"):                 # 8.1 : rien ne bouge d'une image à l'autre en direct (Clément : « l'affichage
        p.getAxis(ax).enableAutoSIPrefix(False)   # bouge, c'est bizarre ») : pas de « (x0.001) » qui va et vient,
    p.getAxis("left").setWidth(54)                # axe des niveaux de largeur fixe
    p.setMinimumHeight(110)
    p.setMinimumWidth(120)                       # rétrécit avec le panneau au lieu d'être coupé à droite
    p.setSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding, QtWidgets.QSizePolicy.Policy.Expanding)
    return p


def _log_hz(p, lo=50):
    """Axe des fréquences en log, graduations lisibles (lo … 20 kHz)."""
    p.setLogMode(x=True, y=False)
    fs = tuple(f for f in (20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000) if f >= lo)
    p.getAxis("bottom").setTicks([[(math.log10(f), f"{f // 1000}k" if f >= 1000 else str(f)) for f in fs], []])
    p.setXRange(math.log10(lo), math.log10(20000), padding=0.0)


def _curve(p, key, x, y, color, width=1.2, name=None, **kw):
    """8.1 (Clément : « ça fait tout saccadé au bout de quelques secondes ») : une courbe créée UNE fois puis mise à jour
    (setData) au lieu de tout effacer et redessiner à chaque image (légende comprise : c'était le plus cher)."""
    pi = p.getPlotItem()
    cache = pi.__dict__.setdefault("_tsm_cv", {})
    filt = getattr(p, "_tsm_filt", None)                 # 8.2.1 : lissage / moyenne de ce graphe (menu « ⋯ »)
    if filt and kw.get("symbol") is None and y is not None and len(y):
        st_ = pi.__dict__.setdefault("_tsm_fst", {})
        y, st_[key] = trace_filter(x, y, st_.get(key), filt[0], filt[1])
    it = cache.get(key)
    if it is None or it not in pi.items:
        it = pi.plot(x, y, pen=pg.mkPen(color, width=width) if kw.get("symbol") is None else None,
                     name=TR(name) if name else None, **kw)
        _leg_vis(p)
        if kw.get("symbol") is None:                # APRÈS l'ajout (à la création, pyqtgraph cherche une vue qui n'existe
            it.setClipToView(True)                  # pas encore : « autoRangeEnabled »)
            it.setDownsampling(auto=True, method="peak")
        cache[key] = it
    else:
        it.setData(x, y)
    return it


def filter_get(owner, key):
    """8.2.1 : (lissage, moyenne) choisis pour un graphe (clé « spec:tiny », « spec:sdr », titre d'un graphe du labo)."""
    v = trace_filter_norm((getattr(owner, "sdr_cfg", None) or {}).get("lab_filters")).get(key)
    return tuple(v) if v else None


def filter_apply(owner, key, x, y, holder):
    """Courbe filtrée pour l'AFFICHAGE seulement (la détection, les alarmes et les exports gardent la mesure brute).
    holder = objet qui garde l'état de la moyenne (attribut _tsm_fst)."""
    f = filter_get(owner, key)
    if not f or y is None or not len(y):
        return y
    y2, holder._tsm_fst = trace_filter(x, y, getattr(holder, "_tsm_fst", None), f[0], f[1])
    return y2


def filter_button(owner, key, holder=None):
    """Bouton « 〰 Lissage » (menu : lissage le long de l'axe + moyenne d'une image à l'autre), choix retenu."""
    b = QtWidgets.QToolButton()
    b.setText(TR("〰 Lissage"))
    b.setToolTip(TR("Lissage et moyenne de la courbe, pour l'AFFICHAGE seulement : la détection, les alarmes et les "
                    "exports gardent la mesure brute.\nLissage = moyenne glissante le long de l'axe (enlève le « poil ») ; "
                    "moyenne = d'une image à l'autre (la courbe bouge en douceur, un signal bref compte moins)."))
    b.setPopupMode(QtWidgets.QToolButton.ToolButtonPopupMode.InstantPopup)
    m = QtWidgets.QMenu(b)

    def set_(sm=None, av=None):
        cur = list(filter_get(owner, key) or ("0", "0"))
        if sm is not None:
            cur[0] = sm
        if av is not None:
            cur[1] = av
        d = dict(owner.sdr_cfg.get("lab_filters") or {})
        d[key] = cur
        owner.sdr_cfg["lab_filters"] = trace_filter_norm(d)
        if holder is not None:
            holder._tsm_fst = None
        b.setText(TR("〰 Lissage") + (" ●" if filter_get(owner, key) else ""))

    def fill():
        m.clear()
        cur = filter_get(owner, key) or ("0", "0")
        m.addSection(TR("〰 Lissage de la courbe"))
        for k_, _v, t_ in TRACE_SMOOTH:
            a_ = m.addAction(TR(t_))
            a_.setCheckable(True)
            a_.setChecked(cur[0] == k_)
            a_.triggered.connect(lambda *_, k_=k_: set_(sm=k_))
        m.addSection(TR("≈ Moyenne d'une image à l'autre"))
        for k_, _v, t_ in TRACE_AVG:
            a_ = m.addAction(TR(t_))
            a_.setCheckable(True)
            a_.setChecked(cur[1] == k_)
            a_.triggered.connect(lambda *_, k_=k_: set_(av=k_))
    m.aboutToShow.connect(fill)
    b.setMenu(m)
    if filter_get(owner, key):
        b.setText(TR("〰 Lissage") + " ●")
    return b


def _curves_keep(p, keys):
    """Retire du graphe (et de sa légende) les courbes du cache qui ne sont plus dans keys."""
    pi = p.getPlotItem()
    cache = pi.__dict__.setdefault("_tsm_cv", {})
    for k in [k for k in cache if k not in keys]:
        it = cache.pop(k)
        if it in pi.items:
            pi.removeItem(it)


def _seen(p):
    """Un graphe vraiment à l'écran (pas masqué, pas dans un onglet caché) : sinon on ne le redessine pas."""
    try:
        return p.isVisible() and not p.viewport().visibleRegion().isEmpty()   # la vue est couverte par sa zone
    except RuntimeError:
        return False


def _coh_mask(xf, a, lim=0.6):
    """Valeurs où le son ne permet pas de mesurer (cohérence faible : pas d'énergie à cette fréquence) -> NaN."""
    a = np.asarray(a, dtype=float).copy()
    a[np.asarray(xf["coh"]) < lim] = np.nan
    return a


def _comp_combo(cur="", none_label="Aucun (pas de compresseur)"):
    c = QtWidgets.QComboBox()
    c.addItem(TR(none_label), "")
    for k, v in COMPANDERS.items():
        if k != "none":
            c.addItem(TR(v["name"]), k)
    c.setCurrentIndex(max(0, c.findData(cur)))
    return c


def _model_list(checked=()):
    lw = QtWidgets.QListWidget()
    for k, v in COMPANDERS.items():
        it = QtWidgets.QListWidgetItem(TR(v["name"]))
        it.setData(Qt.ItemDataRole.UserRole, k)
        it.setFlags(it.flags() | Qt.ItemFlag.ItemIsUserCheckable)
        it.setCheckState(Qt.CheckState.Checked if k in checked else Qt.CheckState.Unchecked)
        card = compander_card(k)
        it.setToolTip(TR(card["maker"]) + " · " + TR(CMP_IMPL[card["impl"]]) + "\n" + TR(card["limits"]))
        lw.addItem(it)
    lw.setMaximumWidth(330)
    return lw


def _checked(lw):
    return [lw.item(i).data(Qt.ItemDataRole.UserRole) for i in range(lw.count())
            if lw.item(i).checkState() == Qt.CheckState.Checked]


LAB_DOCKS = (("chain", "🧪 ① Chaîne complète", "dock_lab_chain"),
             ("cmp", "🧪 ② Compandeurs", "dock_lab_cmp"),
             ("live", "🧪 ③ En direct (son reçu)", "dock_lab_live"),
             ("mod", "🧪 ④ Modulations", "dock_lab_mod"),
             ("fault", "🧪 ⑤ Pannes simulées", "dock_lab_fault"))
LAB_KEYS = [k for k, _t, _n in LAB_DOCKS]


LAB_GRID_COLS = {"chain": 4, "cmp": 2, "live": 2}       # colonnes par défaut des grilles qu'on peut ranger


class LabScroll(QtWidgets.QScrollArea):
    """8.2.1 : zone de défilement d'un panneau du labo. Le panneau prend toute la place visible, et ne dépasse que de
    son MINIMUM réel (QScrollArea « widgetResizable » le faisait grandir à sa taille idéale : les graphes demandent
    640 × 480 chacun -> panneau de 1 300 px de haut, à faire défiler même sur un grand écran)."""

    def __init__(self, panel):
        super().__init__()
        self.panel = panel
        self.setWidgetResizable(False)
        self.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)
        self.setWidget(panel)
        self._tm = QtCore.QTimer(self)                     # le contenu change (texte, graphes masqués) : on recalcule
        self._tm.setInterval(400)
        self._tm.timeout.connect(self._fit)
        self._tm.start()

    def _fit(self):
        p = self.panel
        if not self.isVisible():
            return
        vw, vh = self.viewport().width(), self.viewport().height()
        mh = p.minimumSizeHint()
        w = max(vw, mh.width())
        lay = p.layout()
        h_min = mh.height()
        if lay is not None and lay.hasHeightForWidth():
            try:
                h_min = max(h_min, lay.totalMinimumHeightForWidth(w))
            except Exception:  # noqa: BLE001
                pass
        h = max(vh, h_min)
        if p.size().toTuple() != (w, h):
            p.resize(w, h)

    def resizeEvent(self, ev):
        super().resizeEvent(ev)
        self._fit()

    def sizeHint(self):
        return QtCore.QSize(400, 300)

    def minimumSizeHint(self):
        return QtCore.QSize(120, 80)


class LabGraphsDialog(QtWidgets.QDialog):
    """8.1 (Clément : « il faut pouvoir choisir quels graphes mettre et où ») : pour un panneau du labo, les graphes à
    montrer (case), leur ordre (glisser, ou ↑ ↓ : de gauche à droite puis ligne suivante) et le nombre de colonnes.
    Tout s'applique tout de suite et reste en mémoire (config)."""

    def __init__(self, lab, key, parent=None):
        super().__init__(parent)
        self.lab, self.key = lab, key
        self.setWindowTitle(TR("📊 Graphes du panneau : lesquels et où"))
        v = QtWidgets.QVBoxLayout(self)
        t = QtWidgets.QLabel(TR("Coche les graphes à afficher et range-les (glisser, ou ↑ ↓) : le 1er en haut à gauche, "
                                "puis de gauche à droite. Un graphe décoché ne coûte rien (il n'est pas calculé en direct)."))
        t.setWordWrap(True)
        v.addWidget(t)
        self.lst = QtWidgets.QListWidget()
        self.lst.setDragDropMode(QtWidgets.QAbstractItemView.DragDropMode.InternalMove)
        self.lst.setToolTip(TR("Glisse une ligne pour changer la place du graphe ; décoche pour le cacher."))
        v.addWidget(self.lst, 1)
        h = QtWidgets.QHBoxLayout()
        up = QtWidgets.QPushButton(TR("↑ Monter"))
        up.setToolTip(TR("Le graphe choisi passe une place plus tôt (plus haut / plus à gauche)."))
        up.clicked.connect(lambda *_: self.move(-1))
        dn = QtWidgets.QPushButton(TR("↓ Descendre"))
        dn.setToolTip(TR("Le graphe choisi passe une place plus loin (plus bas / plus à droite)."))
        dn.clicked.connect(lambda *_: self.move(1))
        h.addWidget(up)
        h.addWidget(dn)
        h.addStretch(1)
        h.addWidget(QtWidgets.QLabel(TR("Colonnes")))
        self.cols = QtWidgets.QSpinBox()
        self.cols.setRange(1, 4)
        self.cols.setToolTip(TR("Nombre de graphes côte à côte."))
        h.addWidget(self.cols)
        v.addLayout(h)
        h2 = QtWidgets.QHBoxLayout()
        rs = QtWidgets.QPushButton(TR("↺ Disposition d'origine"))
        rs.setToolTip(TR("Tous les graphes, dans l'ordre et le nombre de colonnes d'origine."))
        rs.clicked.connect(lambda *_: self.reset())
        ok = QtWidgets.QPushButton(TR("Fermer"))
        ok.clicked.connect(self.accept)
        h2.addWidget(rs)
        h2.addStretch(1)
        h2.addWidget(ok)
        v.addLayout(h2)
        self._fill()
        self.lst.itemChanged.connect(lambda *_: self.apply())
        self.lst.model().rowsMoved.connect(lambda *_: self.apply())
        self.cols.valueChanged.connect(lambda *_: self.apply())
        self.resize(460, 420)

    def _fill(self):
        self.lst.blockSignals(True)
        self.cols.blockSignals(True)
        self.lst.clear()
        hidden = set(self.lab.owner.sdr_cfg.get("lab_hidden") or [])
        for p in self.lab.grid_plots(self.key):
            k = self.lab._plot_key(p)
            it = QtWidgets.QListWidgetItem(re.sub(r"<[^>]+>", "", p.getPlotItem().titleLabel.text or "") or k)
            it.setData(Qt.ItemDataRole.UserRole, k)
            it.setFlags(it.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            it.setCheckState(Qt.CheckState.Unchecked if k in hidden else Qt.CheckState.Checked)
            self.lst.addItem(it)
        self.cols.setValue(int(self.lab.layout_cfg(self.key).get("cols") or LAB_GRID_COLS.get(self.key, 2)))
        self.lst.blockSignals(False)
        self.cols.blockSignals(False)

    def move(self, d):
        r = self.lst.currentRow()
        if r < 0 or not 0 <= r + d < self.lst.count():
            return
        self.lst.blockSignals(True)
        it = self.lst.takeItem(r)
        self.lst.insertItem(r + d, it)
        self.lst.setCurrentRow(r + d)
        self.lst.blockSignals(False)
        self.apply()

    def apply(self):
        order, show = [], {}
        for i in range(self.lst.count()):
            it = self.lst.item(i)
            k = it.data(Qt.ItemDataRole.UserRole)
            order.append(k)
            show[k] = it.checkState() == Qt.CheckState.Checked
        self.lab.set_layout(self.key, order, self.cols.value(), show)

    def reset(self):
        self.lab.reset_layout(self.key)
        self._fill()


class SdrLab(QtCore.QObject):
    """🧪 Labo SDR (RF Compander Lab), en PANNEAUX comme le SDR (Clément : « en full fenêtrage, choisir sur quel écran,
    mettre tout ce qu'on veut où on veut ») : 1. la chaîne complète d'un micro HF pas à pas ; 2. comparateur de
    compandeurs (transfert, transitoires, EQ, phase, rapport) ; 3. en direct (SDR réel = observé, ou SDR démo = simulé) :
    plusieurs modèles en parallèle sur le son reçu, écoute A/B, mesure d'un vrai émetteur avec l'escalier ;
    4. modulations ; 5. pannes simulées dans le SDR démo. Chaque partie = un panneau (🪟 Fenêtres, vraie fenêtre, écran)."""

    def __init__(self, owner):
        super().__init__(owner)
        self.owner = owner
        self._tmp, self.fx, self._job, self.res_cmp, self.observed = None, None, None, None, None
        self._focus, self._detail, self._sess_win, self._help_box, self.res_real = {}, None, None, None, None
        self._grab, self._st_res, self._md_order, self.res_mod = None, None, [], None
        self.restore_btns, self.badges, self.src_bars, self.valids = {}, {}, {}, {}
        self._grids, self.graph_btns, self._grid_base, self.help_btns = {}, {}, {}, {}               # 8.1 : grilles dont l'utilisateur choisit les graphes et la place
        self.panels = {}
        for key, build in (("chain", self._tab_chain), ("cmp", self._tab_cmp), ("live", self._tab_live),
                           ("mod", self._tab_mod), ("fault", self._tab_fault)):
            self.panels[key] = build()
        intro = QtWidgets.QLabel(TR("Un banc de mesure : les mêmes signaux et les mêmes mesures pour tous les modèles. "
                                    "Chaque résultat dit d'où il vient : 🧪 simulé, 📡 observé (SDR réel) ou 🧮 calculé."))
        intro.setWordWrap(True)
        man = QtWidgets.QPushButton(TR("❓ Manuel"))
        man.setToolTip(TR("Le chapitre du manuel sur le labo SDR."))
        man.clicked.connect(lambda *_: owner.open_manual("sdr-labo"))
        self.view_btn = QtWidgets.QToolButton()
        self.view_btn.setText(TR("⛶ Affichage Labo"))
        self.view_btn.setToolTip(TR("La fenêtre ne montre plus que le labo : rangé en onglets, tout en grille, ou sur 2 écrans. "
                                    "Clic droit sur un graphe : le détacher en fenêtre ou le masquer."))
        self.view_btn.setPopupMode(QtWidgets.QToolButton.ToolButtonPopupMode.InstantPopup)
        vm = QtWidgets.QMenu(self.view_btn)
        vm.aboutToShow.connect(lambda m=vm: self._view_menu(m))
        self.view_btn.setMenu(vm)
        self.ses_btn = QtWidgets.QPushButton(TR("🗂 Sessions du labo"))
        self.ses_btn.setToolTip(TR("Comparaisons et mesures gardées : les retrouver, en comparer deux, les exporter."))
        self.ses_btn.clicked.connect(lambda *_: self.open_sessions())
        topw = QtWidgets.QWidget()                          # 8.2.1 : rangée qui passe à la ligne (panneau étroit)
        top = FlowLayout(topw)
        self._top = top
        self.sim_btn = QtWidgets.QPushButton(TR("🧪 Simuler (sans matériel)"))
        self.sim_btn.setToolTip(TR("Allume le SDR démo (tes micros simulés, avec du son) pour que les panneaux « En direct », "
                                   "« Pannes » et « Signal de A » aient quelque chose à recevoir."))
        self.sim_btn.clicked.connect(lambda *_: owner.simulate(True))
        top.addWidget(self.sim_btn)
        gen = QtWidgets.QPushButton(TR("🎵 Générateur audio"))      # 8.2.1 : à portée de main dans le labo
        gen.setToolTip(TR("Le générateur audio : un son (sinus, balayage, voix, escalier de niveaux, WAV…) pour un micro du "
                          "SDR démo, pour l'émission HackRF ou pour un vrai pack (sortie audio du PC -> entrée du pack)."))
        gen.clicked.connect(lambda *_: owner.open_audio_gen())
        top.addWidget(gen)
        top.addWidget(self.ses_btn)
        top.addWidget(self.view_btn)
        top.addWidget(man)
        intro.setStyleSheet("color: #8e8e93;")
        self.panels["chain"].layout().insertWidget(0, topw)
        self.panels["chain"].layout().insertWidget(1, intro)   # sa propre ligne (avant : coincé dans la rangée, 9 lignes)
        self._plot_setup()
        self._badges_setup()
        try:
            self.panels["chain"].layout().insertWidget(1, self._src_bar("chain"))
            self.panels["live"].findChild(QtWidgets.QSplitter).widget(1).layout().insertWidget(0, self._src_bar("live"))
        except Exception:  # noqa: BLE001
            pass
        self._hidden_ui()
        self.tm = QtCore.QTimer(self)
        self.tm.timeout.connect(self._tick)
        self.tm.start(100)

    def _view_menu(self, m):
        o = self.owner
        m.clear()
        cur = o.sdr_cfg.get("lab_view", "tabs") if o.lab_view_on else None
        for k, t in LAB_VIEWS:
            a = m.addAction(TR(t))
            a.setCheckable(True)
            a.setChecked(k == cur)
            a.triggered.connect(lambda *_, k=k: o.lab_view(True, k))
        m.addSeparator()
        a = m.addAction(TR("↺ Remettre tous les graphes"))
        a.triggered.connect(lambda *_: self.plots_restore())
        if o.lab_view_on:
            m.addAction(TR("↩ Quitter l'affichage Labo")).triggered.connect(lambda *_: o.lab_view(False))

    # ---- 8.2 : chaque graphe détachable / masquable (clic droit)
    def _plots(self):
        return [p for w in self.panels.values() for p in w.findChildren(pg.PlotWidget)] + list(self._detached.keys())

    def _plot_key(self, p):
        return p.objectName() or ""

    def _plot_setup(self):
        """Ajoute à chaque graphe du labo (menu du clic droit) : détacher en fenêtre, masquer, tout remettre."""
        self._detached, self._ph = {}, {}
        for w in self.panels.values():
            for i, p in enumerate(w.findChildren(pg.PlotWidget)):
                t = p.getPlotItem().titleLabel.text or f"g{i}"
                p.setObjectName("lab:" + re.sub(r"<[^>]+>", "", t)[:60])
                vb = p.getPlotItem().vb
                vb.menu.addSeparator()
                vb.menu.addAction(TR("⧉ Détacher ce graphe (fenêtre)")).triggered.connect(
                    lambda *_, p=p: self.plot_detach(p))
                vb.menu.addAction(TR("✕ Masquer ce graphe")).triggered.connect(lambda *_, p=p: self.plot_hide(p))
                vb.menu.addAction(TR("↺ Remettre tous les graphes")).triggered.connect(lambda *_: self.plots_restore())
                self._plot_menu(p)

    def apply_hidden(self):
        """Graphes masqués d'après la config (appelé à l'ouverture du labo : la config est lue APRÈS sa création)."""
        hidden = set(self.owner.sdr_cfg.get("lab_hidden") or [])
        for p in self._plots():
            if p is getattr(self, "md_aplot", None) and not getattr(self, "_a_shown", False):
                continue                                  # « Signal de A » : caché tant qu'on ne l'a pas demandé
            p.setVisible(self._plot_key(p) not in hidden)
        self._hidden_ui()

    def _hidden_ui(self):
        """Bouton « ↺ N graphe(s) masqué(s) » dans chaque panneau qui en a (Clément : « j'ai masqué un graphe et je ne
        sais pas comment le remettre ») + parts de la grille recalculées."""
        hidden = set(self.owner.sdr_cfg.get("lab_hidden") or [])
        for key, w in self.panels.items():
            n = sum(1 for p in w.findChildren(pg.PlotWidget) if self._plot_key(p) in hidden and p.isHidden())
            b = getattr(self, "restore_btns", {}).get(key)
            if b is not None:
                b.setText(TR("↺ {} graphe(s) masqué(s) : les remettre").format(n))
                b.setVisible(n > 0)
            if key in self._grids:
                self.arrange(key)
            else:
                self._grid_stretch(w)

    def panel_restore(self, key):
        hidden = set(self.owner.sdr_cfg.get("lab_hidden") or [])
        for p in self.panels[key].findChildren(pg.PlotWidget):
            if self._plot_key(p) in hidden:
                hidden.discard(self._plot_key(p))
                p.show()
        self.owner.sdr_cfg["lab_hidden"] = sorted(hidden)
        self._hidden_ui()

    def plot_hide(self, p):
        if p in self._detached:
            self.plot_attach(p)
        p.hide()
        h = set(self.owner.sdr_cfg.get("lab_hidden") or [])
        h.add(self._plot_key(p))
        self.owner.sdr_cfg["lab_hidden"] = sorted(h)
        self._hidden_ui()
        self.owner.set_status(TR("Graphe masqué : bouton « ↺ … graphe(s) masqué(s) » en haut du panneau pour le remettre."))

    def plot_detach(self, p):
        """Le graphe part dans sa propre fenêtre (à mettre sur l'écran qu'on veut) ; une étiquette garde sa place."""
        if p in self._detached:
            return self._detached[p]
        par = p.parentWidget()
        lay = par.layout() if par is not None else None
        if lay is None:
            return None
        ph = QtWidgets.QPushButton(TR("⧉ graphe détaché — cliquer pour le raccrocher"))
        ph.setToolTip(TR("Ce graphe est dans sa propre fenêtre. Clic : le remettre ici."))
        ph.clicked.connect(lambda *_, p=p: self.plot_attach(p))
        lay.replaceWidget(p, ph)
        self._ph[p] = (ph, lay)
        win = QtWidgets.QWidget(None, Qt.WindowType.Window)
        win.setWindowTitle(TR("🧪 Labo · {}").format(p.getPlotItem().titleLabel.text or ""))
        v = QtWidgets.QVBoxLayout(win)
        v.setContentsMargins(4, 4, 4, 4)
        bar = QtWidgets.QHBoxLayout()
        nxt = QtWidgets.QPushButton(TR("🖥 Écran suivant"))
        nxt.setToolTip(TR("Envoie cette fenêtre sur l'écran suivant."))
        nxt.clicked.connect(lambda *_, w=win: self._next_screen(w))
        back = QtWidgets.QPushButton(TR("📌 Raccrocher"))
        back.setToolTip(TR("Remet ce graphe dans son panneau du labo."))
        back.clicked.connect(lambda *_, p=p: self.plot_attach(p))
        bar.addWidget(nxt)
        bar.addStretch(1)
        bar.addWidget(back)
        v.addLayout(bar)
        v.addWidget(p, 1)
        p.show()
        win.closeEvent = lambda ev, p=p: (self.plot_attach(p), ev.accept())
        win.resize(720, 460)
        win.show()
        self._detached[p] = win
        return win

    def _next_screen(self, w):
        scrs = QtGui.QGuiApplication.screens()
        if len(scrs) < 2:
            self.owner.set_status(TR("Un seul écran : déplace la fenêtre où tu veux."))
            return
        i = (scrs.index(w.screen()) + 1) % len(scrs) if w.screen() in scrs else 0
        g = scrs[i].availableGeometry()
        w.move(g.x() + 40, g.y() + 40)

    def plot_attach(self, p):
        win = self._detached.pop(p, None)
        ph, lay = self._ph.pop(p, (None, None))
        if ph is not None:
            lay.replaceWidget(ph, p)
            ph.deleteLater()
            p.show()
        if win is not None:
            win.closeEvent = lambda ev: ev.accept()
            win.close()
            win.deleteLater()

    def plots_restore(self):
        for p in list(self._detached):
            self.plot_attach(p)
        for p in self._plots():
            if p is getattr(self, "md_aplot", None) and not getattr(self, "_a_shown", False):
                continue
            p.show()
        self.owner.sdr_cfg["lab_hidden"] = []
        self._hidden_ui()

    # ---- 8.1 : choisir quels graphes et où (Clément)
    def layout_cfg(self, key):
        lc = self.owner.sdr_cfg.get("lab_layout")
        return dict(lc.get(key) or {}) if isinstance(lc, dict) and isinstance(lc.get(key), dict) else {}

    def grid_plots(self, key):
        """Les graphes d'une grille rangeable, dans l'ordre choisi (ceux qu'on ne connaît pas encore : à la fin)."""
        g = self._grids.get(key)
        if g is None:
            return []
        ph_ = {ph: p for p, (ph, _l) in self._ph.items()}
        ws = []
        for i in range(g.count()):
            w = g.itemAt(i).widget()
            w = ph_.get(w, w)
            if isinstance(w, pg.PlotWidget):
                ws.append(w)
        base = self._grid_base.setdefault(key, [self._plot_key(p) for p in ws])     # ordre d'origine (1er appel)
        order = [k for k in self.layout_cfg(key).get("order") or [] if isinstance(k, str)] + base
        rank = {}
        for k in order:
            rank.setdefault(k, len(rank))
        return sorted(ws, key=lambda p: rank.get(self._plot_key(p), len(rank)))

    def arrange(self, key):
        """Place les graphes visibles dans l'ordre choisi, sur N colonnes, sans trou ; les masqués à la fin."""
        g = self._grids.get(key)
        if g is None or id(self.panels.get(key)) in self._focus:
            return
        cols = max(1, min(4, int(self.layout_cfg(key).get("cols") or LAB_GRID_COLS.get(key, 2))))
        plots = self.grid_plots(key)
        held = {p: self._ph[p][0] for p in plots if p in self._ph}          # détaché : sa place = l'étiquette
        ws = [held.get(p, p) for p in plots]
        vis = [w for w, p in zip(ws, plots) if not p.isHidden() or p in held]
        rest = [w for w in ws if w not in vis]
        for w in ws:
            g.removeWidget(w)
        for i, w in enumerate(vis + rest):
            g.addWidget(w, i // cols, i % cols)
        self._grid_stretch(self.panels[key])

    def set_layout(self, key, order, cols, show=None):
        lc = self.owner.sdr_cfg.get("lab_layout")
        lc = dict(lc) if isinstance(lc, dict) else {}
        lc[key] = dict(order=list(order), cols=int(cols))
        self.owner.sdr_cfg["lab_layout"] = lc
        if show is not None:
            h = set(self.owner.sdr_cfg.get("lab_hidden") or [])
            for p in self.grid_plots(key):
                k = self._plot_key(p)
                if show.get(k, True):
                    h.discard(k)
                    if p not in self._detached:
                        p.show()
                else:
                    h.add(k)
                    if p in self._detached:
                        self.plot_attach(p)
                    p.hide()
            self.owner.sdr_cfg["lab_hidden"] = sorted(h)
        self._hidden_ui()

    def reset_layout(self, key):
        lc = self.owner.sdr_cfg.get("lab_layout")
        if isinstance(lc, dict):
            lc = dict(lc)
            lc.pop(key, None)
            self.owner.sdr_cfg["lab_layout"] = lc
        self.panel_restore(key)

    def open_graphs(self, key):
        if key not in self._grids:
            return None
        dl = getattr(self, "_graphs_dlg", None)
        if dl is not None:
            try:
                dl.close()
            except RuntimeError:
                pass
        dl = self._graphs_dlg = LabGraphsDialog(self, key, self.panels[key].window())
        dl.show()
        return dl

    def _panel_of(self, p):
        return next((k for k, w in self.panels.items() if w.isAncestorOf(p) or (p in self._ph and w.isAncestorOf(
            self._ph[p][0]))), None)

    def _shown(self, key):
        """Panneau vraiment à l'écran (un onglet caché derrière un autre reste « visible » pour Qt : sa zone est vide)."""
        w = self.panels.get(key)
        try:
            return w is not None and w.isVisible() and not w.visibleRegion().isEmpty()
        except RuntimeError:                              # panneau détruit : ne pas remplir crash.log 4 fois / s
            return False

    # ------------------------------------------------------------------ outils
    def _play(self, a, label=""):
        import wave
        try:
            if self.fx is not None:
                self.fx.stop()
            a = np.asarray(a, dtype=np.float32)
            self._tmp = temp_wav_path("lab", self._tmp)
            with wave.open(self._tmp, "wb") as w:
                w.setnchannels(2)
                w.setsampwidth(2)
                w.setframerate(48000)
                w.writeframes(np.repeat((np.clip(a, -1, 1) * 32767).astype("<i2"), 2).tobytes())
            from PySide6 import QtMultimedia
            dev = self.owner.sound._device(QtMultimedia) if hasattr(self.owner, "sound") else None
            fx = QtMultimedia.QSoundEffect(dev, self) if dev is not None else QtMultimedia.QSoundEffect(self)
            fx.setSource(QtCore.QUrl.fromLocalFile(self._tmp))
            fx.setVolume(0.8)
            fx.play()
            self.fx = fx
            return TR("▶ {}").format(label)
        except Exception as e:  # noqa: BLE001
            return TR("⚠ Son impossible ici : {}").format(e)

    def _busy(self, on, btn, txt):
        btn.setEnabled(not on)
        btn.setText(TR("⏳ Calcul…") if on else TR(txt))

    # ------------------------------------------------------------------ ① chaîne complète
    def _tab_chain(self):
        w = QtWidgets.QWidget()
        v = QtWidgets.QVBoxLayout(w)
        self.ch_src = audio_button(self.owner, "voice")
        self.ch_mode = QtWidgets.QComboBox()
        for k, t in LAB_MODES:
            self.ch_mode.addItem(TR(t), k)
        self.ch_dev = QtWidgets.QSpinBox()
        self.ch_dev.setRange(1, 75)
        self.ch_dev.setValue(30)
        self.ch_dev.setSuffix(" kHz")
        self.ch_dev.setToolTip(TR("Déviation crête de l'émetteur (= 0 dBFS du son)."))
        self.ch_tx = _comp_combo("evo")
        self.ch_tx.setToolTip(TR("Compresseur de l'émetteur (le pack)."))
        self.ch_rx = _comp_combo("evo", "Aucun (pas d'expanseur)")
        self.ch_rx.setToolTip(TR("Expanseur du récepteur. Différent de l'émetteur = dynamique faussée (essaie !)."))
        self.ch_snr = QtWidgets.QSpinBox()
        self.ch_snr.setRange(0, 80)
        self.ch_snr.setValue(40)
        self.ch_snr.setSuffix(" dB")
        self.ch_snr.setToolTip(TR("Rapport porteuse / bruit dans le canal (C/N)."))
        self.ch_fault = QtWidgets.QComboBox()
        for k, t in LAB_FAULTS:
            self.ch_fault.addItem(TR(t), k)
        self.ch_mode.setToolTip(TR("Comment le son est mis sur la radio : FM large (micro HF), FM étroite (talkie)…"))
        self.ch_fault.setToolTip(TR("Un problème à simuler sur le trajet (brouilleur, coupure, saturation, multitrajet…) : "
                                    "son explication s'affiche sous les réglages."))
        self.ch_go = QtWidgets.QPushButton(TR("▶ Calculer"))
        self.ch_go.setToolTip(TR("Simule toute la chaîne avec ces réglages (quelques secondes) et remplit les 7 graphes."))
        self.ch_go.clicked.connect(lambda *_: self.chain_run())
        self.ch_in = QtWidgets.QPushButton(TR("🔊 Entrée"))
        self.ch_in.setToolTip(TR("Écouter le son de départ (avant l'émetteur)."))
        self.ch_in.clicked.connect(lambda *_: self._chain_play("src"))
        self.ch_out = QtWidgets.QPushButton(TR("🔊 Sortie"))
        self.ch_out.setToolTip(TR("Écouter le son d'arrivée (après le récepteur) : compare avec l'entrée."))
        self.ch_out.clicked.connect(lambda *_: self._chain_play("out"))
        for cb_ in (self.ch_mode, self.ch_tx, self.ch_rx, self.ch_fault):   # 8.2.1 : des listes qui rétrécissent (noms
            cb_.setMinimumContentsLength(5)
            cb_.setProperty("tsm_min_chars", 5)                                   # longs : le panneau ne tenait pas en grille)
            cb_.setSizeAdjustPolicy(QtWidgets.QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        self.ch_src.setMinimumWidth(80)
        self.ch_src.setSizePolicy(QtWidgets.QSizePolicy.Policy.Ignored, QtWidgets.QSizePolicy.Policy.Fixed)
        # 8.2.1 (test « débutant » : 7 réglages à plat, sans ordre) : rangés dans l'ordre du trajet du signal, trois
        # encadrés qui passent à la ligne si le panneau est étroit
        gw_ = QtWidgets.QWidget()
        g = FlowLayout(gw_)
        for title_, rows_ in ((TR("🎤 Émetteur (le pack)"), ((TR("Son"), self.ch_src), (TR("Compresseur"), self.ch_tx),
                                                            (TR("Modulation"), self.ch_mode), (TR("Déviation"), self.ch_dev))),
                              (TR("📶 Dans l'air"), ((TR("Signal / bruit (C/N)"), self.ch_snr), (TR("Panne"), self.ch_fault))),
                              (TR("📻 Récepteur"), ((TR("Expanseur"), self.ch_rx),))):
            box_ = QtWidgets.QGroupBox(title_)
            f_ = QtWidgets.QFormLayout(box_)
            f_.setContentsMargins(8, 4, 8, 4)
            for lab, wid in rows_:
                f_.addRow(lab, wid)
            box_.setMinimumWidth(230)
            g.addWidget(box_)
        self.ch_real = QtWidgets.QPushButton(TR("📡 Signal de A"))
        self.ch_real.setToolTip(TR("Capture 1 s d'IQ du poste SDR autour du récepteur A et montre la même chaîne sur ce "
                                   "VRAI signal (sans le son d'origine : pas d'« erreur » mesurable)."))
        self.ch_real.clicked.connect(lambda *_: self.chain_real())
        self.ch_file = QtWidgets.QPushButton(TR("📂 IQ enregistré…"))
        self.ch_file.setToolTip(TR("La même chaîne sur un enregistrement IQ SigMF (⏺ du temps réel, dossier d'incident)."))
        self.ch_file.clicked.connect(lambda *_: self.chain_file())
        hw_ = QtWidgets.QWidget()                          # 8.2.1 : les boutons passent à la ligne (panneau étroit en
        h = FlowLayout(hw_)                                # grille ou sur 2 écrans : avant, 1 226 px de large au minimum)
        h.addWidget(self.ch_go)
        h.addWidget(self.ch_in)
        h.addWidget(self.ch_out)
        h.addWidget(self.ch_real)
        h.addWidget(self.ch_file)
        self.ch_live = QtWidgets.QPushButton(TR("⏯ En direct"))
        self.ch_live.setCheckable(True)
        self.ch_live.setToolTip(TR("Les graphes suivent en continu le signal reçu par le poste SDR sur A (environ 2 fois "
                                   "par seconde). Pas de SDR ? La simulation (SDR démo, avec son générateur) démarre "
                                   "toute seule."))
        self.ch_live.toggled.connect(lambda on: self.chain_live(on))
        h.addWidget(self.ch_live)
        v.addWidget(gw_)
        v.addWidget(hw_)
        self.ch_help = QtWidgets.QLabel("")
        self.ch_help.setWordWrap(True)
        v.addWidget(self.ch_help)
        self.ch_fault.currentIndexChanged.connect(lambda *_: self._fault_help())
        self._fault_help()
        flow = QtWidgets.QLabel(TR("Le trajet du signal :  🎵 son  →  compresseur (émetteur)  →  modulation FM = I et Q (3, 4) "
                                   " →  l'air : bruit, panne (5)  →  démodulation (6)  →  expanseur (récepteur)  →  🔊 son "
                                   "(1, 2, 7)"))
        flow.setWordWrap(True)
        flow.setStyleSheet("color: #8e8e93;")
        flow.setToolTip(TR("Chaque graphe montre une étape : les numéros renvoient aux titres des graphes."))
        v.addWidget(flow)
        grid = QtWidgets.QGridLayout()
        self.p_wave = _lab_plot("1. Son : entrée et sortie (100 ms)", "ms", "amplitude")
        self.p_env = _lab_plot("2. Niveau dans le temps", "s", "dBFS")
        self.p_iq = _lab_plot("3. IQ dans le temps (2 ms) : I et Q", "ms", "")
        self.p_const = _lab_plot("4. Constellation (canal)", "I", "Q")
        self.p_const.setAspectLocked(True, 1.0)          # 8.2.1 (Clément : « la constellation est toute écrasée ») : un
        self.p_const.setRange(xRange=(-1.8, 1.8), yRange=(-1.8, 1.8), padding=0)   # cercle reste rond, les deux axes
                                                                                    # montrent ±1,8 au moins
        self.p_const.getPlotItem().vb.setMouseEnabled(x=False, y=False)
        self.p_spec = _lab_plot("5. Spectre de l'IQ", "kHz autour de la porteuse", "dBFS")
        self.p_fi = _lab_plot("6. Fréquence instantanée", "ms", "kHz")
        self.p_afft = _lab_plot("7. Spectre du son (FFT 20 Hz – 20 kHz)", "Hz", "dBFS")
        _log_hz(self.p_afft, 20)
        self.p_afft.setYRange(-120, 0)
        for i, p in enumerate((self.p_wave, self.p_env, self.p_iq, self.p_const, self.p_spec, self.p_fi, self.p_afft)):
            grid.addWidget(p, i // 3, i % 3)
        self._grids["chain"] = grid
        v.addLayout(grid, 1)
        self.ch_res = QtWidgets.QLabel(TR("⏳ Premier calcul en cours avec les réglages proposés… Ensuite, change le son, "
                                          "les compandeurs ou la panne, puis ▶ Calculer."))
        self.ch_res.setWordWrap(True)
        self.ch_res.setTextFormat(Qt.TextFormat.RichText)
        self.ch_res.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        sa = QtWidgets.QScrollArea()                     # hauteur FIXE (6 lignes, défile si plus) : les graphes ne
        sa.setWidgetResizable(True)                      # sautent pas quand le texte change, et ne sont pas écrasés
        sa.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)
        sa.setWidget(self.ch_res)
        sa.setFixedHeight(self.ch_res.fontMetrics().lineSpacing() * 6 + 6)
        v.addWidget(sa)
        return w

    def _fault_help(self):
        a, b = LAB_FAULT_HELP.get(self.ch_fault.currentData(), ("", ""))
        self.ch_help.setText(TR(a) + (" " + TR("Ce qu'on voit :") + " " + TR(b) if b else ""))

    def chain_args(self):
        return dict(audio=self.ch_src.spec, mode=self.ch_mode.currentData(), dev=self.ch_dev.value() * 1000.0,
                    tx_comp=self.ch_tx.currentData(), rx_comp=self.ch_rx.currentData(), snr=float(self.ch_snr.value()),
                    fault=self.ch_fault.currentData())

    def chain_run(self, wait=False):
        a = self.chain_args()
        if a["audio"].get("src") == "wav":
            wav_load(a["audio"]["path"])
        self._chain_tok = tok = getattr(self, "_chain_tok", 0) + 1   # 8.2.1 : un calcul plus ancien qui finit après
        if wait:                                                       # ne remplace pas le résultat d'un plus récent
            self._chain_done(lab_chain(**a), None)
            return
        self._busy(True, self.ch_go, "▶ Calculer")
        self.owner.run_heavy(lambda: lab_chain(**a), lambda r, err, tok=tok: (
            self._chain_done(r, err) if tok == self._chain_tok else None), what="Labo SDR")

    def _chain_done(self, r, err):
        self._busy(False, self.ch_go, "▶ Calculer")
        if err is not None or r is None:
            self.ch_res.setText(TR("⚠ Calcul impossible : {}").format(err))
            return
        self.res_chain = r
        self.set_prov("chain", "sim")
        self.set_validity("chain", "ok")
        self._chain_draw(r, sim=True, live=False)
        m = r["m"]
        rows = [(TR("Niveau entrée / sortie"), f"{m['src']:.1f} / {m['out']:.1f} dBFS ({m['diff']:+.1f} dB)"),
                (TR("Crête entrée / sortie"), f"{m['pk_src']:.1f} / {m['pk_out']:.1f} dBFS"),
                (TR("Erreur résiduelle"), f"{m['err']:.0f} dB"), (TR("Retard"), f"{m['lat']:.1f} ms"),
                (TR("Pompage"), f"± {m['pump']:.1f} dB")]
        fl = "".join(f"<li style='color:{self.owner.tone_color(t) if t != 'ok' else 'inherit'}'>{_hesc(x)}</li>"
                     for x, t in lab_findings(r, TR))
        self.ch_res.setText(f"<b>{_hesc(TR(PROVENANCE['sim']))}</b> · " + " · ".join(
            f"{_hesc(a)} : <b>{_hesc(b)}</b>" for a, b in rows) + f"<ul>{fl}</ul>")

    def _chain_play(self, which):
        r = getattr(self, "res_chain", None)
        if r is None:
            self.ch_res.setText(TR("Calcule d'abord (▶ Calculer)."))
            return
        self.ch_help.setText(self._play(r[which], TR("entrée") if which == "src" else TR("sortie")))

    # ------------------------------------------------------------------ ② comparateur
    def _tab_cmp(self):
        w = QtWidgets.QWidget()
        h = QtWidgets.QHBoxLayout(w)
        left = QtWidgets.QVBoxLayout()
        left.addWidget(QtWidgets.QLabel(TR("Modèles du récepteur à comparer :")))
        self.cm_list = _model_list(("evo", "x2", "wisy_enr", "wisy_ens"))
        self.cm_list.currentItemChanged.connect(lambda *_: self._card())
        left.addWidget(self.cm_list, 1)
        f = QtWidgets.QFormLayout()
        self.cm_tx = _comp_combo("evo")
        self.cm_tx.setToolTip(TR("Compresseur de l'émetteur, le même pour tous (la référence de la comparaison)."))
        f.addRow(TR("Émetteur"), self.cm_tx)
        self.cm_src = audio_button(self.owner, "voice")
        f.addRow(TR("Son"), self.cm_src)
        self.cm_de = QtWidgets.QComboBox()
        for us in (50.0, 75.0, 0.0):
            self.cm_de.addItem(f"{us:g} µs" if us else TR("aucune"), us)
        self.cm_de.setToolTip(TR("Désaccentuation (et pré-accentuation de l'émetteur) quand le modèle n'impose pas la sienne."))
        f.addRow(TR("Désaccentuation"), self.cm_de)
        left.addLayout(f)
        self.cm_go = QtWidgets.QPushButton(TR("▶ Comparer"))
        self.cm_go.clicked.connect(lambda *_: self.cmp_run())
        self.cm_play = QtWidgets.QPushButton(TR("🔊 Écouter le modèle choisi"))
        self.cm_play.clicked.connect(lambda *_: self._cmp_play())
        self.cm_rep = QtWidgets.QPushButton(TR("📄 Rapport comparatif"))
        self.cm_rep.clicked.connect(lambda *_: self.cmp_report())
        self.cm_det = QtWidgets.QPushButton(TR("🔍 Comparaison détaillée"))
        self.cm_det.setToolTip(TR("Les 4 graphes en grand dans une fenêtre, modèles à cocher, EQ et phase zoomés ensemble."))
        self.cm_det.clicked.connect(lambda *_: self.cmp_detail())
        for b, tip_ in ((self.cm_go, "Passe les mêmes signaux de test dans chaque modèle coché et remplit le tableau et les "
                                     "4 graphes (simulé, quelques secondes)."),
                        (self.cm_play, "Joue le son de test à travers l'émetteur choisi puis le modèle choisi dans le "
                                       "tableau : entends la différence."),
                        (self.cm_rep, "Une page HTML avec les courbes, le tableau, les fiches des modèles et leurs limites : "
                                      "à garder ou à envoyer.")):
            b.setToolTip(TR(tip_))
        self.cm_list.setToolTip(TR("Les expanseurs de récepteur à comparer : coche ceux qui t'intéressent. « ≈ » = modèle "
                                   "approché d'une marque (pas son vrai circuit)."))
        for b in (self.cm_go, self.cm_det, self.cm_play, self.cm_rep):
            left.addWidget(b)
        self.cm_card = QtWidgets.QLabel("")
        self.cm_card.setWordWrap(True)
        self.cm_card.setTextFormat(Qt.TextFormat.RichText)
        self.cm_card.setMaximumWidth(330)
        left.addWidget(self.cm_card)
        sp = QtWidgets.QSplitter(Qt.Orientation.Horizontal)      # poignée : agrandir les graphes si le panneau est étroit
        lw_ = QtWidgets.QWidget()
        lw_.setLayout(left)
        lw_.setMaximumWidth(330)                                 # les graphes gardent la place
        sp.addWidget(lw_)
        rw_ = QtWidgets.QWidget()
        sp.addWidget(rw_)
        sp.setStretchFactor(1, 1)
        sp.setChildrenCollapsible(True)
        h.addWidget(sp)
        right = QtWidgets.QVBoxLayout(rw_)
        right.setContentsMargins(0, 0, 0, 0)
        grid = QtWidgets.QGridLayout()
        self.p_tf = _lab_plot("Transfert du récepteur", "entrée dBFS", "sortie dBFS")
        self.p_tr = _lab_plot("Saut −30 → −10 → −30 dBFS", "s", "dBFS")
        self.p_eq = _lab_plot("EQ de la chaîne", "Hz", "dB")
        self.p_ph = _lab_plot("Phase (retard retiré)", "Hz", "degrés")
        for p in (self.p_eq, self.p_ph):
            _log_hz(p)
        for p, tip in ((self.p_tf, "Courbe de transfert du récepteur, MESURÉE avec un escalier de sinus ; pointillés = formule."),
                       (self.p_tr, "Saut de niveau −30 → −10 → −30 dBFS à travers émetteur + récepteur : montée, descente, dépassement."),
                       (self.p_eq, "Réponse en fréquence (EQ) de la chaîne émetteur + récepteur (bruit rose à −20 dBFS)."),
                       (self.p_ph, "Phase de la chaîne, retard pur retiré.")):
            p.setToolTip(TR(tip))
        for i, p in enumerate((self.p_tf, self.p_tr, self.p_eq, self.p_ph)):
            grid.addWidget(p, i // 2, i % 2)
        self._grids["cmp"] = grid
        right.addLayout(grid, 1)
        self.cm_tbl = QtWidgets.QTableWidget(0, 9)
        self.cm_tbl.setHorizontalHeaderLabels([TR(x) for x in ("Modèle", "Pente", "Niveau", "Erreur", "Pompage",
                                                               "Montée", "Descente", "Dépassement", "Retard")])
        self.cm_tbl.verticalHeader().setVisible(False)
        self.cm_tbl.setMaximumHeight(190)
        self.cm_tbl.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        self.cm_tbl.setToolTip(TR("Pente : 2 = expanseur 2:1. Niveau : sortie − entrée. Erreur : ce qui reste quand on "
                                  "retire le gain (plus bas = plus fidèle).\nPompage : le niveau qui bouge sans raison. "
                                  "Montée / descente : temps pour se poser après un saut de 20 dB."))
        right.addWidget(self.cm_tbl)
        self.cm_msg = QtWidgets.QLabel(TR("Coche les modèles à comparer, puis ▶ Comparer."))
        self.cm_msg.setWordWrap(True)
        right.addWidget(self.cm_msg)
        self._card()
        return w

    def _card(self):
        it = self.cm_list.currentItem()
        key = it.data(Qt.ItemDataRole.UserRole) if it is not None else "evo"
        c = compander_card(key)
        if not c:
            return
        rows = ((TR("Fabricant"), TR(c["maker"])), (TR("Modèle"), TR(c["model"])), (TR("Technologie"), TR(c["tech"])),
                (TR("Documentation"), TR(c["doc"])), (TR("Implémentation"), TR(CMP_IMPL[c["impl"]])),
                (TR("Fidélité"), TR(c["fidelity"])), (TR("Limites"), TR(c["limits"])), (TR("Version"), c["ver"]))
        p = c["params"]
        rows += ((TR("Réglages du modèle"), f"{p['ratio']:g}:1 · {TR('montée')} {p['attack']:g} · {TR('descente')} "
                  f"{p['release']:g} · {p['det']}" + (f" · {TR('genou')} {p['knee']:g} dB" if p["knee"] is not None else "")),)
        self.cm_card.setText(f"<b>{_hesc(TR('Fiche du modèle'))}</b><br>" + "<br>".join(
            f"<span style='color:#8e8e93'>{_hesc(a)}</span> : {_hesc(str(b))}" for a, b in rows))

    def cmp_args(self):
        return dict(keys=_checked(self.cm_list), tx_key=self.cm_tx.currentData(), audio=self.cm_src.spec,
                    deemph_us=self.cm_de.currentData())

    def cmp_run(self, wait=False):
        a = self.cmp_args()
        if not a["keys"]:
            self.cm_msg.setText(TR("Coche au moins un modèle."))
            return
        if a["audio"].get("src") == "wav":
            wav_load(a["audio"]["path"])
        self._cmp_tok = tok = getattr(self, "_cmp_tok", 0) + 1     # 8.2.1 : un ancien calcul ne remplace pas un récent
        if wait:
            self._cmp_done(comp_compare(**a), None)
            return
        self._busy(True, self.cm_go, "▶ Comparer")
        self.owner.run_heavy(lambda: comp_compare(**a), lambda r, err, tok=tok: (
            self._cmp_done(r, err) if tok == self._cmp_tok else None), what="Labo SDR")

    def _cmp_done(self, r, err):
        self._busy(False, self.cm_go, "▶ Comparer")
        if err is not None or r is None:
            self.cm_msg.setText(TR("⚠ Calcul impossible : {}").format(err))
            return
        self.res_cmp = r
        for p in (self.p_tf, self.p_tr, self.p_eq, self.p_ph):
            p.clear()
        t = self.cm_tbl
        t.setRowCount(0)
        for i, row in enumerate(r["rows"]):
            col = LAB_COLORS[i % len(LAB_COLORS)]
            nm = TR(row["card"]["model"])
            self.p_tf.plot(row["xin"], row["rx"], pen=pg.mkPen(col, width=1.6), name=nm)
            th = comp_curve(row["key"], "rx")
            if th is not None:
                self.p_tf.plot(th[0], th[1], pen=pg.mkPen(col, width=1, style=Qt.PenStyle.DashLine))
            tr_ = row["transient"]
            self.p_tr.plot(tr_["t"], tr_["env"], pen=pg.mkPen(col, width=1.2), name=nm)
            fq = row["freq"]
            if fq:
                self.p_eq.plot(fq["f"], _coh_mask(fq, fq["mag"]), pen=pg.mkPen(col, width=1.2), name=nm, connect="finite")
                self.p_ph.plot(fq["f"], _coh_mask(fq, fq["phase"]), pen=pg.mkPen(col, width=1.2), name=nm,
                               connect="finite")
            m = row["m"]
            t.insertRow(i)
            vals = (nm, f"{row['slope']:.2f}", f"{m['diff']:+.1f} dB", f"{m['err']:.0f} dB", f"± {m['pump']:.1f} dB",
                    f"{m['up']:.0f} ms", f"{m['down']:.0f} ms", f"{m['over']:+.1f} dB", f"{m['lat']:.1f} ms")
            for j, v_ in enumerate(vals):
                it = QtWidgets.QTableWidgetItem(v_)
                if j == 0:
                    it.setForeground(QtGui.QColor(col))
                t.setItem(i, j, it)
        self.p_tf.plot([-60, 0], [-60, 0], pen=pg.mkPen("#8e8e93", width=1, style=Qt.PenStyle.DotLine))
        self.p_tf.setYRange(-90, 10)
        self.p_tr.setYRange(-60, 0)
        self.p_eq.setYRange(-20, 10)
        self.p_ph.setYRange(-180, 180)
        t.resizeColumnsToContents()
        self.cm_msg.setText(TR("{} · {} modèle(s) · mêmes signaux et mêmes mesures pour tous. Les modèles « approchés » "
                               "ne sont PAS les vrais traitements des marques.").format(TR(PROVENANCE["sim"]), len(r["rows"])))
        a = self.cmp_args()
        self.set_validity("cmp", "ok")
        self.session_save("cmp", "sim", dict(tx=a["tx_key"], deemph=a["deemph_us"], audio=audio_text(a["audio"])),
                          cmp_metrics(r), valid="ok")

    def _cmp_play(self):
        r = self.res_cmp
        if not r or not r["rows"]:
            self.cm_msg.setText(TR("Compare d'abord (▶ Comparer)."))
            return
        i = max(0, self.cm_tbl.currentRow())
        row = r["rows"][min(i, len(r["rows"]) - 1)]
        self.cm_msg.setText(self._play(row["out"], TR(row["card"]["model"])))

    def cmp_report(self, path=None):
        r = self.res_cmp
        if not r:
            self.cm_msg.setText(TR("Compare d'abord (▶ Comparer)."))
            return None
        d = Path(self.owner.log_dir) / "rapports"
        try:
            d.mkdir(parents=True, exist_ok=True)
            path = path or str(d / f"compander_lab_{datetime.now():%Y%m%d_%H%M%S}.html")
            write_atomic(path, comp_report_html(r, TR, observed=self.observed))
        except OSError as e:
            self.cm_msg.setText(TR("⚠ Rapport impossible : {}").format(e))
            return None
        self.cm_msg.setText(TR("📄 Rapport : {}").format(path))
        if not os.environ.get("TSM_NO_BROWSER"):
            QtGui.QDesktopServices.openUrl(QtCore.QUrl.fromLocalFile(path))
        return path

    # ------------------------------------------------------------------ ③ en direct
    def _tab_live(self):
        w = QtWidgets.QWidget()
        outer = QtWidgets.QVBoxLayout(w)
        outer.setContentsMargins(0, 0, 0, 0)
        # 8.2.1 (Clément : « que le en direct du lab soit plus explicite ») : un bandeau qui dit tout de suite si le son
        # arrive, d'où, et ce qu'on en fait ; les deux boutons utiles à côté
        self.lv_head = QtWidgets.QFrame()
        self.lv_head.setObjectName("lv_head")
        hh = QtWidgets.QHBoxLayout(self.lv_head)
        hh.setContentsMargins(10, 6, 10, 6)
        self.lv_live = QtWidgets.QLabel("")
        self.lv_live.setTextFormat(Qt.TextFormat.RichText)
        self.lv_live.setWordWrap(True)
        self.lv_live.setToolTip(TR("En direct = le son que le SDR démodule en ce moment sur le récepteur A (un vrai SDR, ou le "
                                   "SDR démo), recopié dans chaque modèle coché à gauche, sans rien enregistrer."))
        hh.addWidget(self.lv_live, 1)
        self.lv_go = QtWidgets.QPushButton(TR("🧪 Simuler (sans matériel)"))
        self.lv_go.setToolTip(TR("Pas de poste SDR en marche : allume le SDR démo (tes micros simulés, avec du son)."))
        self.lv_go.clicked.connect(lambda *_: self.owner.simulate(True))
        hh.addWidget(self.lv_go)
        gen = QtWidgets.QPushButton(TR("🎵 Générateur audio"))
        gen.setToolTip(TR("Choisir le son du micro écouté (SDR démo) ou envoyer un signal de test dans un vrai pack."))
        gen.clicked.connect(lambda *_: self.owner.open_audio_gen())
        hh.addWidget(gen)
        self.lv_mute = QtWidgets.QPushButton(TR("🔇 Couper le son"))      # 8.2.1 : couper / arrêter sans chercher
        self.lv_mute.setToolTip(TR("Coupe le son du SDR partout (les mesures du labo continuent)."))
        self.lv_mute.clicked.connect(lambda *_: self.owner.sdr_set_mute(not self.owner.sdr_muted))
        hh.addWidget(self.lv_mute)
        self.lv_stop = QtWidgets.QPushButton(TR("■ Arrêter le SDR"))
        self.lv_stop.setToolTip(TR("Arrête tous les postes SDR : plus de son, plus de direct. Le tinySA continue."))
        self.lv_stop.clicked.connect(lambda *_: self.owner.sdr_stop_all())
        hh.addWidget(self.lv_stop)
        outer.addWidget(self.lv_head)
        self._lv_head_k = None
        self._lv_got = 0.0
        hw_ = QtWidgets.QWidget()
        outer.addWidget(hw_, 1)
        h = QtWidgets.QHBoxLayout(hw_)
        h.setContentsMargins(0, 0, 0, 0)
        left = QtWidgets.QVBoxLayout()
        self.lv_src = QtWidgets.QLabel("")
        self.lv_src.setWordWrap(True)
        left.addWidget(self.lv_src)
        left.addWidget(QtWidgets.QLabel(TR("Modèles appliqués au son reçu :")))
        self.lv_list = _model_list(("none_d50", "x2", "evo", "wisy_enr"))
        self.lv_list.setToolTip(TR("Coche les compandeurs à essayer sur le son reçu : chacun a sa couleur dans les graphes "
                                   "et sa ligne dans le tableau."))
        self.lv_list.itemChanged.connect(lambda *_: self._live_reset())
        left.addWidget(self.lv_list, 1)
        self.lv_ab = QtWidgets.QPushButton(TR("🎧 Écouter avec le modèle choisi"))
        self.lv_ab.setToolTip(TR("Le récepteur A du poste SDR passe sur ce compandeur, tout de suite : compare à l'oreille "
                                 "(A/B) en changeant de ligne."))
        self.lv_ab.clicked.connect(lambda *_: self.live_listen())
        left.addWidget(self.lv_ab)
        box = QtWidgets.QGroupBox(TR("📏 Mesurer mon vrai émetteur"))
        bl = QtWidgets.QVBoxLayout(box)
        t = QtWidgets.QLabel(TR("1. Dans 🎵 Générateur audio, choisis « Signal de test : escalier de niveaux » et envoie-le "
                                "dans l'entrée audio du pack (câble).\n2. Écoute ce micro au poste SDR (A).\n"
                                "3. Attends au moins {} s, puis mesure : la pente donne le vrai taux de compression de "
                                "l'émetteur.").format(f"{2 * STAIR_PERIOD + 1:.0f}"))
        t.setWordWrap(True)
        bl.addWidget(t)
        b = QtWidgets.QPushButton(TR("🎵 Ouvrir le générateur audio"))
        b.setToolTip(TR("Le générateur : choisis « Signal de test : escalier de niveaux » et envoie-le dans le pack."))
        b.clicked.connect(lambda *_: self.owner.open_audio_gen())
        bl.addWidget(b)
        self.lv_fit_btn = QtWidgets.QPushButton(TR("📏 Mesurer maintenant"))
        self.lv_fit_btn.setToolTip(TR("Mesure la pente de l'escalier reçu : le vrai taux de compression de ton émetteur."))
        self.lv_fit_btn.clicked.connect(lambda *_: self.live_fit())
        bl.addWidget(self.lv_fit_btn)
        self.lv_state = QtWidgets.QLabel("")
        self.lv_state.setWordWrap(True)
        self.lv_state.setToolTip(TR("État de la mesure : prêt, en cours (le son s'accumule), terminé (valable), invalide "
                                    "(avec la raison) ou interrompu (le poste SDR s'est arrêté)."))
        bl.addWidget(self.lv_state)
        self.lv_fit = QtWidgets.QLabel("")
        self.lv_fit.setWordWrap(True)
        bl.addWidget(self.lv_fit)
        left.addWidget(box)
        self.lv_snap = QtWidgets.QPushButton(TR("🔬 Figer 4 s et comparer en détail"))
        self.lv_snap.setToolTip(TR("Garde les 4 dernières secondes du son reçu, les passe dans chaque modèle coché et "
                                   "ouvre la comparaison détaillée (marquée 📡 observé avec un vrai SDR)."))
        self.lv_snap.clicked.connect(lambda *_: self.live_snapshot())
        left.addWidget(self.lv_snap)
        lw = QtWidgets.QWidget()
        lw.setLayout(left)
        lw.setMaximumWidth(340)
        sp = QtWidgets.QSplitter(Qt.Orientation.Horizontal)
        sp.addWidget(lw)
        rw_ = QtWidgets.QWidget()
        sp.addWidget(rw_)
        sp.setStretchFactor(1, 1)
        h.addWidget(sp)
        right = QtWidgets.QVBoxLayout(rw_)
        right.setContentsMargins(0, 0, 0, 0)
        grid = QtWidgets.QGridLayout()
        self.p_lvl = _lab_plot("Niveau de chaque modèle", "s", "dBFS")
        self.p_leq = _lab_plot("EQ en direct", "Hz", "dB")
        self.p_lph = _lab_plot("Phase en direct", "Hz", "degrés")
        self.p_lfft = _lab_plot("Spectre du son (FFT 20 Hz – 20 kHz)", "Hz", "dBFS")
        for p in (self.p_leq, self.p_lph, self.p_lfft):
            _log_hz(p, 20)
        self.p_leq.setYRange(-24, 12)
        self.p_lph.setYRange(-180, 180)
        self.p_lfft.setYRange(-120, 0)
        self.p_lin = _lab_plot("Son reçu (avant expanseur)", "s", "dBFS")
        self.p_lst = _lab_plot("Stéréo reçue : gauche et droite", "s", "dBFS")
        self.p_lst.setYRange(-70, 5)
        for i, p in enumerate((self.p_lvl, self.p_lin, self.p_leq, self.p_lph, self.p_lfft, self.p_lst)):
            grid.addWidget(p, i // 2, i % 2)
        self._grids["live"] = grid
        right.addLayout(grid, 1)
        self.lv_stereo = QtWidgets.QLabel("")              # 8.1 : stéréo reçue (G / D, séparation)
        self.lv_stereo.setTextFormat(Qt.TextFormat.RichText)
        self.lv_stereo.setWordWrap(True)
        self.lv_stereo.setToolTip(TR("Écouté en FM stéréo (préréglage « Ear monitor analogique stéréo ») : niveau de la "
                                     "voie gauche et de la droite sur la dernière demi-seconde. Si le son n'est que d'un "
                                     "côté (générateur : « Gauche seulement » ou « Gauche puis droite »), l'écart entre "
                                     "les deux = la SÉPARATION des voies."))
        right.addWidget(self.lv_stereo)
        self.lv_tbl = QtWidgets.QTableWidget(0, 4)
        self.lv_tbl.setHorizontalHeaderLabels([TR(x) for x in ("Modèle", "Niveau", "Crête", "Écart au son reçu")])
        self.lv_tbl.verticalHeader().setVisible(False)
        self.lv_tbl.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.ResizeMode.ResizeToContents)
        self.lv_tbl.setMaximumHeight(170)
        self.lv_tbl.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        self.lv_tbl.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows)
        right.addWidget(self.lv_tbl)
        self._live_reset()
        self._live_tap = None
        return w

    def _eng(self):
        es = [e for e in (getattr(self.owner, "sdr_engs", None) or {}).values() if e.running()]
        return es[0] if es else None

    def _live_reset(self):
        self.lv_keys = _checked(self.lv_list)
        self.lv_ch = {}
        self.lv_in = deque(maxlen=int(30 * 48000 / 2400) + 10)     # morceaux bruts (30 s)
        self.lv_out = {k: deque(maxlen=60) for k in self.lv_keys}
        self.lv_hist = {k: deque(maxlen=200) for k in self.lv_keys}     # 5 images / s : 40 s d'historique
        self.lv_inh = deque(maxlen=200)
        self.lv_st = deque(maxlen=40)                     # 8.1 : morceaux stéréo récents (G / D)
        self.lv_sth = deque(maxlen=200)                    # (t, G dBFS, D dBFS, pilote)
        self._lv_t = 0.0
        self._st_res = None

    def _live_on(self, on):
        self._tap_on = bool(on)
        e = self._eng()
        for e_ in (getattr(self.owner, "sdr_engs", None) or {}).values():
            if e_.worker is not None:
                e_.worker.lab_tap = bool(on) and e_ is e

    # ---- 8.1 (vidéo de Clément : « on comprend pas grand-chose à quoi est où ») : ce qu'on écoute, toujours affiché
    def _src_bar(self, key):
        w = QtWidgets.QFrame()
        w.setObjectName("src_bar")
        w.setStyleSheet("QFrame#src_bar { border: 1px solid rgba(100,210,255,0.45); border-radius: 6px; }")
        h = QtWidgets.QHBoxLayout(w)
        h.setContentsMargins(8, 3, 8, 3)
        lbl = QtWidgets.QLabel("")
        lbl.setTextFormat(Qt.TextFormat.RichText)
        lbl.setWordWrap(True)
        lbl.setToolTip(TR("Ce que le labo reçoit en direct : le micro sur lequel est réglé le récepteur A du poste SDR, "
                          "le son qu'il transporte (SDR démo) et le compandeur de l'écoute."))
        cb = QtWidgets.QComboBox()
        cb.setToolTip(TR("Choisir le micro écouté (règle le récepteur A du poste SDR dessus)."))
        cb.setMinimumContentsLength(11)
        cb.setSizeAdjustPolicy(QtWidgets.QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        cb.activated.connect(lambda *_, cb=cb: self._src_pick(cb))
        snd = QtWidgets.QPushButton(TR("🎵 Son de ce micro…"))
        snd.setToolTip(TR("SDR démo : choisir le son que ce micro transporte (sinus, balayage, voix, WAV…)."))
        snd.clicked.connect(lambda *_: self._src_sound())
        h.addWidget(lbl, 1)
        h.addWidget(cb)
        h.addWidget(snd)
        self.src_bars[key] = (w, lbl, cb, snd)
        return w

    def _src_mics(self, e):
        return sorted(e.ws() or [], key=lambda w_: float(w_["freq"]))

    def src_refresh(self, force=False):
        e = self._eng()
        for key, (w, lbl, cb, snd) in self.src_bars.items():
            if not self._shown(key) and not (force and key == "live"):
                continue
            if e is None or e.a is None:
                txt = "<b>" + _hesc(TR("🎧 Rien n'est reçu")) + "</b> · " + _hesc(TR(
                    "aucun poste SDR en marche : « 🧪 Simuler (sans matériel) » en haut du labo, ou ▶ dans le Récepteur."))
                cb.setEnabled(False)
                snd.setEnabled(False)
            else:
                mic = e.mic_at(e.a)
                demo = e.kind() == "demo"
                comp = TR(COMPANDERS.get((e.demod or {}).get("compander") or "none", {}).get("name", ""))
                if demo and mic is not None:
                    sp = (self.owner.sdr_cfg.get("demo_snd") or {}).get(str(int(round(mic["freq"] * 1000))))
                    son = audio_text(sp, TR) if sp else TR("son par défaut du micro")
                    kd_ = self.owner.demo_kind(mic)               # 8.1 : ce que ce micro émet (mono / stéréo…)
                    if kd_ != "auto":
                        son += " · " + TR(dict(DEMO_SIG_KINDS).get(kd_, kd_))
                else:
                    son = None
                txt = ("<b>" + _hesc(TR("🎧 Tu écoutes")) + "</b> · " + _hesc(
                    (mic.get("name") or "") if mic else TR("aucun micro de la liste")) + f" · A = {e.a:.4f} MHz"
                    + " · " + (TR("🧪 SDR démo, son : {}").format(_hesc(son)) if son else
                               (TR("🧪 SDR démo") if demo else TR("📡 vrai SDR")))
                    + " · " + TR("écoute : {}").format(_hesc(comp)))
                ms = self._src_mics(e)
                sig = tuple((m_.get("name"), m_["freq"]) for m_ in ms)
                if getattr(cb, "_sig", None) != sig:
                    cb._sig = sig
                    cb.blockSignals(True)
                    cb.clear()
                    for m_ in ms:
                        cb.addItem(f"{m_.get('name') or ''} — {m_['freq']:.3f}", float(m_["freq"]))
                    cb.blockSignals(False)
                if mic is not None:
                    i_ = cb.findData(float(mic["freq"]))
                    if i_ >= 0 and cb.currentIndex() != i_:
                        cb.blockSignals(True)
                        cb.setCurrentIndex(i_)
                        cb.blockSignals(False)
                cb.setEnabled(bool(ms))
                snd.setEnabled(demo and mic is not None)
            if lbl.text() != txt:
                lbl.setText(txt)

    def _src_pick(self, cb):
        e = self._eng()
        f = cb.currentData()
        if e is None or f is None:
            return
        mic = next((m_ for m_ in self._src_mics(e) if abs(float(m_["freq"]) - float(f)) < 1e-6), None)
        if mic is not None:
            self.owner.sdr_tune_mic(mic)
            self._clive_tuned = True                    # ⏯ En direct : on garde le micro choisi à la main

    def _src_sound(self):
        e = self._eng()
        mic = e.mic_at(e.a) if e is not None and e.a is not None else None
        if mic is not None and e.kind() == "demo":
            self.owner.pick_demo_sound(mic)

    web_on = False                                       # 8.2.1 : quelqu'un regarde la vue web 🧪 Labo

    def _tick(self):
        for key_, res_, run_ in (("chain", "res_chain", "chain_run"), ("cmp", "res_cmp", "cmp_run"),
                                 ("mod", "res_mod", "mod_run")):
            if (key_ not in self.__dict__.setdefault("_auto_done", set()) and getattr(self, res_, None) is None
                    and self._shown(key_)):             # 8.2.1 (test d'ergonomie : graphes vides à l'ouverture) :
                self._auto_done.add(key_)               # un 1er calcul avec les réglages proposés, tout seul
                try:
                    getattr(self, run_)()
                except Exception as e_:  # noqa: BLE001
                    log_crash("labo", f"1er calcul ({key_}) : {e_!r}")
        if self._shown("chain") or self._shown("live") or self.web_on:
            self.src_refresh(force=self.web_on)
        if self._shown("fault"):
            self._fault_refresh()
        if not self._shown("live") and not self.web_on:
            if getattr(self, "_tap_on", False):
                self._live_on(False)
            return
        e = self._eng()
        self._live_head(e)
        if e is None or e.worker is None:
            self.lv_src.setText(TR("Démarre un poste SDR (▶ dans le Récepteur) et écoute un micro FM en A : le son reçu "
                                   "passe ici dans chaque modèle. Pas de SDR ? 🧪 SDR démo."))
            self.stair_status()
            return
        self._live_on(True)
        demo = e.kind() == "demo"
        self.set_prov("live", "sim" if demo else "obs")
        self.stair_status()
        dem = e.demod
        self.lv_src.setText(TR("Source : {} · A = {} MHz · écouté avec {}").format(
            TR(PROVENANCE["sim" if demo else "obs"]), f"{e.a:.4f}" if e.a is not None else "—",
            TR(COMPANDERS.get(dem.get("compander") or "none", {}).get("name", ""))))
        qs = getattr(e.worker, "a_st", None)
        while qs:
            self.lv_st.append(qs.popleft())
        q = e.worker.a_pre
        new = []
        while q:
            new.append(q.popleft()[1])
        if not new:
            return
        x = np.concatenate(new).astype(np.float32)
        self._lv_got = time.time()
        self.lv_in.append(x)
        de = float(dem.get("deemph") or 50.0)
        for k in self.lv_keys:
            ch = self.lv_ch.get(k)
            if ch is None:
                ch = self.lv_ch[k] = CompChain(k, de)
            self.lv_out[k].append(ch(x))
        now = time.time()
        if now - self._lv_t < 0.2:                       # 8.2 : 5 images / s pour les graphes légers (niveaux, FFT,
            return                                       # stéréo) ; EQ / phase / tableau toutes les 0,6 s (il leur faut
        self._lv_t = now                                 # du son accumulé pour être justes)
        heavy = now - getattr(self, "_lv_heavy", 0.0) >= 0.6
        if heavy:
            self._lv_heavy = now
        self._live_draw(now, heavy)

    LV_HEAD = {"off": ("#8e8e93", "rgba(142,142,147,0.12)"), "wait": ("#ff9f0a", "rgba(255,159,10,0.12)"),
               "on": ("#30d158", "rgba(48,209,88,0.12)")}

    def _live_head(self, e):
        """Bandeau du panneau « En direct » : ● EN DIRECT (son reçu il y a moins de 1,5 s), ⏳ en attente, ⏸ pas de SDR."""
        if not hasattr(self, "lv_live"):
            return
        if e is None or e.worker is None:
            k, t = "off", ("<b>" + _hesc(TR("⏸ PAS DE DIRECT")) + "</b> · " + _hesc(TR(
                "aucun poste SDR en marche. Démarre-le (▶ dans le Récepteur) ou essaie sans matériel.")))
        elif time.time() - self._lv_got > 1.5:
            k, t = "wait", ("<b>" + _hesc(TR("⏳ EN ATTENTE DU SON")) + "</b> · " + _hesc(TR(
                "le poste SDR tourne mais aucun son n'arrive encore (récepteur A sur un micro FM ? squelch fermé ?).")))
        else:
            mic = e.mic_at(e.a) if e.a is not None else None
            n = len(self.lv_keys)
            k, t = "on", ("<b>" + _hesc(TR("● EN DIRECT")) + "</b> · " + _hesc(TR(
                "ce que reçoit le SDR sur {} ({} MHz), passé à l'instant dans {} modèle(s) coché(s) à gauche").format(
                (mic.get("name") or "?") if mic else TR("A"), f"{e.a:.3f}", n)) + " · " + _hesc(
                TR("🧪 simulé (SDR démo)") if e.kind() == "demo" else TR("📡 vrai SDR")))
        mt = TR("🔊 Remettre le son") if getattr(self.owner, "sdr_muted", False) else TR("🔇 Couper le son")
        if self.lv_mute.text() != mt:
            self.lv_mute.setText(mt)
        key = (k, t)
        if key == self._lv_head_k:
            return
        self._lv_head_k = key
        fg, bg = self.LV_HEAD[k]
        self.lv_head.setStyleSheet(f"QFrame#lv_head {{ border: 1px solid {fg}; border-radius: 8px; background: {bg}; }}")
        self.lv_live.setText(f"<span style='color:{fg}; font-size: 15px'>{t}</span>")
        self.lv_go.setVisible(k == "off")
        self.lv_stop.setVisible(k != "off")
        self.lv_mute.setVisible(k != "off")

    def _smooth(self, key, f, db, a=0.45):
        """FFT lissée d'une image à l'autre (moyenne glissante en dB) : la courbe bouge en douceur au lieu de sauter."""
        sm = self.__dict__.setdefault("_fft_sm", {})
        old = sm.get(key)
        if old is not None and len(old[1]) == len(db) and np.array_equal(old[0], f):
            db = a * db + (1.0 - a) * old[1]
        sm[key] = (f, db)
        return db

    def _live_draw(self, now, heavy=True):
        """8.1 : deux images par seconde au plus, courbes réutilisées, rien de calculé pour un graphe qu'on ne voit pas
        (avant : tout effacé et redessiné, légendes comprises -> ~330 ms par image, l'interface saccadait)."""
        xs = list(self.lv_in)[-40:]                     # ~2 s
        if not xs:
            return
        xin = np.concatenate(xs)
        n2 = len(xin)
        db_in = _lab_db(xin[-24000:])
        self.lv_inh.append((now, db_in))
        t0 = now
        see_lvl, see_lin, see_eq, see_ph, see_fft = (_seen(p) for p in (self.p_lvl, self.p_lin, self.p_leq, self.p_lph,
                                                                        self.p_lfft))
        see_eq, see_ph = see_eq and heavy, see_ph and heavy
        if see_lin:
            th = np.array([a for a, _ in self.lv_inh]) - t0
            _curve(self.p_lin, "in", th, np.array([b for _, b in self.lv_inh]), LAB_COLORS[0], 1.4, "son reçu")
        keys = []
        if see_fft:
            ff = audio_fft_db(xin)
            if ff is not None:
                _curve(self.p_lfft, "in", ff[0], self._smooth("in", ff[0], ff[1]), "#d1d1d6", 1.4, "son reçu")
                keys.append("in")
        rows = []
        ys = {k: np.concatenate(list(self.lv_out[k]))[-n2:] for k in self.lv_keys if self.lv_out[k]}
        xfs = {}
        if (see_eq or see_ph) and ys:                    # EQ / phase : le spectre du son reçu calculé UNE fois
            kk = list(ys)
            m_ = min(len(ys[k]) for k in kk)
            m_ = min(m_, 72000)                          # 1,5 s : assez pour la cohérence, deux fois moins cher
            xfs = dict(zip(kk, xfer_spectrum_many(xin[-m_:], [ys[k][-m_:] for k in kk], fmin=20.0)))
        for i, k in enumerate(self.lv_keys):
            col = LAB_COLORS[i % len(LAB_COLORS)]
            if k not in ys:
                continue
            y = ys[k]
            m = audio_meter(y[-24000:])
            self.lv_hist[k].append((now, m["rms"]))
            nm = compander_card(k)["model"]
            if see_lvl:
                hh = list(self.lv_hist[k])
                _curve(self.p_lvl, k, np.array([a for a, _ in hh]) - t0, np.array([b for _, b in hh]), col, 1.3, nm)
            if see_eq or see_ph:
                xf = xfs.get(k)
                if xf:                                   # seulement là où le son reçu permet de mesurer (cohérence)
                    ix = log_pick(xf["f"], 20.0, 20000.0, 320)
                    if see_eq:
                        _curve(self.p_leq, k, xf["f"][ix], _coh_mask(xf, xf["mag"])[ix], col, 1.2, nm, connect="finite")
                    if see_ph:
                        _curve(self.p_lph, k, xf["f"][ix], _coh_mask(xf, xf["phase"])[ix], col, 1.2, nm,
                               connect="finite")
            if see_fft:
                ff = audio_fft_db(y)
                if ff is not None:
                    _curve(self.p_lfft, k, ff[0], self._smooth(k, ff[0], ff[1]), col, 1.0, nm)
                    keys.append(k)
            rows.append((k, col, (TR(nm), f"{m['rms']:.1f} dBFS", f"{m['peak']:.1f} dBFS", f"{m['rms'] - db_in:+.1f} dB")))
        for p in (self.p_lvl, self.p_leq, self.p_lph):
            _curves_keep(p, self.lv_keys)
        if see_fft:
            _curves_keep(self.p_lfft, keys)
        tb = self.lv_tbl
        if not heavy:
            rows = []                                    # le tableau suit l'EQ (0,6 s) : des chiffres lisibles
        elif tb.rowCount() != len(rows):                   # tableau mis à jour sur place (pas reconstruit)
            tb.setRowCount(len(rows))
        for i, (k, col, vals) in enumerate(rows):
            for j, v_ in enumerate(vals):
                it = tb.item(i, j)
                if it is None:
                    it = QtWidgets.QTableWidgetItem(v_)
                    tb.setItem(i, j, it)
                elif it.text() != v_:
                    it.setText(v_)
                it.setData(Qt.ItemDataRole.UserRole, k)
                if j == 0:
                    it.setForeground(QtGui.QColor(col))
        if heavy and getattr(self, "_lv_cols", None) != len(rows):
            self._lv_cols = len(rows)
            tb.resizeColumnsToContents()
        self.p_lvl.setYRange(-70, 5)                     # niveaux : échelle fixe (un son constant donnait un axe de
        self.p_lin.setYRange(-70, 5)                     # « 13.5190 » qui zoomait sur des millièmes de dB)
        self._stereo_draw(now)

    def _stereo_draw(self, now):
        """8.1 (Clément : « affecter le générateur à un IEM stéréo ») : gauche / droite du son reçu et leur écart."""
        st = [x for x in self.lv_st if now - x[0] < 0.6]
        if not st:
            txt = TR("Stéréo : pas de son stéréo reçu (écoute en mono). Pour un IEM / FM stéréo : réglage d'écoute « Ear "
                     "monitor analogique stéréo ».")
        else:
            a = np.concatenate([x[1] for x in st])[-24000:]
            pil = any(x[2] for x in st)
            dl, dr = _lab_db(a[:, 0]), _lab_db(a[:, 1])
            self.lv_sth.append((now, dl, dr, pil))
            if not pil:
                txt = TR("Stéréo : pas de pilote 19 kHz -> son MONO (G = D). Signal mono, ou trop faible pour la stéréo.")
            else:
                gap = dl - dr
                txt = TR("Stéréo (pilote 19 kHz vu) : gauche {} · droite {} · écart {}").format(
                    f"<b>{dl:.1f} dBFS</b>", f"<b>{dr:.1f} dBFS</b>", f"<b>{gap:+.1f} dB</b>")
                if abs(gap) >= 10:
                    txt += " · " + TR("son d'un seul côté : séparation ≈ {} dB").format(f"<b>{abs(gap):.0f}</b>")
        if self.lv_stereo.text() != txt:
            self.lv_stereo.setText(txt)
        if self.lv_sth and _seen(self.p_lst):
            h = list(self.lv_sth)
            th = np.array([x[0] for x in h]) - now
            _curve(self.p_lst, "L", th, np.array([x[1] for x in h]), LAB_COLORS[0], 1.4, "gauche")
            _curve(self.p_lst, "R", th, np.array([x[2] for x in h]), LAB_COLORS[4], 1.4, "droite")

    def web_state(self):
        """8.2.1 : la vue web 🧪 Labo (lecture seule) : provenance et validité, ce qu'on écoute, et en direct le niveau,
        le spectre du son et la stéréo de chaque modèle coché (calculés ici, réduits pour le téléphone)."""
        strip = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()
        e = self._eng()
        badges = {}
        for k in ("chain", "live"):
            b, v = self.badges.get(k), self.valids.get(k)
            badges[k] = dict(prov=b.property("prov") if b is not None else None, prov_txt=b.text() if b is not None else "",
                             valid=v.property("valid") if v is not None else None,
                             valid_txt=v.text() if v is not None and v.property("valid") else "")
        src = strip(self.src_bars["live"][1].text()) if "live" in self.src_bars else ""
        if e is None or e.worker is None:
            return dict(on=False, badges=badges, src=src,
                        msg=TR("Aucun poste SDR en marche : « 🧪 Simuler (sans matériel) » sur le PC, ou ▶ dans le Récepteur."))
        now = time.time()
        xs = list(self.lv_in)[-40:]
        xin = np.concatenate(xs) if xs else np.zeros(0, dtype=np.float32)
        fin = audio_fft_db(xin, n=160) if len(xin) else None
        models = []
        for i, k in enumerate(self.lv_keys):
            outs = list(self.lv_out.get(k) or [])
            if not outs:
                continue
            y = np.concatenate(outs)[-max(len(xin), 1):]
            m = audio_meter(y[-24000:]) if len(y) >= 4800 else None
            ff = audio_fft_db(y, n=160)
            hh = list(self.lv_hist.get(k) or [])[-150:]
            models.append(dict(name=TR(compander_card(k)["model"]), color=LAB_COLORS[i % len(LAB_COLORS)],
                               t=[round(a - now, 1) for a, _ in hh], lv=[round(float(b), 1) for _, b in hh],
                               rms=None if m is None else round(m["rms"], 1), pk=None if m is None else round(m["peak"], 1),
                               gap=None if m is None or not len(xin) else round(m["rms"] - _lab_db(xin[-24000:]), 1),
                               fft=None if ff is None else [[round(float(v), 1) for v in ff[0]],
                                                            [round(float(v), 1) for v in ff[1]]]))
        sh = list(self.lv_sth)[-150:]
        return dict(on=True, badges=badges, src=src, t=round(now, 2), models=models,
                    fin=None if fin is None else [[round(float(v), 1) for v in fin[0]], [round(float(v), 1) for v in fin[1]]],
                    stereo=dict(t=[round(x[0] - now, 1) for x in sh], l=[round(float(x[1]), 1) for x in sh],
                                r=[round(float(x[2]), 1) for x in sh], txt=strip(self.lv_stereo.text())))

    def live_listen(self):
        e = self._eng()
        it = self.lv_tbl.item(max(0, self.lv_tbl.currentRow()), 0) if self.lv_tbl.rowCount() else None
        key = it.data(Qt.ItemDataRole.UserRole) if it is not None else (self.lv_keys[0] if self.lv_keys else None)
        cur = self.lv_list.currentItem()
        if cur is not None and cur.checkState() == Qt.CheckState.Checked and self.lv_tbl.currentRow() < 0:
            key = cur.data(Qt.ItemDataRole.UserRole)
        if e is None or key is None:
            self.lv_fit.setText(TR("Pas de poste SDR en marche."))
            return False
        e.demod = dict(e.demod, compander=key)
        e._push()
        self.lv_fit.setText(TR("🎧 A écoute maintenant avec : {}").format(TR(COMPANDERS[key]["name"])))
        return True

    def live_fit(self, x=None):
        if x is None:
            xs = list(self.lv_in)
            x = np.concatenate(xs) if xs else np.zeros(0, dtype=np.float32)
        r = stair_fit(x)
        e = self._eng()
        prov = "sim" if (e is None or e.kind() == "demo") else "obs"
        r["prov"] = prov
        secs = len(x) / 48000.0
        st, why = stair_validity(r, _lab_db(x) if len(x) else None, secs)
        r["state"], r["reasons"] = st, why
        self._st_res = (st, why, r)
        self.observed = r if st == "done" else None          # le rapport ne reprend qu'une mesure valable
        if r["ok"]:
            self.lv_fit.setText(TR("{} · pente {} → taux de compression ≈ {}:1 · linéarité R² {}").format(
                TR(PROVENANCE[prov]), f"{r['slope']:.2f}", f"{r['ratio']:.2f}" if r["ratio"] else "—", f"{r['r2']:.3f}"))
        else:
            self.lv_fit.setText("⚠ " + TR(r["why"]))
        self.stair_status()
        if len(x):
            vs_ = lab_validity("stair", prov, dict(state=st, why=why))
            self.set_validity("live", *vs_)
            self.session_save("stair", prov, dict(seconds=round(secs, 1)),
                              dict(ratio=r.get("ratio"), slope=r.get("slope"), r2=r.get("r2"), state=st),
                              " ".join(why), valid=vs_[0])
        return r

    # ------------------------------------------------------------------ ④ modulations
    def _tab_mod(self):
        w = QtWidgets.QWidget()
        v = QtWidgets.QVBoxLayout(w)
        h = QtWidgets.QHBoxLayout()
        self.md_src = audio_button(self.owner, "melody")
        self.md_go = QtWidgets.QPushButton(TR("▶ Comparer les modulations"))
        self.md_go.setToolTip(TR("Fabrique le même son dans les six modulations et montre leurs spectres."))
        self.md_go.clicked.connect(lambda *_: self.mod_run())
        self.md_step = QtWidgets.QComboBox()
        for k, t in LAB_MOD_STEPS:
            self.md_step.addItem(TR(t), k)
        self.md_step.setToolTip(TR("① les noms et ce que l'appli devine ; ② seulement des indices ; ③ quiz : à toi de "
                                   "reconnaître chaque spectre (ordre mélangé)."))
        self.md_step.currentIndexChanged.connect(lambda *_: self._mod_step())
        self.md_a = QtWidgets.QPushButton(TR("📡 Ajouter le signal de A"))
        self.md_a.setToolTip(TR("Le vrai spectre autour du récepteur A du poste SDR, avec ce que l'appli en devine."))
        self.md_a.clicked.connect(lambda *_: self.mod_add_a())
        h.addWidget(QtWidgets.QLabel(TR("Son")))
        h.addWidget(self.md_src)
        h.addWidget(self.md_go)
        h.addWidget(self.md_step)
        h.addWidget(self.md_a)
        h.addStretch(1)
        v.addLayout(h)
        t = QtWidgets.QLabel(TR("Le même son, six façons d'occuper l'air : à quoi chacune ressemble sur un spectre, et ce que "
                                "l'appli en devine (« C'est quoi ce signal ? »)."))
        t.setWordWrap(True)
        v.addWidget(t)
        self.md_grid = QtWidgets.QGridLayout()
        self.md_plots = []
        self.md_ans = []
        for i in range(6):
            p = _lab_plot("—", "kHz", "dBFS")
            self.md_plots.append(p)
            self.md_grid.addWidget(p, 2 * (i // 3), i % 3)
            cb = QtWidgets.QComboBox()
            cb.addItem(TR("— ta réponse —"), "")
            for c_ in MOD_QUIZ_CHOICES:
                cb.addItem(TR(c_), c_)
            cb.setVisible(False)
            self.md_ans.append(cb)
            self.md_grid.addWidget(cb, 2 * (i // 3) + 1, i % 3)
        self.md_aplot = _lab_plot("📡 Signal de A", "kHz", "dBFS")
        self.md_aplot.hide()
        self.md_grid.addWidget(self.md_aplot, 4, 0, 1, 3)
        v.addLayout(self.md_grid, 1)
        q = QtWidgets.QHBoxLayout()
        self.md_check = QtWidgets.QPushButton(TR("✔ Vérifier"))
        self.md_check.clicked.connect(lambda *_: self.mod_check())
        self.md_check.setVisible(False)
        self.md_score = QtWidgets.QLabel("")
        self.md_score.setWordWrap(True)
        self.md_score.setVisible(False)
        q.addWidget(self.md_check)
        q.addWidget(self.md_score, 1)
        v.addLayout(q)
        self.md_info = QtWidgets.QLabel("")
        self.md_info.setWordWrap(True)
        v.addWidget(self.md_info)
        return w

    def mod_run(self, wait=False):
        a = self.md_src.spec
        self._mod_tok = tok = getattr(self, "_mod_tok", 0) + 1
        if wait:
            self._mod_done(lab_modulations(a), None)
            return
        self._busy(True, self.md_go, "▶ Comparer les modulations")
        self.owner.run_heavy(lambda: lab_modulations(a), lambda r, err, tok=tok: (
            self._mod_done(r, err) if tok == self._mod_tok else None), what="Labo SDR")

    def _mod_done(self, rows, err):
        self._busy(False, self.md_go, "▶ Comparer les modulations")
        if err is not None or not rows:
            return
        self.res_mod = rows
        self._md_order = [int(i) for i in np.random.default_rng().permutation(len(rows))]
        self._mod_draw()

    # ------------------------------------------------------------------ ⑤ pannes simulées (SDR démo en direct)
    def _tab_fault(self):
        w = QtWidgets.QWidget()
        v = QtWidgets.QVBoxLayout(w)
        sb = QtWidgets.QGroupBox(TR("🎬 Scénarios guidés"))          # 8.2 : un clic = chaîne réglée + panne + quoi regarder
        sl = QtWidgets.QVBoxLayout(sb)
        self.sc_combo = QtWidgets.QComboBox()
        for sc in LAB_SCENARIOS:
            self.sc_combo.addItem(TR(sc["name"]), sc["key"])
        self.sc_combo.setToolTip(TR("Un scénario règle la chaîne complète (et pose une panne dans le SDR démo s'il est "
                                    "allumé), puis dit quoi regarder et pourquoi."))
        self.sc_go = QtWidgets.QPushButton(TR("▶ Lancer le scénario"))
        self.sc_go.setToolTip(TR("Règle la chaîne complète, pose la panne du scénario dans le SDR démo et dit quoi regarder."))
        self.sc_go.clicked.connect(lambda *_: self.scenario(self.sc_combo.currentData()))
        sl.addLayout(self.owner._row(self.sc_combo, self.sc_go, None))
        self.sc_txt = QtWidgets.QLabel(TR("Choisis un scénario : le labo le joue, tu regardes ce qui change."))
        self.sc_txt.setWordWrap(True)
        self.sc_txt.setTextFormat(Qt.TextFormat.RichText)
        sl.addWidget(self.sc_txt)
        v.addWidget(sb)
        t = QtWidgets.QLabel(TR("Injecte une panne dans le 🧪 SDR démo, en direct, pour voir comment l'appli la détecte "
                                "(ligne « Flux » du Récepteur, alarmes, journal). Tout est marqué SIMULÉ. Rien ne touche un "
                                "vrai SDR."))
        t.setWordWrap(True)
        v.addWidget(t)
        h = QtWidgets.QHBoxLayout()
        h.addWidget(QtWidgets.QLabel(TR("Durée")))
        self.ft_dur = QtWidgets.QSpinBox()
        self.ft_dur.setRange(5, 300)
        self.ft_dur.setValue(30)
        self.ft_dur.setSuffix(" s")
        h.addWidget(self.ft_dur)
        stop = QtWidgets.QPushButton(TR("■ Arrêter la panne"))
        stop.setToolTip(TR("Retire la panne en cours : le SDR démo revient à la normale."))
        self.ft_dur.setToolTip(TR("Combien de temps la panne dure avant de s'arrêter toute seule."))
        stop.clicked.connect(lambda *_: self.fault(None))
        h.addWidget(stop)
        h.addStretch(1)
        v.addLayout(h)
        g = QtWidgets.QGridLayout()
        for i, (k, txt) in enumerate(DEMO_FAULTS):
            b = QtWidgets.QPushButton(TR(txt))
            b.setToolTip(TR(DEMO_FAULT_HELP[k]))
            b.clicked.connect(lambda *_, k=k: self.fault(k))
            g.addWidget(b, i // 2, 2 * (i % 2))
            lab = QtWidgets.QLabel(TR(DEMO_FAULT_HELP[k]))
            lab.setWordWrap(True)
            g.addWidget(lab, i // 2, 2 * (i % 2) + 1)
        v.addLayout(g)
        self.ft_lbl = QtWidgets.QLabel("")
        self.ft_lbl.setWordWrap(True)
        v.addWidget(self.ft_lbl)
        v.addStretch(1)
        return w

    def scenario(self, key, wait=False):
        """Joue un scénario : chaîne complète réglée et calculée, panne posée dans le SDR démo (s'il tourne), texte."""
        sc = next((x for x in LAB_SCENARIOS if x["key"] == key), None)
        if sc is None:
            return None
        c = sc["chain"]
        for combo, val in ((self.ch_tx, c.get("tx_comp", "")), (self.ch_rx, c.get("rx_comp", "")),
                           (self.ch_fault, c.get("fault", "none")), (self.ch_mode, c.get("mode", "wfm"))):
            combo.setCurrentIndex(max(0, combo.findData(val)))
        self.ch_snr.setValue(int(c.get("snr", 40)))
        self.chain_run(wait=wait)
        live = ""
        if sc["live"]:
            if self.owner.sdr_cfg.get("demo") and self._eng() is not None:
                self.fault(sc["live"])
                live = TR("Panne posée dans le SDR démo en direct ({} s).").format(self.ft_dur.value())
            else:
                live = TR("Allume le 🧪 SDR démo et ▶ le poste pour voir aussi l'effet en direct.")
        self.sc_txt.setText(f"<b>{_hesc(TR(sc['name']))}</b><br>{_hesc(TR('À regarder :'))} {_hesc(TR(sc['watch']))}"
                            f"<br>{_hesc(TR('Pourquoi :'))} {_hesc(TR(sc['why']))}" + (f"<br><i>{_hesc(live)}</i>" if live else ""))
        try:
            self.owner.open_sdr_lab("chain")
        except Exception:  # noqa: BLE001
            pass
        return sc

    def fault(self, k):
        o = self.owner
        if k and not o.sdr_cfg.get("demo"):
            self.ft_lbl.setText(TR("Les pannes ne se posent que sur le 🧪 SDR démo : allume-le (menu du mode), puis ▶ dans "
                                   "le Récepteur."))
            return False
        sdr_demo_fault(k, self.ft_dur.value())
        for e_ in (getattr(o, "sdr_engs", None) or {}).values():      # 8.2 : notée dans l'historique du poste
            if e_.running() and e_.kind() == "demo":
                e_._ev("fault", TR(dict(DEMO_FAULTS)[k]) if k else TR("fin"), journal=False)
        o.log_event(dict(name=TR("Labo SDR"), freq=0.0, note=("🧪 " + TR(dict(DEMO_FAULTS)[k])) if k else TR("fin")),
                    0.0, "PANNE SIMULÉE")
        self._fault_refresh()
        return True

    def _fault_refresh(self):
        f = sdr_demo_fault_now()
        e = self._eng()
        q = e.quality() if e is not None else None
        if f:
            self.ft_lbl.setText(TR("🧪 Panne en cours : {} · encore {} s").format(
                TR(dict(DEMO_FAULTS)[f["kind"]]), f"{max(0.0, f['until'] - time.time()):.0f}") +
                ("\n" + TR("Flux : {}").format(q[0]) if q else ""))
        else:
            self.ft_lbl.setText(TR("Aucune panne en cours.") + ("\n" + TR("Flux : {}").format(q[0]) if q else ""))

    def stop(self):
        if getattr(self, "_clive", False):
            self.chain_live(False)
        for p in list(getattr(self, "_detached", {})):
            self.plot_attach(p)
        self._live_on(False)
        if self.fx is not None:
            self.fx.stop()

    # ================================================================== 8.2 : Full Lab v2
    # ---- provenance bien visible (🧪 simulé / 📡 observé) sur chaque panneau
    PROV_STYLE = {"sim": ("#ffb300", "rgba(255,179,0,0.14)"), "obs": ("#30d158", "rgba(48,209,88,0.14)"),
                  "calc": ("#8e8e93", "rgba(142,142,147,0.14)")}

    def _badges_setup(self):
        self.badges = {}
        for key in LAB_KEYS:
            b = QtWidgets.QLabel("")
            b.setToolTip(TR("D'où viennent les résultats de ce panneau : 🧪 simulé (signal fabriqué par l'appli), "
                            "📡 observé (reçu par un vrai SDR) ou 🧮 calculé (formule). Un résultat simulé n'est jamais "
                            "une mesure."))
            self.badges[key] = b
            vl = QtWidgets.QLabel("")                     # 8.2.1 : validité du résultat, à côté de sa provenance
            vl.hide()
            self.valids[key] = vl
            bw = QtWidgets.QWidget()
            bh = QtWidgets.QHBoxLayout(bw)
            bh.setContentsMargins(0, 0, 0, 0)
            bh.setSpacing(4)
            bh.addWidget(b)
            bh.addWidget(vl)
            hb_ = QtWidgets.QPushButton(TR("❓ C'est quoi ?"))  # 8.2.1 : chaque panneau du labo s'explique
            hb_.setToolTip(TR("C'est quoi ce panneau ? (clic : l'explication complète)") + "\n\n"
                           + panel_help_tip("lab:" + key, TR))
            hb_.clicked.connect(lambda *_, k=key: show_panel_help(self.owner, "lab:" + k))
            bh.addWidget(hb_)
            self.help_btns[key] = hb_
            w = self.panels[key]
            rb = QtWidgets.QPushButton("")
            rb.setToolTip(TR("Remet dans ce panneau les graphes que tu as masqués (clic droit sur un graphe › ✕ Masquer)."))
            rb.setStyleSheet("QPushButton { color: #ffb300; font-weight: 600; }")
            rb.clicked.connect(lambda *_, k=key: self.panel_restore(k))
            rb.hide()
            self.restore_btns[key] = rb
            gb = None
            if key in self._grids:
                gb = QtWidgets.QPushButton(TR("📊 Graphes…"))
                gb.setToolTip(TR("Choisir quels graphes ce panneau montre, dans quel ordre et sur combien de colonnes."))
                gb.clicked.connect(lambda *_, k=key: self.open_graphs(k))
                self.graph_btns[key] = gb
            try:
                if key == "chain":
                    self._top.insertWidget(0, bw)
                    self._top.insertWidget(1, rb)
                    self._top.insertWidget(2, gb)
                elif key in ("cmp", "live"):
                    lay_ = w.findChild(QtWidgets.QSplitter).widget(0).layout()
                    lay_.insertWidget(0, bw)
                    lay_.insertWidget(1, rb)
                    lay_.insertWidget(2, gb)
                else:
                    w.layout().insertWidget(0, bw)
                    w.layout().insertWidget(1, rb)
            except Exception:  # noqa: BLE001
                pass
            self.set_prov(key, "sim")

    def set_prov(self, key, prov):
        b = getattr(self, "badges", {}).get(key)
        if b is None:
            return
        c, bg = self.PROV_STYLE.get(prov, self.PROV_STYLE["sim"])
        b.setText(TR(PROVENANCE.get(prov, PROVENANCE["sim"])).upper())
        b.setStyleSheet(f"QLabel {{ color: {c}; background: {bg}; border: 1px solid {c}; border-radius: 6px; "
                        f"padding: 2px 8px; font-weight: 600; }}")
        b.setProperty("prov", prov)

    VALID_STYLE = {"ok": "#30d158", "ref": "#ffd60a", "partial": "#ff9f0a", "invalid": "#ff453a"}

    def set_validity(self, key, state, why=()):
        """8.2.1 : « ✔ complet », « ⚠ sans référence », « ⚠ incomplet » ou « ✕ non valable », raisons en bulle."""
        vl = getattr(self, "valids", {}).get(key)
        if vl is None:
            return
        if state not in LAB_VALIDITY:
            vl.hide()
            vl.setProperty("valid", None)
            return
        lab, tip = LAB_VALIDITY[state]
        c = self.VALID_STYLE[state]
        vl.setText(TR(lab))
        vl.setToolTip(TR(tip) + ("\n\n" + "\n".join("• " + TR(x) for x in why) if why else ""))
        vl.setStyleSheet(f"QLabel {{ color: {c}; border: 1px solid {c}; border-radius: 6px; padding: 2px 6px; }}")
        vl.setProperty("valid", state)
        vl.show()

    # ---- aide, focus et export de chaque graphe
    def _plot_title(self, p):
        if p in getattr(self, "md_plots", []) or p is getattr(self, "md_aplot", None):
            return "Spectre d'une modulation"
        t = p.objectName()[4:] if p.objectName().startswith("lab:") else ""
        return t if t in LAB_PLOT_HELP else re.sub(r"<[^>]+>", "", p.getPlotItem().titleLabel.text or "")

    def plot_help_text(self, p):
        h = lab_plot_help(self._plot_title(p), TR)
        if not h:
            return None
        return (TR("Ce que montre ce graphe : {}").format(h["shows"]) + "\n" +
                TR("On peut en déduire : {}").format(h["can"]) + "\n" + TR("On ne peut PAS en déduire : {}").format(h["cannot"]))

    def plot_help(self, p):
        txt = self.plot_help_text(p) or TR("Pas d'explication pour ce graphe.")
        box = QtWidgets.QMessageBox(QtWidgets.QMessageBox.Icon.Information, TR("❓ Que montre ce graphe ?"), txt,
                                    QtWidgets.QMessageBox.StandardButton.Ok, p.window())
        box.setWindowModality(Qt.WindowModality.NonModal)
        box.show()
        self._help_box = box
        return txt

    def _plot_menu(self, p, full=True):
        vb = p.getPlotItem().vb
        vb.menu.addSeparator()
        vb.menu.addAction(TR("❓ Que montre ce graphe ?")).triggered.connect(lambda *_, p=p: self.plot_help(p))
        if full:
            vb.menu.addAction(TR("🔍 Agrandir ce graphe (focus)")).triggered.connect(lambda *_, p=p: self.plot_focus(p))
            vb.menu.addAction(TR("📊 Choisir les graphes et leur place…")).triggered.connect(
                lambda *_, p=p: self.open_graphs(self._panel_of(p)))
        vb.menu.addAction(TR("💾 Exporter ce graphe (PNG)")).triggered.connect(lambda *_, p=p: self.plot_export(p))
        tip = self.plot_help_text(p)
        if tip:
            p.setToolTip((p.toolTip() + "\n\n" if p.toolTip() else "") + tip)
        if full:
            try:
                p.scene().sigMouseClicked.connect(lambda ev, p=p: ev.double() and self.plot_focus(p))
            except Exception:  # noqa: BLE001
                pass
            self._more_btn(p)

    def _more_btn(self, p):
        """8.2.1 (audit : « que le focus, l'export et l'aide restent découvrables ») : un petit « ⋯ » dans le coin de
        chaque graphe, le même menu que le clic droit (qu'on ne devine pas)."""
        b = QtWidgets.QToolButton(p)
        b.setText("⋯")
        b.setAutoRaise(True)
        b.setFixedSize(22, 18)
        b.setCursor(Qt.CursorShape.PointingHandCursor)
        b.setToolTip(TR("Ce graphe : l'agrandir, l'exporter, savoir ce qu'il montre, choisir les graphes du panneau… "
                        "(aussi : clic droit, double-clic = agrandir)."))
        b.setStyleSheet("QToolButton { color: #c7c7cc; background: rgba(20,20,24,170); border: 1px solid "
                        "rgba(255,255,255,40); border-radius: 4px; padding: 0; } QToolButton:hover { color: white; "
                        "background: #0a84ff; } QToolButton::menu-indicator { image: none; width: 0; }")
        m = QtWidgets.QMenu(b)

        def fill(m=m, p=p):
            m.clear()
            focused = any(v[0] is p for v in self._focus.values())
            m.addAction(TR("🔍 Revoir tous les graphes") if focused else TR("🔍 Agrandir ce graphe (focus)")).triggered.connect(
                lambda *_: self.plot_focus(p))
            m.addAction(TR("❓ Que montre ce graphe ?")).triggered.connect(lambda *_: self.plot_help(p))
            m.addAction(TR("💾 Exporter ce graphe (PNG)")).triggered.connect(lambda *_: self.plot_export(p))
            cur = getattr(p, "_tsm_filt", None) or ("0", "0")
            sm_ = m.addMenu(TR("〰 Lissage de la courbe"))
            sm_.setToolTipsVisible(True)
            for k_, _v, t_ in TRACE_SMOOTH:
                a_ = sm_.addAction(TR(t_))
                a_.setCheckable(True)
                a_.setChecked(cur[0] == k_)
                a_.setToolTip(TR("Moyenne glissante le long de l'axe : enlève le « poil », aplatit un peu les pics étroits."))
                a_.triggered.connect(lambda *_, k_=k_: self.plot_filter(p, k_, None))
            av_ = m.addMenu(TR("≈ Moyenne d'une image à l'autre"))
            av_.setToolTipsVisible(True)
            for k_, _v, t_ in TRACE_AVG:
                a_ = av_.addAction(TR(t_))
                a_.setCheckable(True)
                a_.setChecked(cur[1] == k_)
                a_.setToolTip(TR("La courbe bouge en douceur ; un signal bref compte moins. Sans effet sur une courbe qui "
                                 "défile dans le temps."))
                a_.triggered.connect(lambda *_, k_=k_: self.plot_filter(p, None, k_))
            m.addSeparator()
            m.addAction(TR("⧉ Détacher ce graphe (fenêtre)")).triggered.connect(lambda *_: self.plot_detach(p))
            m.addAction(TR("✕ Masquer ce graphe")).triggered.connect(lambda *_: self.plot_hide(p))
            if self._panel_of(p) in self._grids:
                m.addAction(TR("📊 Choisir les graphes et leur place…")).triggered.connect(
                    lambda *_: self.open_graphs(self._panel_of(p)))
        m.aboutToShow.connect(fill)
        b.setMenu(m)
        b.setPopupMode(QtWidgets.QToolButton.ToolButtonPopupMode.InstantPopup)
        p._tsm_more = b
        b.move(max(0, p.width() - b.width() - 4), 3)
        b.show()
        hb = QtWidgets.QToolButton(p)                 # 8.2.1 (Clément : « tout expliqué, même I et Q ») : « ❓ » visible
        hb.setText("❓")                              # sur chaque graphe, plus besoin de passer par « ⋯ »
        hb.setAutoRaise(True)
        hb.setFixedSize(22, 18)
        hb.setCursor(Qt.CursorShape.PointingHandCursor)
        hb.setToolTip(TR("Que montre ce graphe ? Ce qu'on peut en déduire, et ce qu'on ne peut PAS en déduire."))
        hb.setStyleSheet(b.styleSheet())
        hb.clicked.connect(lambda *_, p=p: self.plot_help(p))
        p._tsm_hbtn = hb
        hb.move(max(0, p.width() - b.width() - hb.width() - 8), 3)
        hb.show()
        return b

    def plot_filter(self, p, smooth=None, avg=None):
        """8.2.1 : lissage / moyenne d'un graphe, retenus dans la config (sdr_cfg « lab_filters », par titre de graphe)."""
        cur = list(getattr(p, "_tsm_filt", None) or ("0", "0"))
        if smooth is not None:
            cur[0] = smooth
        if avg is not None:
            cur[1] = avg
        p._tsm_filt = tuple(cur) if tuple(cur) != ("0", "0") else None
        p.getPlotItem().__dict__.pop("_tsm_fst", None)
        d = dict(self.owner.sdr_cfg.get("lab_filters") or {})
        key = getattr(p, "_tsm_title", "")
        if p._tsm_filt:
            d[key] = list(p._tsm_filt)
        else:
            d.pop(key, None)
        self.owner.sdr_cfg["lab_filters"] = trace_filter_norm(d)

    def apply_filters(self):
        """Relit les lissages / moyennes retenus (au démarrage du labo)."""
        d = trace_filter_norm(self.owner.sdr_cfg.get("lab_filters"))
        for p in [p for w in self.panels.values() for p in w.findChildren(pg.PlotWidget)]:
            v = d.get(getattr(p, "_tsm_title", ""))
            p._tsm_filt = tuple(v) if v else None

    def _grid_stretch(self, panel):
        """Parts égales pour les lignes / colonnes qui ont un graphe visible, 0 pour les autres : un focus agrandit le
        graphe, et au retour chacun reprend la même place (Clément : « quand on focus et revient, ça reste plus gros »)."""
        for g in panel.findChildren(QtWidgets.QGridLayout):
            rows, cols = set(), set()
            for i in range(g.count()):
                w = g.itemAt(i).widget()
                if w is not None and not w.isHidden():
                    r, c, rs, cs = g.getItemPosition(i)
                    rows.update(range(r, r + rs))
                    cols.update(range(c, c + cs))
            for r in range(g.rowCount()):
                g.setRowStretch(r, 1 if r in rows else 0)
            for c in range(g.columnCount()):
                g.setColumnStretch(c, 1 if c in cols else 0)

    def plot_focus(self, p):
        """Double-clic (ou menu) : ce graphe prend toute la place de son panneau ; encore une fois = tout revient."""
        panel = next((w for w in self.panels.values() if w.isAncestorOf(p)), None)
        if panel is None:
            return False
        cur = self._focus.get(id(panel))
        if cur is not None:
            for q in cur[1]:
                q.show()
            self._focus.pop(id(panel), None)
            self._grid_stretch(panel)
            if cur[0] is p:
                self.owner.set_status(TR("Tous les graphes du panneau sont revenus."))
                return False
        hidden = [q for q in panel.findChildren(pg.PlotWidget) if q is not p and q.isVisible()]
        for q in hidden:
            q.hide()
        self._focus[id(panel)] = (p, hidden)
        self._grid_stretch(panel)
        self.owner.set_status(TR("Focus : double-clic sur le graphe (ou clic droit) pour revoir les autres."))
        return True

    def plot_export(self, p, path=None):
        d = Path(self.owner.log_dir) / "rapports"
        try:
            d.mkdir(parents=True, exist_ok=True)
            nm = re.sub(r"[^\w-]+", "_", self._plot_title(p))[:40].strip("_") or "graphe"
            path = path or str(d / f"labo_{nm}_{datetime.now():%Y%m%d_%H%M%S}.png")
            ok = p.grab().save(path)
        except OSError:
            ok = False
        self.owner.set_status(TR("💾 Graphe enregistré : {}").format(path) if ok else TR("⚠ Image impossible à enregistrer."))
        return path if ok else None

    # ---- sessions du labo (JSON dans <journaux>/labo/)
    def _sess_dir(self):
        return Path(self.owner.log_dir) / "labo"

    def session_save(self, kind, prov, params, metrics, note="", valid=None):
        doc = lab_session_doc(kind, prov, params, metrics, time.time(), note, valid)
        try:
            d = self._sess_dir()
            d.mkdir(parents=True, exist_ok=True)
            path = str(d / f"{datetime.now():%Y%m%d_%H%M%S_%f}_{kind}.json")
            write_atomic(path, json.dumps(doc, ensure_ascii=False, indent=1, default=float))
        except (OSError, TypeError, ValueError):
            return None
        if getattr(self, "_sess_win", None) is not None and self._sess_win.isVisible():
            self.sessions_fill()
        return path

    def sessions_load(self):
        out = []
        d = self._sess_dir()
        if not d.is_dir():
            return out
        for f in sorted(d.glob("*.json"), reverse=True)[:300]:
            try:
                doc = json.loads(f.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            if lab_session_ok(doc):
                out.append((str(f), doc))
        return out

    def _sess_label(self, doc):
        t = datetime.fromtimestamp(doc.get("t") or 0)
        m = doc.get("metrics") or {}
        extra = ""
        if doc["kind"] == "stair":
            extra = (f" · {m.get('ratio'):.2f}:1" if m.get("ratio") else "") + " · " + TR(STAIR_STATES.get(m.get("state"), ""))
        elif isinstance(m, dict):
            extra = " · " + TR("{} modèle(s)").format(len(m))
        vd_ = doc.get("valid")
        if vd_ in LAB_VALIDITY and vd_ != "ok":                 # 8.2.1 : validité dans la liste des sessions
            extra += " · " + TR(LAB_VALIDITY[vd_][0])
        return f"{t:%d/%m %H:%M:%S} · {TR(LAB_SESSION_KINDS[doc['kind']])} · {TR(PROVENANCE[doc['prov']])}{extra}" + (
            f" · {doc['note'][:60]}" if doc.get("note") else "")

    def open_sessions(self):
        w = getattr(self, "_sess_win", None)
        if w is None:
            w = QtWidgets.QWidget(None, Qt.WindowType.Window)
            w.setWindowTitle(TR("🗂 Sessions du labo"))
            v = QtWidgets.QVBoxLayout(w)
            t = QtWidgets.QLabel(TR("Chaque comparaison et chaque mesure à l'escalier est gardée ici (conditions + résultats "
                                    "chiffrés). Choisis-en deux du même genre pour voir ce qui a changé."))
            t.setWordWrap(True)
            v.addWidget(t)
            self.ss_list = QtWidgets.QListWidget()
            self.ss_list.setSelectionMode(QtWidgets.QAbstractItemView.SelectionMode.ExtendedSelection)
            self.ss_list.itemSelectionChanged.connect(lambda *_: self.sessions_compare())
            v.addWidget(self.ss_list, 1)
            row = QtWidgets.QHBoxLayout()
            for txt, fn, tip in (("⚖ Comparer les 2 choisies", lambda: self.sessions_compare(), "Écarts entre les deux sessions."),
                                 ("💾 Exporter (CSV)", lambda: self.sessions_export(), "Les sessions choisies (ou toutes) en CSV."),
                                 ("📁 Dossier", lambda: QtGui.QDesktopServices.openUrl(QtCore.QUrl.fromLocalFile(str(self._sess_dir()))),
                                  "Ouvre le dossier des sessions."),
                                 ("🗑 Supprimer", lambda: self.sessions_delete(), "Efface les sessions choisies.")):
                b = QtWidgets.QPushButton(TR(txt))
                b.setToolTip(TR(tip))
                b.clicked.connect(lambda *_, fn=fn: fn())
                row.addWidget(b)
            v.addLayout(row)
            self.ss_tbl = QtWidgets.QTableWidget(0, 6)
            self.ss_tbl.setHorizontalHeaderLabels([TR(x) for x in ("Modèle", "Mesure", "A", "B", "B − A", "Unité")])
            self.ss_tbl.verticalHeader().setVisible(False)
            self.ss_tbl.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
            v.addWidget(self.ss_tbl, 1)
            self.ss_msg = QtWidgets.QLabel(TR("Un écart dit seulement ce qui a changé, pas lequel est « juste »."))
            self.ss_msg.setWordWrap(True)
            v.addWidget(self.ss_msg)
            w.resize(760, 560)
            fit_dialog(w, 760, 560)
            self._sess_win = w
        self.sessions_fill()
        w.show()
        w.raise_()
        return w

    def sessions_fill(self):
        lw = self.ss_list
        lw.blockSignals(True)
        lw.clear()
        for path, doc in self.sessions_load():
            it = QtWidgets.QListWidgetItem(self._sess_label(doc))
            it.setData(Qt.ItemDataRole.UserRole, path)
            lw.addItem(it)
        lw.blockSignals(False)

    def _sess_sel(self):
        lw = getattr(self, "ss_list", None)
        if lw is None:
            return []
        out = []
        for it in lw.selectedItems():
            try:
                out.append((it.data(Qt.ItemDataRole.UserRole),
                            json.loads(Path(it.data(Qt.ItemDataRole.UserRole)).read_text(encoding="utf-8"))))
            except (OSError, ValueError):
                pass
        return out

    def sessions_compare(self, a=None, b=None):
        if a is None or b is None:
            sel = self._sess_sel()
            if len(sel) != 2:
                if hasattr(self, "ss_msg"):
                    self.ss_msg.setText(TR("Choisis exactement 2 sessions du même genre."))
                return None
            b, a = sel[0][1], sel[1][1]                  # la liste va du plus récent au plus ancien : A = l'ancienne
        rows = lab_session_diff(a, b)
        if hasattr(self, "ss_tbl"):
            t = self.ss_tbl
            t.setRowCount(0)
            for i, r in enumerate(rows):
                t.insertRow(i)
                for j, v_ in enumerate(r):
                    if j == 0 and v_ != "—":
                        v_ = TR(compander_card(v_)["model"]) if compander_card(v_) else v_
                    elif j == 1:
                        v_ = TR(v_)
                    elif isinstance(v_, float):
                        v_ = f"{v_:+.2f}" if j == 4 else f"{v_:.2f}"
                    t.setItem(i, j, QtWidgets.QTableWidgetItem("—" if v_ is None else str(v_)))
            t.resizeColumnsToContents()
            if a.get("kind") != b.get("kind"):
                self.ss_msg.setText(TR("Ces deux sessions ne sont pas du même genre : rien à comparer."))
            else:
                notes = [TR("⚠ Provenances différentes ({} / {}) : un simulé n'est pas une mesure.").format(
                    TR(PROVENANCE[a["prov"]]), TR(PROVENANCE[b["prov"]]))] if a["prov"] != b["prov"] else []
                if a.get("ver") != b.get("ver"):
                    notes.append(TR("⚠ Versions des modèles différentes ({} / {}).").format(a.get("ver"), b.get("ver")))
                bad_ = [d_ for d_ in (a, b) if d_.get("valid") in ("partial", "invalid")]
                if bad_:                                    # 8.2.1 : une session incomplète / non valable
                    notes.append(TR("⚠ Au moins une des deux sessions est « {} » : l'écart peut venir de là.").format(
                        TR(LAB_VALIDITY[bad_[0]["valid"]][0])))
                self.ss_msg.setText(" ".join(notes) or TR("Un écart dit seulement ce qui a changé, pas lequel est « juste »."))
        return rows

    def sessions_export(self, path=None):
        sel = self._sess_sel() or self.sessions_load()
        d = self._sess_dir()
        try:
            d.mkdir(parents=True, exist_ok=True)
            path = path or str(d / f"sessions_{datetime.now():%Y%m%d_%H%M%S}.csv")
            buf = io.StringIO()
            wr = csv.writer(buf, delimiter=";")
            wr.writerow(["date", "genre", "provenance", "version", "modele", "mesure", "valeur", "note"])
            for _p, doc in sel:
                dt = f"{datetime.fromtimestamp(doc.get('t') or 0):%Y-%m-%d %H:%M:%S}"
                m = doc.get("metrics") or {}
                items = [("—", k, v) for k, v in m.items() if not isinstance(v, dict)] + \
                        [(k, k2, v2) for k, v in m.items() if isinstance(v, dict) for k2, v2 in v.items()]
                for mod, k, v in items:
                    wr.writerow([dt, doc["kind"], doc["prov"], doc.get("ver", ""), mod, k, v, doc.get("note", "")])
            write_atomic(path, buf.getvalue())
        except OSError as e:
            if hasattr(self, "ss_msg"):
                self.ss_msg.setText(TR("⚠ Export impossible : {}").format(e))
            return None
        if hasattr(self, "ss_msg"):
            self.ss_msg.setText(TR("💾 Exporté : {}").format(path))
        return path

    def sessions_delete(self):
        for path, _doc in self._sess_sel():
            try:
                os.remove(path)
            except OSError:
                pass
        self.sessions_fill()

    # ---- comparaison détaillée (grande fenêtre synchronisée)
    def cmp_detail(self, res=None):
        res = res or self.res_cmp
        if not res or not res.get("rows"):
            self.cm_msg.setText(TR("Compare d'abord (▶ Comparer)."))
            return None
        old = getattr(self, "_detail", None)
        if old is not None:
            old.close()
            old.deleteLater()
        real = "xin" not in res["rows"][0]               # son reçu (sinon : signaux de test de la comparaison)
        w = QtWidgets.QWidget(None, Qt.WindowType.Window)
        w.setWindowTitle(TR("🔍 Comparaison détaillée des compandeurs"))
        v = QtWidgets.QVBoxLayout(w)
        top = QtWidgets.QHBoxLayout()
        bd = QtWidgets.QLabel("")
        top.addWidget(bd)
        prov = res.get("meta", {}).get("prov") or "sim"
        c, bg = self.PROV_STYLE.get(prov, self.PROV_STYLE["sim"])
        bd.setText(TR(PROVENANCE[prov]).upper())
        bd.setStyleSheet(f"color:{c}; background:{bg}; border:1px solid {c}; border-radius:6px; padding:2px 8px; "
                         "font-weight:600;")
        meta = res.get("meta", {})
        info = QtWidgets.QLabel(TR("Son reçu, {} s · chaque modèle appliqué au même son (sans le son d'origine, on voit ce "
                                   "qu'il en fait, pas lequel est juste).").format(f"{meta.get('seconds', 0):.1f}") if real else
                                TR("Mêmes signaux et mêmes mesures pour tous les modèles · modèles {}").format(CMP_MODEL_VER))
        info.setWordWrap(True)
        top.addWidget(info, 1)
        v.addLayout(top)
        chk_row = QtWidgets.QHBoxLayout()
        chk_row.addWidget(QtWidgets.QLabel(TR("Afficher :")))
        w.chks = []
        for i, row in enumerate(res["rows"]):
            cb = QtWidgets.QCheckBox(TR(row["card"]["model"]))
            cb.setChecked(True)
            cb.setStyleSheet(f"color: {LAB_COLORS[i % len(LAB_COLORS)]}; font-weight: 600;")
            cb.toggled.connect(lambda *_: self._detail_draw())
            chk_row.addWidget(cb)
            w.chks.append(cb)
        chk_row.addStretch(1)
        v.addLayout(chk_row)
        grid = QtWidgets.QGridLayout()
        if real:
            titles = (("Niveau de chaque modèle", "s", "dBFS"), ("Son reçu (avant expanseur)", "s", "dBFS"),
                      ("EQ en direct", "Hz", "dB"), ("Phase en direct", "Hz", "degrés"))
        else:
            titles = (("Transfert du récepteur", "entrée dBFS", "sortie dBFS"), ("Saut −30 → −10 → −30 dBFS", "s", "dBFS"),
                      ("EQ de la chaîne", "Hz", "dB"), ("Phase (retard retiré)", "Hz", "degrés"))
        w.plots = []
        for i, (tt, xl, yl) in enumerate(titles):
            p = _lab_plot(tt, xl, yl)
            p.setObjectName("lab:" + tt)
            p.setMinimumSize(300, 220)
            if i >= 2:
                _log_hz(p)
            self._plot_menu(p, full=False)
            grid.addWidget(p, i // 2, i % 2)
            w.plots.append(p)
        w.plots[3].setXLink(w.plots[2])                      # EQ et phase : même zoom en fréquence
        if real:
            w.plots[1].setXLink(w.plots[0])                  # niveau et son reçu : même instant
        v.addLayout(grid, 1)
        cols = (("Modèle", None, ""),) + ((("Niveau", "out", "dBFS"), ("Crête", "pk", "dBFS"), ("Dynamique", "dyn", "dB"),
                                            ("Écart au son reçu", "gain", "dB"))
                                           if real else tuple((lab, k, u) for k, lab, u in LAB_DIFF_KEYS))
        tb = QtWidgets.QTableWidget(len(res["rows"]), len(cols))
        tb.setHorizontalHeaderLabels([TR(c_[0]) + (" (" + c_[2] + ")" if c_[2] else "") for c_ in cols])
        tb.verticalHeader().setVisible(False)
        tb.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        for i, row in enumerate(res["rows"]):
            m = dict(row["m"], slope=row.get("slope"))
            for j, (_lab, k, _u) in enumerate(cols):
                if k is None:
                    it = QtWidgets.QTableWidgetItem(TR(row["card"]["model"]))
                    it.setForeground(QtGui.QColor(LAB_COLORS[i % len(LAB_COLORS)]))
                else:
                    val = m.get(k)
                    it = QtWidgets.QTableWidgetItem("—" if val is None else f"{val:.2f}")
                tb.setItem(i, j, it)
        tb.resizeColumnsToContents()
        tb.setMaximumHeight(60 + 28 * len(res["rows"]))
        v.addWidget(tb)
        w.tbl, w.res, w.real = tb, res, real
        self._detail = w
        self._detail_draw()
        w.resize(1100, 760)
        fit_dialog(w, 1100, 760)
        w.show()
        w.raise_()
        return w

    def _detail_draw(self):
        w = getattr(self, "_detail", None)
        if w is None:
            return
        res = w.res
        for p in w.plots:
            p.clear()
        for i, (row, cb) in enumerate(zip(res["rows"], w.chks)):
            if not cb.isChecked():
                continue
            col = LAB_COLORS[i % len(LAB_COLORS)]
            nm = TR(row["card"]["model"])
            pen = pg.mkPen(col, width=2.0)
            if w.real:
                w.plots[0].plot(row["te"], row["env_out"][:len(row["te"])], pen=pen, name=nm)
            else:
                w.plots[0].plot(row["xin"], row["rx"], pen=pen, name=nm)
                th = comp_curve(row["key"], "rx")
                if th is not None:
                    w.plots[0].plot(th[0], th[1], pen=pg.mkPen(col, width=1, style=Qt.PenStyle.DashLine))
                w.plots[1].plot(row["transient"]["t"], row["transient"]["env"], pen=pen, name=nm)
            fq = row.get("freq")
            if fq:
                w.plots[2].plot(fq["f"], _coh_mask(fq, fq["mag"]), pen=pen, name=nm, connect="finite")
                w.plots[3].plot(fq["f"], _coh_mask(fq, fq["phase"]), pen=pen, name=nm, connect="finite")
        if w.real:
            w.plots[1].plot(res["te"], res["env_src"][:len(res["te"])], pen=pg.mkPen(LAB_COLORS[0], width=1.6),
                            name=TR("son reçu"))
            w.plots[0].setYRange(-80, 5)
            w.plots[1].setYRange(-80, 5)
        else:
            w.plots[0].plot([-60, 0], [-60, 0], pen=pg.mkPen("#8e8e93", width=1, style=Qt.PenStyle.DotLine))
            w.plots[0].setYRange(-90, 10)
            w.plots[1].setYRange(-60, 0)
        w.plots[2].setYRange(-24, 12)
        w.plots[3].setYRange(-180, 180)

    # ---- sources réelles : chaîne complète sur l'IQ du poste SDR ou d'un enregistrement
    def chain_real(self, secs=1.0, wait=False):
        e = self._eng()
        if e is None or e.worker is None or e.a is None:
            self.ch_res.setText(TR("Pas de poste SDR en marche : démarre-le (▶ dans le Récepteur) et cale A sur un micro."))
            return False
        wk = e.worker
        g = dict(parts=[], n=0, want=int(wk.rate * secs), done=False, center=wk.center, rate=wk.rate)
        wk.iq_grab = g
        self._grab = (g, e)
        self.ch_res.setText(TR("⏳ Capture de {} s d'IQ autour de A…").format(f"{secs:g}"))
        if wait:
            t0 = time.time()
            while not g["done"] and time.time() - t0 < 10:
                QtWidgets.QApplication.processEvents()
                time.sleep(0.02)
            return self._grab_check(wait=True)
        QtCore.QTimer.singleShot(100, self._grab_check)
        return True

    def _grab_check(self, wait=False):
        gr = getattr(self, "_grab", None)
        if gr is None:
            return False
        g, e = gr
        if not g["done"]:
            if e.worker is None or e.worker.iq_grab is not g:
                self._grab = None
                self.ch_res.setText(TR("⚠ Capture interrompue : le poste SDR s'est arrêté."))
                return False
            QtCore.QTimer.singleShot(100, self._grab_check)
            return True
        self._grab = None
        iq = np.concatenate(g["parts"]) if g["parts"] else np.zeros(0, dtype=np.complex64)
        dem = e.demod or {}
        args = dict(iq=iq, fs=g["rate"], f_off=e.a * 1e6 - g["center"], mode=dem.get("mode", "wfm"),
                    dev=dem.get("dev"), rx_comp=dem.get("compander") or None, deemph_us=float(dem.get("deemph") or 0.0))
        self._real_src = TR("poste SDR, A = {} MHz").format(f"{e.a:.4f}")
        self._real_prov = "sim" if e.kind() == "demo" else "obs"
        return self._chain_real_go(args, wait)

    def chain_file(self, path=None, secs=1.0, f_mhz=None, wait=False):
        """Chaîne complète sur un enregistrement IQ SigMF (⏺ du temps réel, incident…)."""
        if path is None:
            path, _ = QtWidgets.QFileDialog.getOpenFileName(self.panels["chain"], TR("Enregistrement IQ"),
                                                            str(Path(self.owner.log_dir)),
                                                            "SigMF (*.sigmf-meta *.sigmf-data)")
            if not path:
                return False
        base = re.sub(r"\.sigmf-(meta|data)(\.part)?$", "", path)
        try:
            with open(base + ".sigmf-meta", encoding="utf-8") as fm:
                info = sigmf_info(json.load(fm))
            nb = IQ_BYTES[info["dtype"]]
            with open(base + ".sigmf-data", "rb") as fd:
                raw = fd.read(int(info["rate"] * secs) * nb)
            iq = np.asarray(iq_decode(info["dtype"], raw), dtype=np.complex64)
        except (OSError, ValueError, KeyError) as ex:
            self.ch_res.setText(TR("⚠ Lecture impossible : {}").format(ex))
            return False
        if len(iq) < int(info["rate"] * 0.05):
            self.ch_res.setText(TR("⚠ Enregistrement trop court."))
            return False
        if f_mhz is not None:
            f_off = f_mhz * 1e6 - info["center"]
        else:                                             # le signal le plus fort (hors continu au centre)
            nfft = 8192
            avg, _mx = rt_frames(iq[: (len(iq) // nfft) * nfft], nfft)
            Fo = (np.arange(nfft) - nfft // 2) * (info["rate"] / nfft)
            avg = np.where(np.abs(Fo) < 30e3, -300, avg)
            f_off = round(float(Fo[int(np.argmax(avg))]) / 1000.0) * 1000.0     # au kHz près (pas d'une case FFT)
        args = dict(iq=iq, fs=info["rate"], f_off=f_off, mode="wfm", dev=None, rx_comp=None, deemph_us=50.0)
        self._real_src = TR("enregistrement {} ({} MHz)").format(Path(base).name, f"{(info['center'] + f_off) / 1e6:.4f}")
        self._real_prov = "obs"
        return self._chain_real_go(args, wait)

    def _chain_real_go(self, args, wait):
        if wait:
            try:
                r = lab_chain_iq(**args)
            except Exception as ex:  # noqa: BLE001
                return self._chain_real_done(None, ex)
            return self._chain_real_done(r, None)
        self._busy(True, self.ch_go, "▶ Calculer")
        self.owner.run_heavy(lambda: lab_chain_iq(**args), self._chain_real_done, what="Labo SDR")
        return True

    # ---- 8.1 : chaîne complète EN DIRECT (Clément : « voir les courbes simulées en direct avec le générateur qui tourne »)
    def chain_live(self, on=True):
        self._clive = bool(on)
        if self.ch_live.isChecked() != self._clive:
            self.ch_live.blockSignals(True)
            self.ch_live.setChecked(self._clive)
            self.ch_live.blockSignals(False)
        tm = getattr(self, "_clive_tm", None)
        if tm is None:
            tm = self._clive_tm = QtCore.QTimer(self)
            tm.setInterval(150)
            tm.timeout.connect(self._clive_step)
        self._clive_grab, self._clive_job, self._clive_tuned = None, False, False
        for w_ in (self.ch_src, self.ch_mode, self.ch_dev, self.ch_tx, self.ch_rx, self.ch_snr, self.ch_fault, self.ch_go,
                   self.ch_in, self.ch_out, self.ch_real, self.ch_file):
            w_.setEnabled(not on)                      # en direct : ces réglages (simulation) ne servent pas
        if not on:
            tm.stop()
            self.ch_res.setText(TR("En direct arrêté : les graphes gardent la dernière image."))
            return False
        if self._eng() is None:
            self.owner.simulate(True)
            self.ch_res.setText(TR("⏳ Démarrage de la simulation (SDR démo)…"))
        tm.start()
        return True

    def _clive_target(self, e):
        """A n'est sur aucun signal ? -> la fréquence où le caler : le micro suivi le plus proche (sinon, en démo, un micro
        simulé ; sinon le signal le plus fort de la fenêtre). None = A est déjà sur une porteuse."""
        fr = e.last
        if fr is not None and len(fr["F"]) == len(fr["avg"]) and sdr_carrier(fr["F"], fr["avg"], e.a):
            return None
        fs = [float(w["freq"]) for w in (e.ws() or []) if not w.get("muted") and not w.get("off") and not w.get("bw")]
        if not fs and e.kind() == "demo":
            fs = [float(s["f"]) for s in SDR_DEMO_STATE.get("plan") or [] if s.get("kind") == "fm"]
        if fs:
            return min(fs, key=lambda f: abs(f - e.a))
        if fr is not None and len(fr["F"]) == len(fr["avg"]) and len(fr["F"]) > 8:
            F, L = np.asarray(fr["F"], dtype=float), np.asarray(fr["avg"], dtype=float)
            L = np.where(np.abs(F - float(np.median(F))) < 0.05, -300, L)       # pas le pic du continu au centre
            return float(F[int(np.argmax(L))])
        return None

    def _clive_step(self):
        if not getattr(self, "_clive", False) or self._clive_job:
            return
        e = self._eng()
        if e is None or e.worker is None or e.a is None:
            self.ch_res.setText(TR("⏳ En direct : en attente du poste SDR (▶ dans le Récepteur, A sur un micro)…"))
            self._clive_grab = None
            return
        gr = self._clive_grab
        wk = e.worker
        if gr is None:
            if not self._shown("chain") or time.time() < getattr(self, "_clive_next", 0.0):
                return
            if not getattr(self, "_clive_tuned", False) and e.last is not None:
                self._clive_tuned = True
                f_ = self._clive_target(e)
                if f_ is not None and e.set_a(f_) is not False:
                    self.owner.set_status(TR("⏯ En direct : A n'était sur aucun signal, calé sur {} MHz.").format(f"{f_:.4f}"))
                    return                                     # le poste se recentre : on capture au tour suivant
            g = dict(parts=[], n=0, want=int(wk.rate * 0.4), done=False, center=wk.center, rate=wk.rate)
            wk.iq_grab = g
            self._clive_grab = (g, e, time.time())
            return
        g, e0, t0 = gr
        if e0 is not e or (not g["done"] and (wk.iq_grab is not g or time.time() - t0 > 4.0)):
            self._clive_grab = None                         # poste changé, arrêté ou trop lent : on recommence
            return
        if not g["done"]:
            return
        self._clive_grab = None
        iq = np.concatenate(g["parts"]) if g["parts"] else np.zeros(0, dtype=np.complex64)
        dem = e.demod or {}
        args = dict(iq=iq, fs=g["rate"], f_off=e.a * 1e6 - g["center"], mode=dem.get("mode", "wfm"),
                    dev=dem.get("dev"), rx_comp=dem.get("compander") or None, deemph_us=float(dem.get("deemph") or 0.0))
        self._real_src = TR("poste SDR, A = {} MHz").format(f"{e.a:.4f}") + " · " + TR("en direct")
        self._real_prov = "sim" if e.kind() == "demo" else "obs"
        self._clive_job = True
        t_job = time.time()

        def done(r, err):
            self._clive_job = False
            dur = time.time() - t_job                  # 8.1 : pause entre deux images = au moins 1,5 × le calcul
            self._clive_next = time.time() + max(0.35, 1.5 * dur)  # (sinon un cœur à 100 % et l'interface à la peine)
            if getattr(self, "_clive", False):
                self._chain_real_done(r, err, live=True)
        self.owner.run_heavy(lambda: lab_chain_iq(**args), done, what="Labo SDR")

    CONST_MAX = 1200                                       # points de la constellation (au-delà : un nuage, en plus cher)

    def _chain_draw(self, r, sim, live):
        """8.1 : les 7 graphes de la chaîne, courbes réutilisées ; en direct, un graphe qu'on ne voit pas n'est pas
        redessiné (masqué, onglet caché, panneau ailleurs)."""
        lv = (lambda p: _seen(p)) if live else (lambda p: True)
        C = LAB_COLORS
        if lv(self.p_wave):
            if sim:
                s0 = int(0.5 * 48000)
                k = slice(s0, s0 + 4800)
                tm = np.arange(4800) / 48.0
                _curve(self.p_wave, "in", tm, r["src"][k], C[0], 1.2, "entrée")
                _curve(self.p_wave, "out", tm, r["out"][k], C[1], 1.0, "sortie")
                _curves_keep(self.p_wave, ("in", "out"))
            else:
                out = r["out"]
                s0 = max(0, min(len(out) - 4800, int(0.2 * 48000)))
                tm = np.arange(min(4800, len(out) - s0)) / 48.0
                _curve(self.p_wave, "dem", tm, out[s0:s0 + len(tm)], C[1], 1.0, "son démodulé")
                _curves_keep(self.p_wave, ("dem",))
        if lv(self.p_env):
            ks = (("env_src", 0, "entrée"), ("env_comp", 2, "après le compresseur"), ("env_out", 1, "sortie")) if sim \
                else (("env_out", 1, "sortie"),)
            for key, c, nm in ks:
                _curve(self.p_env, key, r["te"], r[key][:len(r["te"])], C[c], 1.2, nm)
            _curves_keep(self.p_env, [k_ for k_, _c, _n in ks])
            self.p_env.setYRange(-80, 5)
        if lv(self.p_iq):
            _curve(self.p_iq, "I", r["iq_t"], r["I"], C[0], 1, "I")
            _curve(self.p_iq, "Q", r["iq_t"], r["Q"], C[3], 1, "Q")
        v = r.get("views")
        if v:
            if lv(self.p_const):
                I_, Q_ = np.asarray(v["I"]), np.asarray(v["Q"])
                st = max(1, len(I_) // self.CONST_MAX)
                _curve(self.p_const, "c", I_[::st], Q_[::st], C[0], symbol="o", symbolSize=3, symbolPen=None,
                       symbolBrush=pg.mkBrush(C[0]))
                self.p_const.setRange(xRange=(-1.8, 1.8), yRange=(-1.8, 1.8), padding=0)   # 1:1 : l'axe en trop s'élargit
            if lv(self.p_fi):
                _curve(self.p_fi, "fi", v["tf"], v["finst"], C[2], 1)
        if r["L"] is not None and lv(self.p_spec):
            _curve(self.p_spec, "avg", r["F"], r["L"], C[0], 1, "moyenne")
            _curve(self.p_spec, "max", r["F"], r["Lmax"], C[1], 1, "max")
            if not live or not getattr(self, "live_frames", 0):     # en direct : le zoom choisi est gardé
                self.p_spec.setXRange(-200, 200)
        if lv(self.p_afft):
            keys = []
            for key, src, c, nm in (("in", "src", 0, "entrée"), ("out", "out", 1, "sortie" if sim else "son démodulé")):
                a = r.get(src)
                ff = audio_fft_db(a) if a is not None and (sim or src == "out") else None
                if ff is not None:
                    _curve(self.p_afft, key, ff[0], ff[1], C[c], 1.1, nm)   # axe log : pyqtgraph prend des Hz
                    keys.append(key)
            _curves_keep(self.p_afft, keys)

    def _chain_real_done(self, r, err, live=False):
        if not live:
            self._busy(False, self.ch_go, "▶ Calculer")
        if err is not None or r is None:
            self.ch_res.setText(TR("⚠ Calcul impossible : {}").format(err))
            return None
        self.res_chain = r
        prov = getattr(self, "_real_prov", "obs")
        self.set_prov("chain", prov)
        vst_, vwhy_ = lab_validity("chain", prov, r)
        self.set_validity("chain", vst_, vwhy_)
        self.ch_help.setText(TR("Signal réel : les réglages Son, Émetteur, C/N et Panne ne s'appliquent pas ici (ils servent "
                                "à la simulation, ▶ Calculer). Vues RF prises au moment où le son est le plus fort."))
        self._chain_draw(r, sim=False, live=live)
        m = r["m"]
        rows = [(TR("Source"), getattr(self, "_real_src", "")), (TR("Niveau du son"), f"{m['out']:.1f} dBFS"),
                (TR("Crête"), f"{m['pk_out']:.1f} dBFS"),
                (TR("Dynamique"), "—" if m["dyn"] is None else f"{m['dyn']:.0f} dB"), (TR("Durée"), f"{m['seconds']:.2f} s")]
        fl = "".join(f"<li style='color:{self.owner.tone_color(t) if t != 'ok' else 'inherit'}'>{_hesc(x)}</li>"
                     for x, t in lab_findings_real(r, TR))
        self.ch_res.setText(f"<b>{_hesc(TR(PROVENANCE[prov]))}</b> · " + " · ".join(
            f"{_hesc(a)} : <b>{_hesc(b)}</b>" for a, b in rows) + f"<ul>{fl}</ul>")
        if live:
            self.live_frames = getattr(self, "live_frames", 0) + 1
            return r
        mm = {k: (None if v_ is None or not np.isfinite(v_) else round(float(v_), 3)) for k, v_ in m.items()}
        self.session_save("chain", prov, dict(source=getattr(self, "_real_src", ""), mode=r["mode"], dev=r["dev"]), mm,
                          valid=vst_)
        return r

    # ---- compandeurs sur le vrai son reçu : figer quelques secondes et comparer en grand
    def live_snapshot(self, secs=4.0, wait=False):
        xs = list(self.lv_in)
        x = np.concatenate(xs) if xs else np.zeros(0, dtype=np.float32)
        x = x[-int(secs * 48000):]
        if len(x) < 48000 or not self.lv_keys:
            self.lv_fit.setText(TR("Pas assez de son reçu (au moins 1 s) ou aucun modèle coché."))
            return None
        e = self._eng()
        de = float((e.demod or {}).get("deemph") or 50.0) if e is not None else 50.0
        prov = "sim" if (e is None or e.kind() == "demo") else "obs"
        keys = list(self.lv_keys)

        def done(r, err):
            if err is not None or r is None:
                self.lv_fit.setText(TR("⚠ Calcul impossible : {}").format(err))
                return
            r["meta"]["prov"] = prov
            self.res_real = r
            vs_ = lab_validity("cmp_real", prov, r)
            self.set_validity("live", *vs_)
            self.session_save("cmp_real", prov, dict(seconds=round(len(x) / 48000.0, 2), deemph=de),
                              {row["key"]: {k: (None if v_ is None else round(float(v_), 3)) for k, v_ in row["m"].items()}
                               for row in r["rows"]}, valid=vs_[0])
            self.cmp_detail(r)
        if wait:
            done(comp_compare_real(keys, x, de), None)
            return self.res_real
        self.owner.run_heavy(lambda: comp_compare_real(keys, x, de), done, what="Labo SDR")
        return True

    # ---- état de la mesure à l'escalier
    def stair_status(self):
        xs = list(self.lv_in)
        secs = sum(len(a) for a in xs) / 48000.0
        need = 2 * STAIR_PERIOD + 1
        r = getattr(self, "_st_res", None)
        e = self._eng()
        if r is not None:
            st, why = r[0], r[1]
            txt = TR(STAIR_STATES[st]) + (" · " + " ".join(TR(x) for x in why) if why else " · " + TR("mesure valable"))
        elif e is None:
            st = "stopped" if secs > 0 else "ready"
            txt = (TR(STAIR_STATES[st]) + " · " + (TR("le poste SDR s'est arrêté pendant l'enregistrement")
                                                   if secs > 0 else TR("démarre un poste SDR et écoute le micro en A")))
        elif secs < need:
            st = "running"
            txt = TR(STAIR_STATES[st]) + f" · {secs:.0f} / {need:.0f} s"
        else:
            st = "ready"
            txt = TR(STAIR_STATES[st]) + " · " + TR("assez de son pour mesurer")
        col = {"done": "#30d158", "invalid": "#ff453a", "stopped": "#ff9f0a", "running": "#64d2ff"}.get(st, "#8e8e93")
        if hasattr(self, "lv_state"):
            self.lv_state.setText(f"● {txt}")
            self.lv_state.setStyleSheet(f"color: {col}; font-weight: 600;")
        return st, txt

    # ---- modulations : découverte / indices / quiz, + le signal de A
    def _mod_draw(self):
        rows = getattr(self, "res_mod", None)
        if not rows:
            return
        step = self.md_step.currentData()
        order = self._md_order if step == "quiz" else list(range(len(rows)))
        for i, (p, idx) in enumerate(zip(self.md_plots, order)):
            r = rows[idx]
            p.clear()
            c = r["cls"]
            p.plot((r["F"] - 100.0) * 1000.0, r["L"], pen=pg.mkPen(LAB_COLORS[0], width=1))
            if step == "discover":
                ok = (" (" + TR("pas de case « AM » dans la détection") + ")") if r["ok"] is None else \
                    (" ✔" if r["ok"] else " ✖")
                p.setTitle(TR(r["name"]), size="9pt")
                col = "#8e8e93" if r["ok"] is None else (LAB_COLORS[2] if r["ok"] else LAB_COLORS[4])
                ti = pg.TextItem(TR("deviné : {}").format(TR(c.get("name", ""))) + ok, color=col, anchor=(0, 0),
                                 fill=pg.mkBrush(20, 20, 22, 200))
                ti.setPos(-r["span"] * 1000.0, float(np.nanmax(r["L"])) + 2.0)
                p.addItem(ti)
                p.setToolTip(TR(c.get("why", "")) + (f"\n−20 dB : {c['bw_khz']:.1f} kHz" if c.get("bw_khz") else ""))
            else:
                p.setTitle(TR("Signal {}").format(i + 1), size="9pt")
                if step == "hints":
                    ti = pg.TextItem(mod_hint(r, TR), color="#8e8e93", anchor=(0, 0), fill=pg.mkBrush(20, 20, 22, 200))
                    ti.setPos(-r["span"] * 1000.0, float(np.nanmax(r["L"])) + 2.0)
                    p.addItem(ti)
                p.setToolTip(TR("Quel est ce signal ?"))
            p.setXRange(-r["span"] * 1000.0, r["span"] * 1000.0, padding=0.02)
            p.enableAutoRange(axis="y", enable=True)
        quiz = step == "quiz"
        for cb in self.md_ans:
            cb.setVisible(quiz)
        self.md_check.setVisible(quiz)
        self.md_score.setVisible(quiz)
        if quiz:
            self.md_score.setText(TR("Choisis un nom sous chaque spectre, puis ✔ Vérifier."))

    def _mod_step(self):
        rows = getattr(self, "res_mod", None)
        if self.md_step.currentData() == "quiz" and rows:
            self._md_order = [int(i) for i in np.random.default_rng().permutation(len(rows))]
            for cb in self.md_ans:
                cb.setCurrentIndex(0)
        self._mod_draw()

    def mod_check(self, answers=None):
        rows = getattr(self, "res_mod", None)
        if not rows:
            return None
        truth = [rows[i]["name"] for i in self._md_order]
        if answers is None:
            answers = [cb.currentData() for cb in self.md_ans]
        good, tot, ok = mod_quiz_score(answers, truth)
        for cb, k in zip(self.md_ans, ok):
            cb.setStyleSheet(f"color: {LAB_COLORS[2] if k else LAB_COLORS[4]}; font-weight: 600;")
        self.md_score.setText(TR("{} / {} bonnes réponses · réponses : {}").format(
            good, tot, " · ".join(f"{i + 1}. {TR(t)}" for i, t in enumerate(truth))))
        return good, tot, ok

    def mod_add_a(self):
        """📡 Le signal réel de A (spectre du poste SDR) à côté des modèles, avec ce que l'appli en devine."""
        e = self._eng()
        fr = e.last if e is not None else None
        if e is None or fr is None or e.a is None or len(fr["F"]) != len(fr["avg"]):
            self.md_info.setText(TR("Pas de poste SDR en marche : démarre-le et cale A sur un signal."))
            return None
        F, L = np.asarray(fr["F"], dtype=float), np.asarray(fr["avg"], dtype=float)
        mx = fr.get("mx")                                 # crêtes du dernier morceau : l'excursion FM s'y voit mieux
        if mx is not None and len(mx) == len(F):
            L = np.maximum(L, np.asarray(mx, dtype=float))
        span = 0.5
        msk = np.abs(F - e.a) <= span
        if msk.sum() < 8:
            self.md_info.setText(TR("A est au bord de la fenêtre du SDR : recentre-le."))
            return None
        c = classify_signal(F[msk], L[msk], e.a, getattr(e, "pilot", None), span=span)
        p = self.md_aplot
        p.clear()
        p.show()
        self._a_shown = True
        prov = "sim" if e.kind() == "demo" else "obs"
        p.setTitle(TR("📡 Signal de A ({} MHz) · {}").format(f"{e.a:.4f}", TR(PROVENANCE[prov])), size="9pt")
        p.plot((F[msk] - e.a) * 1000.0, L[msk], pen=pg.mkPen(LAB_COLORS[1], width=1.2))
        ti = pg.TextItem(TR("deviné : {}").format(TR(c.get("name", ""))), color=LAB_COLORS[1], anchor=(0, 0),
                         fill=pg.mkBrush(20, 20, 22, 200))
        ti.setPos(-span * 1000.0, float(np.nanmax(L[msk])) + 2.0)
        p.addItem(ti)
        p.setXRange(-span * 1000.0, span * 1000.0, padding=0.02)
        self.set_prov("mod", prov)
        self.md_info.setText(TR("À côté des modèles : le vrai signal de A. Compare sa largeur et sa forme."))
        return c


def lab_grid(mw, docks):
    """8.2 : vrai affichage Labo : les 5 panneaux en grille dans la fenêtre mw (QMainWindow) — chaîne | compandeurs en
    haut, en direct | modulations + pannes (onglets) en bas. docks = {clé: QDockWidget}."""
    B = Qt.DockWidgetArea.BottomDockWidgetArea
    ks = [k for k in LAB_KEYS if k in docks]
    for k in ks:
        mw.removeDockWidget(docks[k])
        docks[k].setFloating(False)
    if not ks:
        return
    mw.addDockWidget(B, docks[ks[0]])
    pos = {"chain": None, "cmp": ("chain", Qt.Orientation.Horizontal), "live": ("chain", Qt.Orientation.Vertical),
           "mod": ("cmp", Qt.Orientation.Vertical), "fault": ("mod", None)}
    placed = {ks[0]}
    for k in ks[1:]:
        ref, ori = pos.get(k) or (None, None)
        if ref not in placed:
            ref, ori = ks[0], Qt.Orientation.Horizontal
        if ori is None:
            mw.tabifyDockWidget(docks[ref], docks[k])
        else:
            mw.splitDockWidget(docks[ref], docks[k], ori)
        placed.add(k)
    for k in ks:
        docks[k].show()
    if "mod" in docks:
        docks["mod"].raise_()

    def sizes():                                             # grille à parts égales (sinon Qt donne tout à la chaîne)
        try:
            W, H = max(800, mw.width()), max(500, mw.height())
            cols = [docks[k] for k in ("chain", "cmp") if k in docks]
            if len(cols) == 2:
                mw.resizeDocks(cols, [W // 2, W // 2], Qt.Orientation.Horizontal)
            rows = [docks[k] for k in ("chain", "live") if k in docks]
            if len(rows) == 2:
                mw.resizeDocks(rows, [int(H * 0.6), int(H * 0.4)], Qt.Orientation.Vertical)
        except RuntimeError:
            pass
    QtCore.QTimer.singleShot(0, sizes)
    QtCore.QTimer.singleShot(150, sizes)


LAB_VIEWS = (("tabs", "▤ Rangé : un panneau à la fois (onglets)"), ("grid", "▦ Tout à l'écran (grille)"),
             ("dual", "🖥🖥 Sur 2 écrans (chaîne et direct ici, le reste sur l'autre)"))


class LabMixin:
    """Labo SDR : panneaux, affichage Labo, tableau des SDR. (Méthodes de MainWindow, regroupées par thème.)"""

    def open_sdr_lab(self, tab=0):
        """Montre les panneaux du labo (en onglets en bas la 1re fois ; ensuite là où tu les as mis) et met devant celui
        demandé (n° ou clé)."""
        key = LAB_KEYS[int(tab)] if isinstance(tab, int) else str(tab)
        docks = self.lab_docks
        if not getattr(self, "_lab_hid_done", False):        # graphes masqués (config lue après la création du labo)
            self._lab_hid_done = True
            self._sdrlab.apply_hidden()
            self._sdrlab.apply_filters()
        if not any(d.isVisible() or d.objectName() in self.panel_wins for d in docks.values()):
            first = None
            for k in LAB_KEYS:
                d = docks[k]
                if d.objectName() in self.panel_wins:
                    continue
                if first is None:
                    if d.isFloating() or self.dockWidgetArea(d) == Qt.DockWidgetArea.NoDockWidgetArea:
                        self.addDockWidget(Qt.DockWidgetArea.BottomDockWidgetArea, d)
                    first = d
                elif self.dockWidgetArea(d) == self.dockWidgetArea(first) and not d.isFloating():
                    self.tabifyDockWidget(first, d)
                d.show()
        d = docks[key]
        w = self.panel_wins.get(d.objectName())
        if w is not None:
            w.show()
            w.raise_()
        else:
            d.show()
            d.raise_()
        return self._sdrlab

    def close_sdr_lab(self):
        for d in self.lab_docks.values():
            self.panel_window(d, False)
            d.hide()
        self._sdrlab.stop()

    def lab_view(self, on=True, how=None):
        """8.2 (Clément : « avec un vrai affichage labo ? », puis « trop de fenêtres, plus rangé ou double écran ») : la
        fenêtre principale ne montre plus que le labo — rangé en onglets (défaut), en grille, ou réparti sur 2 écrans ; les
        panneaux sortis en vraie fenêtre restent où ils sont. off = retour à la disposition du mode."""
        if on is True and how is None:
            how = self.sdr_cfg.get("lab_view", "tabs")
        if on and getattr(self, "_sdr_ui_acts", None) and not self.sdr_ui_on():
            self.set_sdr_ui(True, quiet=True)            # 8.2.1 : le labo = les outils SDR montrés
        if on and not getattr(self, "_lab_hid_done", False):
            self._lab_hid_done = True
            self._sdrlab.apply_hidden()
            self._sdrlab.apply_filters()
        docks = {k: d for k, d in self.lab_docks.items() if d.objectName() not in self.panel_wins}
        if on:
            how = how if how in dict(LAB_VIEWS) else "tabs"
            self.sdr_cfg["lab_view"] = how
            if self.screen_hosts:
                self.screens_off(relayout=False)
            if how == "dual" and len(self.screen_list()[0]) < 2:
                how = "grid"
                self.set_status(TR("Un seul écran : le labo s'affiche en grille."))
            if how == "dual":
                scrs, main = self.screen_list()
                other = next(i for i in range(len(scrs)) if i != main)
                plan = {n: SCREEN_HIDE for n, _g, _t in SCREEN_PANELS}
                for k, _t, n in LAB_DOCKS:
                    plan[n] = main if k in ("chain", "live") else other
                self.screens_apply(plan, quiet=True, keep_mode=True)
                docks = {k: d for k, d in self.lab_docks.items() if k in ("chain", "live")}
            for d in self.docks:
                if d not in self.lab_docks.values() and d.objectName() not in self.panel_wins:
                    d.hide()
            self.dock_wall.hide()
            if how == "tabs":
                B = Qt.DockWidgetArea.BottomDockWidgetArea
                ks = [k for k in LAB_KEYS if k in docks]
                for k in ks:
                    self.removeDockWidget(docks[k])
                    docks[k].setFloating(False)
                if ks:
                    self.addDockWidget(B, docks[ks[0]])
                    for k in ks[1:]:
                        self.tabifyDockWidget(docks[ks[0]], docks[k])
                    for k in ks:
                        docks[k].show()
                    docks[ks[0]].raise_()
            else:
                lab_grid(self, docks)
            self.lab_view_on = True
            if getattr(self, "home_bar", None) is not None:   # 8.2.1 : l'accueil (tinySA, micros, surveiller) ne sert
                self.home_bar.setVisible(False)               # pas dans le labo : la place va aux graphes
            QtCore.QTimer.singleShot(0, self._fit_screen)
            self.set_status(TR("🧪 Affichage Labo : bouge les panneaux comme tu veux ; « ↩ Quitter l'affichage Labo » "
                               "(menu du mode ou panneau Chaîne) pour revenir."))
        else:
            self.lab_view_on = False
            if getattr(self, "home_bar", None) is not None:
                self.home_bar.setVisible(bool(getattr(self, "home_on", True)))
            for d in docks.values():
                d.hide()
            self._sdrlab.stop()
            self.set_rf_mode(self.rf_mode)
        try:
            self._sdrlab.view_btn.setText(TR("↩ Quitter l'affichage Labo") if on else TR("⛶ Affichage Labo"))
            self._update_space()
        except Exception:  # noqa: BLE001
            pass
        return how if on else False

    lab_view_on = False

    def _make_lab(self):
        """8.2 : le labo SDR en 5 panneaux (créés avec les autres : la disposition enregistrée les replace ; ils sont dans
        🪟 Fenêtres, se sortent en vraie fenêtre, se mettent sur l'écran qu'on veut)."""
        self._sdrlab = SdrLab(self)
        self.lab_docks = {}
        B = Qt.DockWidgetArea.BottomDockWidgetArea
        for key, title, name in LAB_DOCKS:
            sa = LabScroll(self._sdrlab.panels[key])        # 8.2.1 (captures de Clément : « tout à l'écran » et 2 écrans,
                                                            # panneaux coupés en bas, contenus l'un sur l'autre) : un
                                                            # panneau trop petit DÉFILE au lieu d'être écrasé
            sa.setObjectName("lab_scroll_" + key)
            d = self._make_dock(TR(title), name, sa, B)
            d.hide()
            self.lab_docks[key] = d
            self.docks.append(d)
            self.win_family_menu("lab").addAction(d.toggleViewAction())   # 8.2.1 : dans leur sous-menu

    def all_lab_docks(self):
        return list((getattr(self, "lab_docks", None) or {}).values())

    def open_sdr_compat(self):
        """8.2 : tableau de compatibilité des SDR (ce que l'appli sait faire avec chacun, et ce qui a été essayé en vrai)."""
        d = QtWidgets.QDialog(self)
        d.setWindowTitle(TR("📋 SDR pris en charge"))
        fit_dialog(d, 1000, 520)
        v = QtWidgets.QVBoxLayout(d)
        t = QtWidgets.QLabel(TR("Ce que l'appli sait faire avec chaque SDR. « Essayé en vrai » : non pour tous à ce jour (fait "
                                "sur des faux SDR et le 🧪 SDR démo)."))
        t.setWordWrap(True)
        v.addWidget(t)
        rows = sdr_compat_rows()
        cols = ("SDR", "Plage", "Bits", "Débit max", "Fenêtre utile", "Balayage", "Écoute / IQ", "Émission",
                "dBm calibrés", "Essayé en vrai", "Fiche")
        tb = QtWidgets.QTableWidget(len(rows), len(cols))
        tb.setHorizontalHeaderLabels([TR(c) for c in cols])
        tb.verticalHeader().setVisible(False)
        tb.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        yes, no = "✔", "—"
        for i, r in enumerate(rows):
            vals = (r["name"], r["range"], str(r["bits"] or "—"), f"{r['rate']:g} MS/s" if r["rate"] else "—",
                    f"{r['span']:g} MHz" if r["span"] else "—", yes if r["sweep"] else no, yes if r["iq"] else no,
                    yes if r["tx"] else no, yes if r["dbm"] else no, TR("non"), TR(r["src"]))
            for j, x in enumerate(vals):
                tb.setItem(i, j, QtWidgets.QTableWidgetItem(x))
        tb.resizeColumnsToContents()
        v.addWidget(tb, 1)
        bb = QtWidgets.QDialogButtonBox(QtWidgets.QDialogButtonBox.StandardButton.Close)
        bb.rejected.connect(d.close)
        v.addWidget(bb)
        self._compat_dlg = d
        d.show()
        return d


def self_test(path):
    """RF-Technical-Monitor.exe --selftest fichier : vérifie que l'EXE contient bien ce qui est chargé à la demande
    (réseau socket://, traductions, son). Lancé par la CI après PyInstaller (7.23.2 : sans protocol_socket dans
    l'exe, le tinySA en réseau était impossible : « invalid URL, protocol 'socket' not known »)."""
    import importlib
    import socket as _s
    out, fails = [], 0

    def check(label, fn):
        nonlocal fails
        try:
            fn()
            out.append(f"OK   {label}")
        except Exception as e:  # noqa: BLE001
            fails += 1
            out.append(f"FAIL {label} : {type(e).__name__} : {e}")

    def net():
        srv = _s.socket()
        srv.bind(("127.0.0.1", 0))
        srv.listen(1)
        ser = serial.serial_for_url(f"socket://127.0.0.1:{srv.getsockname()[1]}", 115200, timeout=2)
        conn, _ = srv.accept()
        conn.sendall(b"ch> ")
        got = ser.read(4)
        ser.close()
        conn.close()
        srv.close()
        assert got == b"ch> ", got

    check("tinySA en réseau (socket://, relais / Raspberry Pi)", net)
    check("traductions anglaises (lang_en)", lambda: importlib.import_module("lang_en"))
    check("son (PySide6.QtMultimedia)", lambda: importlib.import_module("PySide6.QtMultimedia"))
    check("une seule instance (PySide6.QtNetwork)", lambda: importlib.import_module("PySide6.QtNetwork").QLocalServer)
    check("QR code (segno)", lambda: importlib.import_module("segno").make("http://192.168.1.2:8080/").matrix)
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    check("manuels embarqués (FR + EN)", lambda: [(base / "docs" / n).stat() for n in ("manuel.html", "manual_en.html")])
    out.append(f"ÉCHECS: {fails}")
    Path(path).write_text("\n".join(out) + "\n", encoding="utf-8")
    return fails


def _instance_name():
    """Nom du canal local de l'appli (un par dossier de config, donc un par utilisateur Windows)."""
    import hashlib
    return "RFTechnicalMonitor-" + hashlib.sha1(str(CFG_PATH.parent).encode("utf-8")).hexdigest()[:12]


def single_instance(app):
    """8.0.3 (Clément : « je peux ouvrir plusieurs fois le logiciel ») : un verrou dans le dossier de config. Déjà
    ouverte -> on lui demande de revenir devant et on rend None (cette 2ᵉ copie se ferme). Une relance (langue, garde)
    attend jusqu'à 20 s que l'ancienne soit fermée. TSM_MULTI=1 : plusieurs copies permises (dépannage).
    -> le serveur local (QLocalServer) à garder, ou None."""
    from PySide6 import QtNetwork
    if os.environ.get("TSM_MULTI") == "1":
        return QtNetwork.QLocalServer(app)
    CFG_PATH.parent.mkdir(parents=True, exist_ok=True)
    lock = QtCore.QLockFile(str(CFG_PATH.parent / "instance.lock"))
    lock.setStaleLockTime(0)                 # verrou d'une appli plantée (processus mort) : repris tout seul
    wait = 20000 if os.environ.get("TSM_WAIT_INSTANCE") == "1" else 300
    if not lock.tryLock(wait):
        sock = QtNetwork.QLocalSocket()
        sock.connectToServer(_instance_name())
        if sock.waitForConnected(1500):
            sock.write(b"show")
            sock.flush()
            sock.waitForBytesWritten(1000)
            sock.disconnectFromServer()
        else:
            QtWidgets.QMessageBox.information(None, APP_NAME, TR("RF Technical Monitor est déjà ouvert sur ce PC (regarde dans la "
                                                                 "barre des tâches)."))
        return None
    app._instance_lock = lock
    srv = QtNetwork.QLocalServer(app)
    QtNetwork.QLocalServer.removeServer(_instance_name())
    srv.listen(_instance_name())
    return srv


def _instance_wake(srv, win):
    """Une 2ᵉ copie a été lancée : la fenêtre déjà ouverte revient devant."""
    while srv.hasPendingConnections():
        c = srv.nextPendingConnection()
        c.disconnected.connect(c.deleteLater)
    try:
        if win.isMinimized():
            win.showNormal()
        win.show()
        win.raise_()
        win.activateWindow()
        win.set_status(TR("RF Technical Monitor était déjà ouvert : le voici."))
    except Exception:  # noqa: BLE001
        pass


SAFE_START = False          # 8.1 : le démarrage d'avant s'est arrêté net -> démarrage sûr (voir start_guard)
START_MARK = "demarrage_en_cours.txt"


def start_guard():
    """8.1 (Clément 29/11 : « ça plante encore à l'allumage ») : témoin posé AVANT la fenêtre, retiré 25 s après son
    affichage (ou à la fermeture). Encore là au lancement = le démarrage précédent a planté -> démarrage SÛR : pas de
    disposition enregistrée, pas de fenêtres détachées ni d'autres écrans, pas de SDR lancé tout seul."""
    global SAFE_START
    mark = CFG_PATH.parent / START_MARK
    if os.environ.get("TSM_SAFE") == "1" or "--sur" in sys.argv:
        SAFE_START = True
    try:
        if mark.exists():
            SAFE_START = True
        mark.parent.mkdir(parents=True, exist_ok=True)
        mark.write_text(time.strftime("%Y-%m-%d %H:%M:%S"), encoding="utf-8")
    except OSError:
        return None
    if SAFE_START:
        log_crash("démarrage", "Le démarrage précédent s'est arrêté avant la fin : démarrage sûr (disposition de base, "
                  "pas d'autres écrans ni de fenêtres détachées, SDR pas lancé).")
    return mark


def start_done(mark):
    try:
        if mark is not None and mark.exists():
            mark.unlink()
    except OSError:
        pass


def main():
    if "--selftest" in sys.argv:            # CI : contrôle de l'exe, sans fenêtre
        i = sys.argv.index("--selftest")
        sys.exit(1 if self_test(sys.argv[i + 1] if i + 1 < len(sys.argv) else "selftest.txt") else 0)
    if "--garde" in sys.argv:               # garde : lance l'appli et la relance si elle plante / se fige
        run_guard()
        sys.exit(0)
    app = QtWidgets.QApplication(sys.argv)
    app._gc_timer = install_gc_main_thread(app)
    app._lang = read_language()
    if not install_language(app._lang):
        app._lang = "fr"
        install_french(app)
    ico = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    for cand in (ico / "icone.png", ico / "assets" / "icone.png"):     # exe (PyInstaller) ou sources
        if cand.exists():
            app.setWindowIcon(QtGui.QIcon(str(cand)))
            break
    app._crash_fh = install_crash_log(app)
    if "--relais" in sys.argv:              # PC où est branché le 2ᵉ tinySA : juste le relais réseau
        win = RelayWindow()
    else:
        inst = single_instance(app)         # 8.0.3 : déjà ouverte -> on la ramène devant, on ne s'ouvre pas 2 fois
        if inst is None:
            sys.exit(0)
        mark = start_guard()
        win = MainWindow()
        inst.newConnection.connect(lambda: _instance_wake(inst, win))
        win.show()
        QtCore.QTimer.singleShot(25000, lambda: start_done(mark))
        rc = app.exec()
        start_done(mark)
        sys.exit(rc)
    win.show()
    sys.exit(app.exec())
