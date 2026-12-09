"""Traductions anglaises des textes propres à la V8 (SDR : HackRF, RTL-SDR, écoute, temps réel).
Chargé par install_language en plus de lang_en.py (même format) : la V8 n'en modifie pas les lignes, pour
que les mises à jour de la V7 se fusionnent sans conflit."""

EXACT = {
    ": installe l'API SDRplay (sdrplay.com), puis SoapySDR avec le module SoapySDRPlay3 et les rx_tools (": ': install the SDRplay API (sdrplay.com), then SoapySDR with the SoapySDRPlay3 module and the rx_tools (',
    'CS16': 'CS16',
    'SDRplay RSP1B': 'SDRplay RSP1B',
    'pour le 2ᵉ appareil. Pas encore testé avec un vrai RSP1B.': 'for the 2nd device. Not yet tested with a real RSP1B.',
    '). Port « 📡 SDRplay RSP1B », ou adresse': '). Port “📡 SDRplay RSP1B”, or address',
    '📡 SDR': '📡 SDR',
    '📡 SDR (HackRF, RTL-SDR)': '📡 SDR (HackRF, RTL-SDR)',
    'V8 : réglages SDR, écoute (démodulation) et temps réel avec un HackRF / RTL-SDR.': 'V8: SDR settings, listening (demodulation) and real time with a HackRF / RTL-SDR.',
    ') et lit ses mesures.': ') and reads its measurements.',
    ' (appliqués au prochain cycle).': ' (applied at the next cycle).',
    ' Go': ' GB',
    "(ULX-D, Axient D, EW-D / DX, 6000, Spectera…) non : codecs propriétaires, souvent chiffrés. Pendant l'écoute, le balayage de ce SDR est en pause (un tinySA continue de surveiller).": "(ULX-D, Axient D, EW-D / DX, 6000, Spectera…) cannot: proprietary codecs, often encrypted. While listening, this SDR's sweep is paused (a tinySA keeps monitoring).",
    '(WinUSB). Tu peux aussi copier': '(WinUSB). You can also copy',
    '(contient hackrf_sweep, rtl_power et les pilotes), ou les outils HackRF de Great Scott Gadgets. Le pilote USB se met avec': '(it includes hackrf_sweep, rtl_power and the drivers), or the HackRF tools from Great Scott Gadgets. The USB driver is installed with',
    '(elles doivent tenir dans la fenêtre du SDR : ±1,9 MHz pour un HackRF, ±0,9 MHz pour un RTL-SDR), puis ▶ Écouter. Les micros': '(they must fit in the SDR window: ±1.9 MHz for a HackRF, ±0.9 MHz for an RTL-SDR), then ▶ Listen. The',
    '(et ses .dll) dans un dossier': '(and its .dll files) into a folder',
    '50 µs (Europe)': '50 µs (Europe)',
    ": choisis « 📡 HackRF One » ou « 📡 RTL-SDR » dans la liste des ports (ou comme 2ᵉ appareil). L'appli lance l'outil officiel de balayage (": ': choose “📡 HackRF One” or “📡 RTL-SDR” in the port list (or as the 2nd device). The app runs the official sweep tool (',
    ': le plus simple est': ': the easiest is',
    ": règle l'offset, ou fais la calibration automatique avec un tinySA (2ᵉ appareil).": ': set the offset, or run the automatic calibration with a tinySA (2nd device).',
    'AM (aviation, ondes courtes)': 'AM (aviation, shortwave)',
    'AM, canaux 8,33 / 25 kHz.': 'AM, 8.33 / 25 kHz channels.',
    "Ampli d'entrée du HackRF (+14 dB)": 'HackRF input amplifier (+14 dB)',
    "Arrête l'écoute et ferme.": 'Stops listening and closes.',
    'Arrête la démodulation (le temps réel continue).': 'Stops demodulating (real time keeps running).',
    'Aucun appareil sélectionné.\nBranche le tinySA (et ferme tinySA-App), choisis un SDR (📡) ou active le mode démo.': 'No device selected.\nPlug in the tinySA (and close tinySA-App), choose an SDR (📡) or enable demo mode.',
    'Audio': 'Audio',
    'Aussi dans le journal': 'Also in the log',
    'Aviation (AM 118–137 MHz)': 'Aviation (AM 118–137 MHz)',
    'BLU basse (LSB, radioamateurs < 10 MHz)': 'Lower sideband (LSB, radio amateurs < 10 MHz)',
    'BLU haute (USB, radioamateurs)': 'Upper sideband (USB, radio amateurs)',
    'CW (morse, porteuse pure : bip à 700 Hz)': 'CW (morse, pure carrier: 700 Hz beep)',
    'Canaux 12,5 kHz, FM ±2,5 kHz.': '12.5 kHz channels, FM ±2.5 kHz.',
    'Centre :': 'Centre:',
    'Centre de la fenêtre. Astuce : clic droit sur le spectre principal ou sur une fréquence de la liste.': 'Centre of the window. Tip: right-click the main spectrum or a frequency in the list.',
    'Choisir le dossier des outils SDR.': 'Choose the SDR tools folder.',
    'Circuit SA572 / NE570 (2:1, redressement moyen)': 'SA572 / NE570 chip (2:1, average detection)',
    "Clic sur une porteuse : l'écouter (FM / AM ci-dessous). Molette : zoom horizontal.": 'Click a carrier: listen to it (FM / AM below). Mouse wheel: horizontal zoom.',
    'Coche au moins une fréquence (proches les unes des autres).': 'Tick at least one frequency (close to each other).',
    'Coche au moins une fréquence.': 'Tick at least one frequency.',
    "Coche jusqu'à 4 fréquences": 'Tick up to 4 frequencies',
    "Coche les fréquences à démoduler ; pendant l'écoute, clique une ligne pour l'entendre.": 'Tick the frequencies to demodulate; while listening, click a row to hear it.',
    'Compander :': 'Compander:',
    'Compander RMS 2:1 (type dbx)': 'RMS 2:1 compander (dbx type)',
    'Densité des signaux sur quelques secondes : un signal bref laisse une trace pâle.': 'Signal density over a few seconds: a short signal leaves a faint trace.',
    'Dossier des outils :': 'Tools folder:',
    'Dossier des outils SDR': 'SDR tools folder',
    'Dossier qui contient hackrf_sweep(.exe) / rtl_power(.exe). Vide = recherche automatique.': 'Folder containing hackrf_sweep(.exe) / rtl_power(.exe). Empty = automatic search.',
    'Désaccentuation (atténue le souffle aigu) : 50 µs en général.': 'De-emphasis (reduces high-frequency hiss): usually 50 µs.',
    'Désaccentuation :': 'De-emphasis:',
    'Ear monitor analogique stéréo (PSM, EW IEM)': 'Analogue stereo in-ear monitor (PSM, EW IEM)',
    "Enregistre TOUTE la fenêtre (IQ brut, format SigMF) pour la rejouer plus tard : réécouter n'importe quel micro,\nretrouver un brouilleur… Attention à la place : ≈ 38 Mo/s à 19,2 MS/s, 19 Mo/s à 9,6 MS/s, 5 Mo/s à 2,4 MS/s.\nArrêt automatique sous 2 Go libres ou à la taille maximale (Outils › 📡 Réglages SDR).": 'Records the WHOLE window (raw IQ, SigMF format) to play it back later: listen again to any mic,\ntrack down an interferer… Watch the disk space: ≈ 38 MB/s at 19.2 MS/s, 19 MB/s at 9.6 MS/s, 5 MB/s at 2.4 MS/s.\nStops automatically below 2 GB free or at the maximum size (Tools › 📡 SDR settings).',
    'Enregistrement IQ (RF Technical Monitor, temps réel)': 'IQ recording (RF Technical Monitor, real time)',
    'Enregistrement IQ max :': 'Max IQ recording:',
    'Enregistrement SigMF (*.sigmf-meta *.sigmf-data)': 'SigMF recording (*.sigmf-meta *.sigmf-data)',
    'Entendre tous les canaux démodulés en même temps (sinon : la ligne choisie).': 'Hear all demodulated channels at the same time (otherwise: the selected row).',
    'Expanseur 2:1 générique': 'Generic 2:1 expander',
    'Expanseur 2:1 générique : approximation des companders des marques (non publiés).': "Generic 2:1 expander: an approximation of the brands' companders (not published).",
    'FLAT : ni compander ni désaccentuation (test)': 'FLAT: no compander, no de-emphasis (test)',
    'FM large (micros HF, ears en mono)': 'Wide FM (wireless mics, mono in-ears)',
    'FM large = micros HF / ears analogiques ; FM étroite = talkies ; AM = aviation.': 'Wide FM = analogue wireless mics / in-ears; narrow FM = walkie-talkies; AM = aviation.',
    "FM large, compander type Lectrosonics (approché, mode SR / LEX des récepteurs Wisycom). Le « Digital Hybrid » Lectrosonics natif n'est pas un FM analogique classique : son rendu ne sera pas bon.": 'Wide FM, Lectrosonics-type compander (approximate, SR / LEX mode of Wisycom receivers). Native Lectrosonics “Digital Hybrid” is not classic analogue FM: it will not sound right.',
    'FM stéréo (radio FM, ears stéréo)': 'FM stereo (FM radio, stereo in-ears)',
    'FM ±45 kHz environ, compander Shure (approché).': 'FM about ±45 kHz, Shure compander (approximate).',
    "FM ±48 kHz crête, compander HDX (approché, comme le mode EVO d'un récepteur Wisycom).": 'FM ±48 kHz peak, HDX compander (approximate, like the EVO mode of a Wisycom receiver).',
    "FM ±48 kHz crête, compander HiDyn plus (approché, comme le mode SEN d'un récepteur Wisycom).": 'FM ±48 kHz peak, HiDyn plus compander (approximate, like the SEN mode of a Wisycom receiver).',
    "FM ±50 kHz environ, compander Wisycom ENR (approché ; ENC / ENS / 1.2 / FLAT dans « Compander » : mets le même mode que l'émetteur).": 'FM about ±50 kHz, Wisycom ENR compander (approximate; ENC / ENS / 1.2 / FLAT in “Compander”: use the same mode as the transmitter).',
    'FM ±75 kHz stéréo (pilote 19 kHz), désaccentuation 50 µs (Europe).': 'FM ±75 kHz stereo (19 kHz pilot), 50 µs de-emphasis (Europe).',
    'FM étroite (talkies, guide)': 'Narrow FM (walkie-talkies, tour guide)',
    "FM étroite ±5 kHz (systèmes de guide, retours d'ordres analogiques).": 'Narrow FM ±5 kHz (tour guide systems, analogue talkback).',
    'Gain LNA / tuner :': 'LNA / tuner gain:',
    'Gain VGA :': 'VGA gain:',
    'Garde le plus haut niveau vu à chaque fréquence depuis le début (ou « Effacer »).': 'Keeps the highest level seen at each frequency since the start (or “Clear”).',
    'Guide / talkback FM étroit': 'Tour guide / narrow FM talkback',
    'HackRF : gain LNA (0 à 40 dB par pas de 8). RTL-SDR : gain du tuner (0 à 50 dB).\nTrop de gain = le SDR sature et invente des signaux (intermod interne).': 'HackRF: LNA gain (0 to 40 dB in steps of 8). RTL-SDR: tuner gain (0 to 50 dB).\nToo much gain = the SDR overloads and makes up signals (internal intermod).',
    'HackRF One': 'HackRF One',
    'HackRF seulement : gain VGA (bande de base, 0 à 62 dB par pas de 2).': 'HackRF only: VGA gain (baseband, 0 to 62 dB in steps of 2).',
    "HackRF seulement. Utile avec une petite antenne loin des émetteurs ; à éviter près d'une scène (saturation).": 'HackRF only. Useful with a small antenna far from the transmitters; avoid it near a stage (overload).',
    'Installer les outils (Windows)': 'Installing the tools (Windows)',
    'Journal : ignorer mes fréquences': 'Log: ignore my frequencies',
    'Journal des signaux apparus puis disparus (les plus récents en haut).\nDouble-clic : écouter cette fréquence.': 'Log of signals that appeared then disappeared (newest at the top).\nDouble-click: listen to that frequency.',
    "Lance / arrête l'écoute.": 'Starts / stops listening.',
    'Lance / arrête le temps réel (le balayage de ce SDR est mis en pause).': "Starts / stops real time (this SDR's sweep is paused).",
    "Lance d'abord le temps réel en direct (▶ Démarrer), puis ⏺ Enregistrer.": 'Start live real time first (▶ Start), then ⏺ Record.',
    'Largeur :': 'Width:',
    'Largeur de la fenêtre vue en permanence. Plus large = plus de calcul : 19,2 MS/s demande un PC costaud\n(regarde la charge en bas : au-delà de 100 %, des échantillons sont perdus).': 'Width of the window watched continuously. Wider = more computing: 19.2 MS/s needs a strong PC\n(watch the load at the bottom: above 100 %, samples are lost).',
    'Le SDR qui écoute (il faut ses outils : hackrf_transfer / rtl_sdr).': 'The SDR used for listening (its tools are needed: hackrf_transfer / rtl_sdr).',
    "Le SDR utilisé (outil d'IQ : hackrf_transfer / rtl_sdr).": 'The SDR used (IQ tool: hackrf_transfer / rtl_sdr).',
    "Les gains s'appliquent au cycle suivant (l'outil est relancé). Pas encore testé avec un vrai HackRF / RTL-SDR : dis-moi ce que ça donne !": 'Gains apply from the next cycle (the tool is restarted). Not yet tested with a real HackRF / RTL-SDR: tell me how it goes!',
    'Max dBFS': 'Max dBFS',
    'Max-hold': 'Max hold',
    'Micro Lectrosonics analogique / compatible': 'Lectrosonics analogue mic / compatible',
    'Micro Sennheiser 3000 / 5000 (SK 5212, SK 50…)': 'Sennheiser 3000 / 5000 mic (SK 5212, SK 50…)',
    'Micro Sennheiser evolution (ew G2 / G3 / G4)': 'Sennheiser evolution mic (ew G2 / G3 / G4)',
    'Micro Shure analogique (UR, ULX, SLX, BLX)': 'Shure analogue mic (UR, ULX, SLX, BLX)',
    'Micro Wisycom analogique (MTP, MRK)': 'Wisycom analogue mic (MTP, MRK)',
    'Morse (CW)': 'Morse (CW)',
    'Multiplex stéréo à porteuse pilote 19 kHz (comme la radio FM) : gauche / droite séparés si le pilote est là, sinon mono.': 'Stereo multiplex with a 19 kHz pilot (like FM radio): left / right separated if the pilot is there, otherwise mono.',
    'Mélanger tous les canaux': 'Mix all channels',
    'NONE-d50 : pas de compander, désaccentuation 50 µs': 'NONE-d50: no compander, 50 µs de-emphasis',
    'NONE-d75 : pas de compander, désaccentuation 75 µs': 'NONE-d75: no compander, 75 µs de-emphasis',
    "Ne note pas les signaux à moins de 100 kHz d'une fréquence de ta liste (tes propres émetteurs).": 'Does not log signals within 100 kHz of a frequency in your list (your own transmitters).',
    'Niveau RF': 'RF level',
    'Note aussi chaque signal détecté dans le journal principal (et son export CSV).': 'Also writes each detected signal to the main log (and its CSV export).',
    'Ouvre le dossier des enregistrements IQ.': 'Opens the IQ recordings folder.',
    'Pas encore testé avec un vrai SDR : dis-moi ce que ça donne !': 'Not yet tested with a real SDR: tell me how it goes!',
    'SDR : fonction en bêta.': 'SDR: beta feature.',
    'Pause / lecture.': 'Pause / play.',
    'Persistance': 'Persistence',
    'Pilote / données': 'Pilot / data',
    'Porteuse pure rendue en bip de 700 Hz, filtre étroit 500 Hz.': 'Pure carrier turned into a 700 Hz beep, narrow 500 Hz filter.',
    "Position dans l'enregistrement : glisse pour t'y déplacer.": 'Position in the recording: drag to move around.',
    'PothosSDR': 'PothosSDR',
    'Près de': 'Near',
    'Préréglage :': 'Preset:',
    "Préréglage par type d'appareil : déviation, largeur du canal, bande audio, désaccentuation, compander.\nValeurs de départ (fiches techniques), à ajuster à l'oreille : non vérifiées sur les vrais appareils.": 'Preset per type of device: deviation, channel width, audio band, de-emphasis, compander.\nStarting values (data sheets), to be adjusted by ear: not checked on the real devices.',
    'Quitte la relecture.': 'Leaves playback.',
    'RTL-SDR': 'RTL-SDR',
    'Radio FM (bande 87,5–108)': 'FM radio (87.5–108 band)',
    'Radioamateur phonie BLU haute (USB)': 'Radio amateur voice, upper sideband (USB)',
    "Rejoue un enregistrement IQ (.sigmf-meta / .sigmf-data, aussi ceux d'autres logiciels en ci8 / cu8 / ci16 / cf32) :\nspectre, journal des signaux et écoute comme en direct, sans SDR branché.": 'Plays back an IQ recording (.sigmf-meta / .sigmf-data, also from other software in ci8 / cu8 / ci16 / cf32):\nspectrum, signal log and listening as if live, with no SDR plugged in.',
    'Relire un enregistrement IQ': 'Play back an IQ recording',
    'Remet à zéro le max-hold, la persistance et le waterfall.': 'Resets max hold, persistence and the waterfall.',
    'Réglages SDR (HackRF, RTL-SDR)': 'SDR settings (HackRF, RTL-SDR)',
    'Réglages SDR enregistrés': 'SDR settings saved',
    'Résolution (taille de FFT) : plus fin = sépare mieux deux porteuses proches, mais moins de mises à jour par seconde dans chaque FFT.': 'Resolution (FFT size): finer = better separation of two close carriers, but fewer updates per second in each FFT.',
    'Résolution :': 'Resolution:',
    'SDR :': 'SDR:',
    'SIGNAL (TEMPS RÉEL)': 'SIGNAL (REAL TIME)',
    'Seuil du journal :': 'Log threshold:',
    "Seuil du journal : tout signal qui passe au-dessus est noté (début, fin, durée, niveau max).\nLes niveaux d'un SDR sont relatifs (dBFS), pas des dBm.": 'Log threshold: any signal that goes above it is logged (start, end, duration, max level).\nSDR levels are relative (dBFS), not dBm.',
    'Squelch :': 'Squelch:',
    "Squelch : coupe le son d'un canal quand son niveau RF est sous ce seuil.": 'Squelch: mutes a channel when its RF level is below this threshold.',
    "Taille maximale d'un enregistrement IQ (⏱ Temps réel) : il s'arrête tout seul au-delà\n(et quand il reste moins de 2 Go sur le disque).": 'Maximum size of an IQ recording (⏱ Real time): it stops on its own beyond that\n(and when less than 2 GB is left on the disk).',
    'Talkie PMR446 / talkie pro (12,5 kHz)': 'PMR446 walkie-talkie / pro walkie-talkie (12.5 kHz)',
    'Temps réel': 'Real time',
    "Tonalité au-dessus de l'audio dans le signal FM : pilote de squelch (Sennheiser, Shure…), données\n(batterie, télécommande) ou pilote stéréo 19 kHz. Sa présence dit que l'émetteur est bien là ;\nle CONTENU (niveau de batterie) n'est pas décodé : protocoles des marques non publiés.": "Tone above the audio in the FM signal: squelch pilot (Sennheiser, Shure…), data\n(battery, remote control) or 19 kHz stereo pilot. Its presence says the transmitter is really there;\nthe CONTENT (battery level) is not decoded: the brands' protocols are not published.",
    'Trouvés :': 'Found:',
    'USB au-dessus de 10 MHz (VHF / UHF comprises) ; LSB en dessous : choisis « BLU basse » dans Mode.': 'USB above 10 MHz (VHF / UHF included); LSB below: choose “Lower sideband” in Mode.',
    'Un SDR remplace (ou complète) un tinySA': 'An SDR replaces (or adds to) a tinySA',
    "V8 : HackRF One / RTL-SDR à la place (ou en plus) d'un tinySA : dossier des outils\n(hackrf_sweep, rtl_power), gains, et comment les installer.": 'V8: HackRF One / RTL-SDR instead of (or as well as) a tinySA: tools folder\n(hackrf_sweep, rtl_power), gains, and how to install them.',
    'V8 : démodule une ou plusieurs fréquences proches avec un HackRF / RTL-SDR (FM, AM),\nniveau de chaque canal, expanseur 2:1 (approximation des companders).': 'V8: demodulates one or more close frequencies with a HackRF / RTL-SDR (FM, AM),\nlevel of each channel, 2:1 expander (approximation of the companders).',
    "V8 : une fenêtre fixe (jusqu'à ~15 MHz sur un HackRF) vue SANS TROU : max-hold,\npersistance, waterfall, journal des signaux brefs, clic = écouter.": 'V8: a fixed window (up to ~15 MHz on a HackRF) seen WITH NO GAPS: max hold,\npersistence, waterfall, log of short signals, click = listen.',
    "Vitesse de relecture (le son n'est rendu qu'en ×1).": 'Playback speed (sound only at ×1).',
    'Volume :': 'Volume:',
    'Volume.': 'Volume.',
    'Waterfall : le temps descend (≈ 20 lignes par seconde).': 'Waterfall: time goes downwards (≈ 20 lines per second).',
    'Zadig': 'Zadig',
    'aucune sortie son trouvée': 'no audio output found',
    'automatique (PATH, PothosSDR, dossier « outils »)': 'automatic (PATH, PothosSDR, “outils” folder)',
    'balayage en pause (écoute)': 'sweep paused (listening)',
    'disque presque plein': 'disk almost full',
    'fichier .sigmf-data introuvable à côté': '.sigmf-data file not found next to it',
    'flux coupé': 'stream cut',
    "fréquence d'échantillonnage absente": 'sample rate missing',
    'lancement : ': 'start: ',
    'ne sont pas des dBm étalonnés': 'are not calibrated dBm',
    'numériques': 'digital ones',
    'proches': 'close together',
    'analogiques': 'analogue mics',
    'ouvert': 'open',
    'outil : ': 'tool: ',
    "s'écoutent (FM large) ; les": 'can be listened to (wide FM); the',
    'taille maximale atteinte': 'maximum size reached',
    'Écouter': 'Listen',
    '×2 (sans son)': '×2 (no sound)',
    '×4 (sans son)': '×4 (no sound)',
    "à côté de l'appli.": 'next to the app.',
    '≈ EVO : Sennheiser evolution (ew G2 / G3 / G4, HDX)': '≈ EVO: Sennheiser evolution (ew G2 / G3 / G4, HDX)',
    '≈ Lectrosonics (mode SR / LEX)': '≈ Lectrosonics (SR / LEX mode)',
    '≈ SEN : Sennheiser 3000 / 5000 (HiDyn plus)': '≈ SEN: Sennheiser 3000 / 5000 (HiDyn plus)',
    '≈ Shure analogique': '≈ Shure analogue',
    '≈ Wisycom ENC (voix, plat, pré-accentuation réduite)': '≈ Wisycom ENC (voice, flat, reduced pre-emphasis)',
    '≈ Wisycom ENC 1.2 (dynamique réduite)': '≈ Wisycom ENC 1.2 (reduced dynamics)',
    '≈ Wisycom ENR (réduction de bruit, coupe le haut)': '≈ Wisycom ENR (noise reduction, cuts the highs)',
    '≈ Wisycom ENR 1.2 (dynamique réduite)': '≈ Wisycom ENR 1.2 (reduced dynamics)',
    "≈ Wisycom ENS (live, plus d'air)": '≈ Wisycom ENS (live, more air)',
    '⏱ Temps réel': '⏱ Real time',
    '⏱ Temps réel (SDR)': '⏱ Real time (SDR)',
    '⏱ Temps réel autour de cette fréquence…': '⏱ Real time around this frequency…',
    '⏱ Temps réel avec le SDR…': '⏱ Real time with the SDR…',
    "⏹ Arrêter l'enregistrement": '⏹ Stop recording',
    '⏹ Revenir au direct': '⏹ Back to live',
    "⏺ Enregistrer l'IQ": '⏺ Record IQ',
    '▶ Relire': '▶ Play',
    '▶ Écouter': '▶ Listen',
    "⚠ L'écoute 🎧 utilise déjà le SDR : arrête-la d'abord.": '⚠ Listening 🎧 is already using the SDR: stop it first.',
    '⚠ Le temps réel ⏱ utilise déjà le SDR : clique sur son spectre pour écouter.': '⚠ Real time ⏱ is already using the SDR: click its spectrum to listen.',
    "⚠ Les niveaux d'un SDR": '⚠ SDR levels',
    "⚠ SATURATION : baisse le gain (Outils › 📡) ou retire l'ampli": '⚠ OVERLOAD: lower the gain (Tools › 📡) or turn off the amplifier',
    '✏ Réglages à la main': '✏ Manual settings',
    '🎧 Clic sur le spectre pour écouter': '🎧 Click the spectrum to listen',
    '🎧 Écouter': '🎧 Listen',
    '🎧 Écouter avec le SDR': '🎧 Listen with the SDR',
    '🎧 Écouter avec le SDR…': '🎧 Listen with the SDR…',
    '🎧 écoute en cours : balayage du SDR en pause': '🎧 listening: SDR sweep paused',
    "📂 Fin de l'enregistrement.": '📂 End of the recording.',
    '📂 Relire un enregistrement…': '📂 Play back a recording…',
    '📡 Réglages SDR': '📡 SDR settings',
    '📡 Réglages SDR (HackRF, RTL-SDR)…': '📡 SDR settings (HackRF, RTL-SDR)…',
    "🔇 Couper l'écoute": '🔇 Stop listening',
}

TEMPLATES = {
    ' · pilote {} kHz': ' · pilot {} kHz',
    ' · ⚠ {} trop loin (ou au-delà de 4) : pas écoutée(s)': ' · ⚠ {} too far (or beyond 4): not played',
    ' — {} débranché ou occupé ?': ' — {} unplugged or in use?',
    'Fenêtre du SDR centrée sur {} MHz : {} canal(aux) démodulé(s)': 'SDR window centred on {} MHz: {} channel(s) demodulated',
    'Fichier illisible : {}': 'Unreadable file: {}',
    'Impossible de lancer {} : {}': 'Cannot start {}: {}',
    'Temps réel · charge {} % · crête {} dBFS': 'Real time · load {} % · peak {} dBFS',
    "erreur d'écriture ({})": 'write error ({})',
    'format IQ « {} » non géré (ci8, cu8, ci16_le, cf32_le)': 'IQ format “{}” not supported (ci8, cu8, ci16_le, cf32_le)',
    'signal {} MHz {} dBFS': 'signal {} MHz {} dBFS',
    'signal {} MHz, {} dBFS, {} s': 'signal {} MHz, {} dBFS, {} s',
    'sortie son indisponible ({})': 'audio output unavailable ({})',
    '{} Go': '{} GB',
    '{} Mo': '{} MB',
    '{} introuvable (outils {} : PothosSDR, ou Outils › 📡 Réglages SDR).': '{} not found ({} tools: PothosSDR, or Tools › 📡 SDR settings).',
    '{} introuvable : installe les outils {} (PothosSDR sous Windows) ou indique leur dossier dans Outils › 📡 Réglages SDR.': '{} not found: install the {} tools (PothosSDR on Windows) or give their folder in Tools › 📡 SDR settings.',
    '{} muet depuis {} s': '{} silent for {} s',
    '{} pas lancé (aucune bande ?)': '{} not started (no band?)',
    '{} prêt ({})': '{} ready ({})',
    "{} s'est arrêté ({}) — {} débranché ?": '{} stopped ({}) — {} unplugged?',
    '≈ {} MHz ({} MS/s)': '≈ {} MHz ({} MS/s)',
    '⏱ {} : temps réel {} MHz ± {} MHz': '⏱ {}: real time {} MHz ± {} MHz',
    '⏹ Enregistrement arrêté{} — {} dans {}.sigmf-data': '⏹ Recording stopped{} — {} in {}.sigmf-data',
    '⏺ Enregistrement IQ : {}.sigmf-data': '⏺ IQ recording: {}.sigmf-data',
    '⏺ … ({} Mo/s)': '⏺ … ({} MB/s)',
    '⚠ Enregistrement illisible : {}': '⚠ Unreadable recording: {}',
    '⚠ Enregistrement impossible : {}': '⚠ Cannot record: {}',
    '⚠ Temps réel arrêté : {}': '⚠ Real time stopped: {}',
    '⚠ le PC ne suit pas ({} %) : réduis la largeur': "⚠ the PC can't keep up ({} %): reduce the width",
    "⚠ {} : les niveaux s'affichent quand même.": '⚠ {}: the levels are shown anyway.',
    '⚠ Écoute arrêtée : {}': '⚠ Listening stopped: {}',
    '✗ {} introuvable': '✗ {} not found',
    '🎧 {} : écoute autour de {} MHz': '🎧 {}: listening around {} MHz',
    '🎧 {} MHz': '🎧 {} MHz',
    '📂 Relecture : {} · {} MHz · {} MS/s · {} s': '📂 Playback: {} · {} MHz · {} MS/s · {} s',
}

SAME_TEMPLATES = [
    '8.0-dev (base {})',
    'SDR {}',
    'iq_{}_{}MHz',
]
# ---- étape 6 : écouter de partout, ⏺ WAV, 🔁 balayage d'écoute, 📱 écoute sur le téléphone
EXACT.update({
    "Coupe le son de ce PC (la page web 🎧 Écoute continue d'en recevoir).":
        "Mutes this PC (the 🎧 Listen web page still receives the sound).",
    "Enregistre ce que tu entends (fichier WAV 48 kHz stéréo) dans le dossier des journaux,\n« enregistrements_audio » : pour garder la preuve d'un brouilleur, d'un larsen, d'une coupure.":
        "Records what you hear (48 kHz stereo WAV file) in the logs folder,\n“enregistrements_audio”: to keep proof of an interferer, feedback, a dropout.",
    "Le PC écoute avec son SDR (HackRF, RTL-SDR…). Touche 🎧 sur un micro : le son arrive ici, avec un petit retard. Code PIN demandé (celui du PC). Les micros numériques ne s'écoutent pas.":
        "The PC listens with its SDR (HackRF, RTL-SDR…). Tap 🎧 on a mic: the sound arrives here, with a small delay. PIN code required (the PC's). Digital mics cannot be listened to.",
    "Les fréquences cochées ne tiennent pas dans une seule fenêtre du SDR : il passe de l'une à\nl'autre et s'arrête là où ça parle (niveau au-dessus du squelch ; squelch ouvert : 12 dB\nau-dessus du canal le plus calme vu),\nle temps de la phrase. Comme un scanner. Quelques dixièmes de seconde de blanc à chaque saut.":
        "The ticked frequencies do not fit in one SDR window: it goes from one to\nthe other and stops where someone talks (level above the squelch; squelch open: 12 dB\nabove the quietest channel seen),\nfor the length of the sentence. Like a scanner. A few tenths of a second of silence at each hop.",
    "Temps passé sur une fenêtre où rien ne parle.": "Time spent on a window where nobody talks.",
    "WEB": "WEB",
    "requête": "request",
    "Écoute": "Listen",
    "Écouter un micro analogique sur le téléphone, avec le SDR du PC": "Listen to an analogue mic on the phone, with the PC's SDR",
    "⏱ Temps réel autour (SDR)": "⏱ Real time around it (SDR)",
    "⏺ Enregistrer le son": "⏺ Record the sound",
    "⏹ Arrêter l'enregistrement": "⏹ Stop recording",
    "⏺ Son enregistré : {}": "⏺ Sound recorded: {}",
    "⚠ Enregistrement arrêté : {}": "⚠ Recording stopped: {}",
    "⚠ Enregistrement impossible : {}": "⚠ Recording impossible: {}",
    "📱 Écoute arrêtée depuis le téléphone.": "📱 Listening stopped from the phone.",
    "📱 Écoute demandée depuis le téléphone : {} MHz": "📱 Listening requested from the phone: {} MHz",
    "🔁 Balayage d'écoute": "🔁 Listening scan",
    "🔇 Son seulement sur le téléphone": "🔇 Sound on the phone only",
    "🔊 Activer le son ici": "🔊 Turn on sound here",
    "🎧 Écouter avec le SDR": "🎧 Listen with the SDR",
    "🎧 Écouter": "🎧 Listen",
    "Autre fréquence (MHz)": "Other frequency (MHz)",
    "Pas d'écoute en cours": "Not listening",
    "🔊 Son actif": "🔊 Sound on",
    "Son impossible sur ce navigateur": "Sound not possible in this browser",
})
TEMPLATES.update({
    "🔁 Balayage d'écoute : {} fenêtres du SDR, {} fréquence(s).": "🔁 Listening scan: {} SDR windows, {} frequency(ies).",
    "{} s par fenêtre": "{} s per window",
})
SAME_TEMPLATES += ["ecoute_{}_{}MHz.wav", "📍 {}"]
# morceaux de la page web propres à la V8 (vue 🎧 Écoute), ajoutés à lang_en.WEB au chargement
WEB = [
    ("🔊 Activer le son ici", "🔊 Turn on sound here"),
    ("Le PC écoute avec son SDR (HackRF, RTL-SDR…). Touche 🎧 sur un micro : le son arrive ici, avec un petit retard. Code PIN demandé (celui du PC). Les micros numériques ne s'écoutent pas.",
     "The PC listens with its SDR (HackRF, RTL-SDR…). Tap 🎧 on a mic: the sound arrives here, with a small delay. PIN code required (the PC's). Digital mics cannot be listened to."),
    ('placeholder="Autre fréquence (MHz)"', 'placeholder="Other frequency (MHz)"'),
    (">🎧 Écouter</button>", ">🎧 Listen</button>"),
    ('"🎧 Écouter"', '"🎧 Listen"'),
    ('"■ Arrêter"', '"■ Stop"'),
    ('"Pas d\'écoute en cours"', '"Not listening"'),
    ('"Son impossible sur ce navigateur"', '"Sound not possible in this browser"'),
    ('"🔊 Son actif"', '"🔊 Sound on"'),
    ('"Refusé ("', '"Refused ("'),
]
WEB.append(('"Code PIN incorrect."', '"Wrong PIN code."'))
# ---- étape 7 : fiches des SDR, WiNRADiO, surveillance pendant l'écoute
for _k in ("AudioPlaybackStreamCallback", "AudioStreamCallback", "Bandwidth", "BitsPerSample", "ChannelCount",
           "CloseDevice", "DDC1PlaybackStreamCallback", "DDC1StreamCallback", "DDC2PreprocessedStreamCallback",
           "DDC2StreamCallback", "DevicePath", "EEPROMVersion", "FWVersion", "FrontEndFrequencyStep",
           "FrontEndMaxFrequency", "FrontEndMaxHFFrequency", "FrontEndMinFrequency", "FrontEndWindowWidth",
           "GetDDC1Count", "GetDDCInfo", "GetDeviceInfo", "GetIFSpectrumCompensation", "HWVersion", "HardwareOptions",
           "IFCallback", "InterfaceType", "OpenDevice", "PATH", "SampleRate", "SerialNumber", "SetAttenuator",
           "SetCallbacks", "SetDDC1", "SetDDC1Frequency", "SetDDC1Mode", "SetFrontEndFrequency", "SetPower",
           "SetPreamplifier", "StartDDC1", "StartSweeping", "StopDDC1", "StopSweeping", "SweepingCallback",
           "WINFUNCTYPE", "WinDLL", "G39DDCAPI.dll", "SoapySDR", "ADALM-Pluto", "Airspy HF+", "Airspy HF+ Discovery",
           "Airspy Mini", "Airspy R2", "Airspy R2 / Mini", "Ettus USRP", "Ettus USRP B200 / B210", "HackRF One / Pro",
           "HackRF Pro", "LimeSDR", "LimeSDR Mini", "RTL-SDR Blog V3", "RTL-SDR Blog V4", "SDRplay RSP (1A, 1B, dx, duo)",
           "SDRplay RSP1A", "SDRplay RSPduo", "SDRplay RSPdx / RSPdx-R2", "WiNRADiO G39DDC", "WiNRADiO G39DDC Excelsior",
           "WiNRADiO G65DDC", "bladeRF 2.0 micro", "winradio.com (doc + G39DDCAPI.h)", "winradio.com (doc + G65DDCAPI.h)",
           "C:\\Program Files (x86)\\WiNRADiO", "C:\\Program Files (x86)\\WiNRADiO\\G39DDC",
           "C:\\Program Files\\WiNRADiO", "C:\\Program Files\\WiNRADiO\\G39DDC", "Gain"):
    EXACT[_k] = _k
EXACT.update({
    "  (pas pris en charge)": "  (not supported)",
    "(Windows) : HackRF / RTL-SDR :": "(Windows): HackRF / RTL-SDR:",
    "(outils + pilotes, pilote USB avec": "(tools + drivers, USB driver with",
    "+ le module du fabricant + les": "+ the manufacturer's module + the",
    "0 – 88 MHz seulement : pas de micros UHF. Pas pris en charge (API différente : canaux DDC multiples).":
        "0 – 88 MHz only: no UHF mics. Not supported (different API: multiple DDC channels).",
    "100 kHz – 6 GHz, 8 bits ; mode 16 bits (ENOB 9 à 11) à bas débit, pas encore utilisé par les outils hackrf_* (supposé). Entrée max supposée comme le One.":
        "100 kHz – 6 GHz, 8 bits; 16-bit mode (ENOB 9 to 11) at low rates, not yet used by the hackrf_* tools (assumed). Max input assumed the same as the One.",
    "12 bits (10,4 ENOB), 10 MS/s, ~9 MHz sans repliement. Débits pas multiples de 240 kHz : son rééchantillonné.":
        "12 bits (10.4 ENOB), 10 MS/s, ~9 MHz alias-free. Rates not multiples of 240 kHz: audio resampled.",
    "12 bits ; en USB 2 le débit utile tient autour de 4 MS/s.": "12 bits; over USB 2 the usable rate is about 4 MS/s.",
    "12 bits, jusqu'à 56 MHz ; entrée max −15 dBm (fiche).": "12 bits, up to 56 MHz; max input −15 dBm (datasheet).",
    "12 bits, jusqu'à 6 MHz de vue (10 MS/s possibles).": "12 bits, up to 6 MHz view (10 MS/s possible).",
    "12 bits, jusqu'à 61,44 MS/s.": "12 bits, up to 61.44 MS/s.",
    "12 bits, jusqu'à ~30 MS/s.": "12 bits, up to ~30 MS/s.",
    "14 bits jusqu'à ~6 MS/s (moins de bits au-delà, jusqu'à 10 MHz de large). Bien plus de dynamique qu'un 8 bits : un micro faible à côté d'un émetteur fort reste visible.":
        "14 bits up to ~6 MS/s (fewer bits above, up to 10 MHz wide). Much more dynamic range than 8 bits: a weak mic next to a strong transmitter stays visible.",
    "14 bits, 10 MHz, 3 entrées d'antenne (choisies dans le logiciel SDRplay).":
        "14 bits, 10 MHz, 3 antenna inputs (chosen in the SDRplay software).",
    "16 bits à 100 MS/s. Balayage matériel calibré en dBm. Flux IQ (DDC1) jusqu'à 4 MHz (2 canaux) ou 6 MHz (mode large) : débits demandés au récepteur. Piloté par sa DLL Windows G39DDCAPI.dll.":
        "16 bits at 100 MS/s. Hardware sweep calibrated in dBm. IQ stream (DDC1) up to 4 MHz (2 channels) or 6 MHz (wide mode): rates asked from the receiver. Driven through its Windows DLL G39DDCAPI.dll.",
    "8 bits : environ 48 dB de dynamique dans la fenêtre ; un émetteur fort tout près sature vite. Ne pas dépasser −5 dBm à l'entrée.":
        "8 bits: about 48 dB of dynamic range in the window; a strong transmitter close by saturates it quickly. Do not exceed −5 dBm at the input.",
    "8 bits, 2,4 MS/s stables (≈ 1,9 MHz utiles) : une seule petite fenêtre.":
        "8 bits, 2.4 MS/s stable (≈ 1.9 MHz usable): a single small window.",
    ": choisis-le dans la liste des ports (ou comme 2ᵉ appareil). Il balaye tes bandes, et il sait aussi":
        ": choose it in the port list (or as the 2nd device). It sweeps your bands, and it can also",
    "Ajouté aux niveaux de ce SDR pendant l'écoute (dBFS -> dBm à peu près), pour que la\nsurveillance pendant l'écoute ait la même échelle que le tinySA. 0 pour un WiNRADiO\n(déjà en dBm). Le plus juste : la calibration automatique avec un tinySA.":
        "Added to this SDR's levels while listening (dBFS -> roughly dBm), so that\nmonitoring while listening uses the same scale as the tinySA. 0 for a WiNRADiO\n(already in dBm). Most accurate: automatic calibration with a tinySA.",
    "Ampli d'entrée": "Input amp",
    "Ampli d'entrée +14 dB": "Input amp +14 dB",
    "Atténuateur (0 = automatique)": "Attenuator (0 = automatic)",
    "Atténuateur (< 60 MHz)": "Attenuator (< 60 MHz)",
    "Comme le V3 avec la HF intégrée (convertisseur) ; 8 bits, 2,4 MS/s.":
        "Like the V3 with built-in HF (converter); 8 bits, 2.4 MS/s.",
    "Correction de niveau (écoute) :": "Level correction (listening):",
    "Deux tuners : 10 MHz avec un seul, 2 MHz chacun en double tuner (non géré ici : un seul tuner).":
        "Two tuners: 10 MHz with one, 2 MHz each in dual-tuner mode (not handled here: one tuner).",
    "Dossier qui contient les outils (hackrf_sweep, rtl_power, rx_power…) ou la DLL WiNRADiO.\nVide = recherche automatique.":
        "Folder containing the tools (hackrf_sweep, rtl_power, rx_power…) or the WiNRADiO DLL.\nEmpty = automatic search.",
    "Débits : {} MS/s · fenêtre utile jusqu'à {} MHz": "Rates: {} MS/s · usable window up to {} MHz",
    "Entrée max conseillée : {} dBm": "Recommended max input: {} dBm",
    "G39DDC : aucun type de DDC1 disponible": "G39DDC: no DDC1 type available",
    "G39DDC : balayage pas lancé": "G39DDC: sweep not started",
    "G39DDCAPI.dll introuvable : installe le logiciel WiNRADiO G39DDC (il installe la DLL) ou indique son dossier dans 📡 Réglages SDR.":
        "G39DDCAPI.dll not found: install the WiNRADiO G39DDC software (it installs the DLL) or give its folder in 📡 SDR settings.",
    "Gain (linéarité 0 – 21)": "Gain (linearity 0 – 21)",
    "Gain (réduction LNA + IF)": "Gain (LNA + IF reduction)",
    "Gain du tuner": "Tuner gain",
    "Gains de ce modèle": "Gains of this model",
    "HF 0,5 kHz – 31 MHz et VHF 64 – 260 MHz : PAS d'UHF (micros 470-694 hors de portée). Très grande dynamique (110 dB BDR en HF).":
        "HF 0.5 kHz – 31 MHz and VHF 64 – 260 MHz: NO UHF (470-694 mics out of range). Very high dynamic range (110 dB BDR on HF).",
    "Installer": "Install",
    "LNA (gain RF)": "LNA (RF gain)",
    "Mon SDR :": "My SDR:",
    "Même électronique de réception que le RSP1B (14 bits, 10 MHz).": "Same receive electronics as the RSP1B (14 bits, 10 MHz).",
    "Niveaux en dBFS : à caler sur un tinySA (offset)": "Levels in dBFS: to be matched to a tinySA (offset)",
    "Niveaux en vrais dBm (calibrés par l'appareil)": "Levels in real dBm (calibrated by the device)",
    "Pendant l'écoute, le spectre de la fenêtre du SDR sert aussi à surveiller tes fréquences\nqui y tombent (si le SDR est ton appareil de surveillance). Un tinySA branché garde\nla surveillance de tout.":
        "While listening, the SDR window's spectrum is also used to monitor your frequencies\nthat fall in it (if the SDR is your monitoring device). A connected tinySA keeps\nmonitoring everything.",
    "Préampli": "Preamp",
    "Réglages SDR": "SDR settings",
    "Source : {}": "Source: {}",
    "Ton SDR : l'appli adapte les débits, la largeur de la fenêtre, les gains et l'échelle\ndes niveaux à ses caractéristiques (bits, plage, entrée max).":
        "Your SDR: the app adapts the rates, the window width, the gains and the level\nscale to its characteristics (bits, range, max input).",
    "Trop de gain = le SDR sature et invente des signaux (intermod interne) ; trop peu = les\nmicros faibles disparaissent dans le bruit. Commence au milieu.":
        "Too much gain = the SDR saturates and invents signals (internal intermod); too little = weak\nmics disappear into the noise. Start in the middle.",
    "VGA (gain bande de base)": "VGA (baseband gain)",
    "WiNRADiO : pilote Windows seulement.": "WiNRADiO: Windows driver only.",
    "WiNRADiO G39DDC introuvable ou déjà utilisé (OpenDevice a échoué).": "WiNRADiO G39DDC not found or already in use (OpenDevice failed).",
    "automatique (PATH, PothosSDR, dossier « outils », dossier WiNRADiO)": "automatic (PATH, PothosSDR, “outils” folder, WiNRADiO folder)",
    "dynamique théorique ≈ {} dB": "theoretical dynamic range ≈ {} dB",
    "démoduler": "demodulate",
    "fiche (non relue)": "datasheet (not re-read)",
    "linéarité": "linearity",
    "pour écouter un micro analogique.": "to listen to an analogue mic.",
    "{} bits": "{} bits",
    "⚠ {} : hors de la plage du {} ({} – {} MHz).": "⚠ {}: outside the range of the {} ({} – {} MHz).",
    "📡 Le tinySA continue de surveiller toute ta liste pendant l'écoute.": "📡 The tinySA keeps monitoring your whole list while you listen.",
    "📡 Surveillance pendant l'écoute : {} – {} MHz ({} de tes fréquences).": "📡 Monitoring while listening: {} – {} MHz ({} of your frequencies).",
})
TEMPLATES.update({
    "WiNRADiO G39DDC · n° {}": "WiNRADiO G39DDC · no. {}",
    "G39DDC ouvert : n° {}, {}–{} MHz, pas {} Hz, fenêtre {} MHz": "G39DDC open: no. {}, {}–{} MHz, step {} Hz, window {} MHz",
    "WiNRADiO G39DDC muet depuis {} s": "WiNRADiO G39DDC silent for {} s",
    "{} : {} à {}, par pas de {}.": "{}: {} to {}, in steps of {}.",
    "G39DDC : {} a échoué": "G39DDC: {} failed",
    "{} introuvable (outils {} : PothosSDR / SoapySDR, ou 📡 Réglages SDR).": "{} not found ({} tools: PothosSDR / SoapySDR, or 📡 SDR settings).",
    "balayage {}–{} MHz (front-end), FFT {}": "sweep {}–{} MHz (front end), FFT {}",
})
SAME_TEMPLATES += [" (ENOB {})", "{} : {} – {} MHz"]
# ---- étape 7 : réglages SDR simplifiés
EXACT.update({
    "1. Installe PothosSDR (SoapySDR + modules Airspy, Lime, Pluto, UHD, bladeRF). 2. Ajoute les rx_tools (rx_power, rx_sdr). 3. Branche le SDR : il doit apparaître dans « SoapySDRUtil --find ».":
        "1. Install PothosSDR (SoapySDR + Airspy, Lime, Pluto, UHD, bladeRF modules). 2. Add the rx_tools (rx_power, rx_sdr). 3. Plug in the SDR: it must show up in “SoapySDRUtil --find”.",
    "1. Installe l'API SDRplay (site sdrplay.com). 2. Installe PothosSDR (SoapySDR). 3. Ajoute le module SoapySDRPlay3 et les rx_tools (rx_power, rx_sdr).":
        "1. Install the SDRplay API (sdrplay.com). 2. Install PothosSDR (SoapySDR). 3. Add the SoapySDRPlay3 module and the rx_tools (rx_power, rx_sdr).",
    "Basse (près des scènes, émetteurs forts)": "Low (near the stages, strong transmitters)",
    "Comment l'installer ?": "How to install it?",
    "Fiche technique, gains étage par étage, dossier des outils, correction de niveau.":
        "Datasheet, gains stage by stage, tools folder, level correction.",
    "Haute (loin, micros faibles)": "High (far away, weak mics)",
    "Installe PothosSDR (il contient hackrf_sweep, hackrf_transfer et les pilotes). Si Windows ne voit pas le HackRF : pilote WinUSB avec Zadig.":
        "Install PothosSDR (it contains hackrf_sweep, hackrf_transfer and the drivers). If Windows does not see the HackRF: WinUSB driver with Zadig.",
    "Installe PothosSDR (rtl_power, rtl_sdr). Pilote WinUSB avec Zadig (choisir « Bulk-In, Interface 0 »).":
        "Install PothosSDR (rtl_power, rtl_sdr). WinUSB driver with Zadig (choose “Bulk-In, Interface 0”).",
    "Installe le logiciel WiNRADiO G39DDC (il installe G39DDCAPI.dll et le pilote). Le récepteur doit être reconnu par son propre logiciel ; ferme ce logiciel avant de lancer la surveillance.":
        "Install the WiNRADiO G39DDC software (it installs G39DDCAPI.dll and the driver). The receiver must be recognised by its own software; close that software before starting monitoring.",
    "Installer {}": "Install {}",
    "Les étapes d'installation pour ce SDR (logiciels à installer sous Windows).": "The install steps for this SDR (software to install on Windows).",
    "Règle tous les gains du SDR d'un coup. Basse : près des scènes, quand des émetteurs forts\nsont tout près (évite la saturation). Haute : antenne loin, micros faibles.":
        "Sets all the SDR's gains at once. Low: near the stages, when strong transmitters\nare close by (avoids saturation). High: antenna far away, weak mics.",
    "Réglages avancés": "Advanced settings",
    "SDR": "SDR",
    "Sensibilité :": "Sensitivity:",
    "fenêtre jusqu'à {} MHz": "window up to {} MHz",
    "niveaux en dBm": "levels in dBm",
    "niveaux à caler": "levels to calibrate",
    "État :": "Status:",
    "✔ Prêt": "✔ Ready",
    "✗ Il manque : {}": "✗ Missing: {}",
})
SAME_TEMPLATES += ["{} – {} MHz"]
# ---- étape 8 : type de signal, santé d'un micro, signaux brefs, enregistrement sur alarme
EXACT.update({
    "Analyse du signal écouté (ou cliqué) : type probable, largeur occupée (99 % de la\npuissance), écart au bruit, tient-il dans un canal de 200 kHz. Repères calculés sur le\nspectre : à confirmer à l'oreille.":
        "Analysis of the signal you listen to (or click): likely type, occupied bandwidth (99 % of the\npower), margin above noise, does it fit in a 200 kHz channel. Estimates computed from the\nspectrum: confirm by ear.",
    "BREF": "BREF",
    "ENREGISTRÉ (alarme)": "RECORDED (alarm)",
    "FM large (≈ 50 – 250 kHz) : micro HF ou ears analogique. Il s'écoute (🎧).": "Wide FM (≈ 50 – 250 kHz): analogue wireless mic or IEM. It can be listened to (🎧).",
    "FM large avec pilote stéréo 19 kHz : ears analogique en stéréo ou radio FM.": "Wide FM with a 19 kHz stereo pilot: analogue stereo IEM or FM radio.",
    "FM stéréo (ears / radio)": "Stereo FM (IEM / radio)",
    "FM étroite (10 – 50 kHz) : talkie, PMR446, intercom, télémétrie.": "Narrow FM (10 – 50 kHz): walkie-talkie, PMR446, intercom, telemetry.",
    "FM étroite (talkie)": "Narrow FM (walkie-talkie)",
    "IQ enregistré 15 s (temps réel)": "IQ recorded 15 s (real time)",
    "Le temps réel voit des signaux de quelques millisecondes, que le balayage rate. Sur une\nfréquence « doit rester libre » de la fenêtre, il lève une alarme CONFLIT (signal bref),\nnotée au journal, qui se termine seule après 1 minute.":
        "Real time sees signals lasting a few milliseconds, which the sweep misses. On a\n“must stay free” frequency in the window, it raises a CONFLICT alarm (short signal),\nlogged, which ends by itself after 1 minute.",
    "Micro / ears FM analogique": "Analogue FM mic / IEM",
    "Micro / ears numérique": "Digital mic / IEM",
    "Pas de signal assez fort à cette fréquence.": "No strong enough signal at this frequency.",
    "Plateau large (5 – 8 MHz) et plat : un multiplex TNT. Les micros doivent l'éviter.": "Wide (5 – 8 MHz) flat plateau: a DTT multiplex. Mics must avoid it.",
    "Plateau plat de 150 kHz à 1 MHz : micro ou ears numérique (codec), DECT, données. Ne s'écoute pas.": "Flat plateau from 150 kHz to 1 MHz: digital mic or IEM (codec), DECT, data. Cannot be listened to.",
    "Plus de 1 MHz de large sans être plat : bloc numérique (WMAS, Spectera ?), vidéo HF, LTE / 5G, ou plusieurs signaux collés.":
        "More than 1 MHz wide without being flat: digital block (WMAS, Spectera?), wireless video, LTE / 5G, or several signals side by side.",
    "Porteuse pure": "Pure carrier",
    "Quand une alarme (conflit, absent) part sur une fréquence de la fenêtre écoutée, le son des\n10 secondes d'avant et des 10 suivantes est enregistré en WAV (preuve du brouillage),\ndans « enregistrements_audio », et noté au journal.":
        "When an alarm (conflict, absent) goes off on a frequency in the listened window, the sound of the\n10 seconds before and the 10 after is recorded as WAV (proof of the interference),\nin “enregistrements_audio”, and logged.",
    "Quand une alarme part sur une fréquence de la fenêtre, enregistre 15 s d'IQ (toute la\nfenêtre, pour réécouter et analyser après). Gros fichiers : décoché d'office.":
        "When an alarm goes off on a frequency in the window, records 15 s of IQ (the whole\nwindow, to listen and analyse later). Big files: unticked by default.",
    "Rien de net": "Nothing clear",
    "Signal large": "Wide signal",
    "TV numérique (TNT)": "Digital TV (DTT)",
    "Très étroit et stable : porteuse sans modulation (émetteur allumé micro coupé, oscillateur, horloge d'un appareil, intermod d'une porteuse).":
        "Very narrow and stable: unmodulated carrier (transmitter on with mic muted, oscillator, a device's clock, intermod of a carrier).",
    "Type · santé du micro": "Type · mic health",
    "hors fréquence ?": "off frequency?",
    "largeur occupée {} kHz": "occupied bandwidth {} kHz",
    "signal bref de {} s vu par le SDR (temps réel)": "short signal of {} s seen by the SDR (real time)",
    "son de l'alarme : {}": "alarm sound: {}",
    "trop chaud (sature ?)": "too hot (clipping?)",
    "très froid": "very cold",
    "{} dB au-dessus du bruit": "{} dB above noise",
    "⏺ Alarme {} sur {} : son enregistré (10 s avant, 10 s après)…": "⏺ Alarm {} on {}: sound recorded (10 s before, 10 s after)…",
    "⏺ Son de l'alarme enregistré : {}": "⏺ Alarm sound recorded: {}",
    "⏺ Sur alarme : enregistrer l'IQ 15 s": "⏺ On alarm: record 15 s of IQ",
    "⏺ Sur alarme : garder le son (10 s avant, 10 s après)": "⏺ On alarm: keep the sound (10 s before, 10 s after)",
    "⚠ déborde d'un canal de {} kHz": "⚠ spills over a {} kHz channel",
    "⚡ Signal bref sur une fréquence « doit rester libre » = alarme": "⚡ Short signal on a “must stay free” frequency = alarm",
    "✔ tient dans un canal de {} kHz": "✔ fits in a {} kHz channel",
    "🔎 C'est quoi ce signal ? (SDR)": "🔎 What is this signal? (SDR)",
})
TEMPLATES.update({"dérive {} kHz": "drift {} kHz", "dév. ±{} kHz": "dev. ±{} kHz", "pilote {} kHz": "pilot {} kHz"})
SAME_TEMPLATES += ["🔎 {} MHz : ", "alarme_{}_{}MHz.wav"]
# ---- étape 9 : moniteur multicanal SDR
EXACT.update({
    " · dérive sur 10 min : moyenne {} kHz, ± {} kHz": " · drift over 10 min: mean {} kHz, ± {} kHz",
    " · {} hors de la fenêtre (le tinySA ou le balayage s'en occupe)": " · {} outside the window (the tinySA or the sweep handles them)",
    " ⚠ sature": " ⚠ clipping",
    "Aucune de tes fréquences n'est dans la plage de ce SDR.": "None of your frequencies is in this SDR's range.",
    "Combien de micros sont démodulés en même temps (son, déviation, dérive). Plus = plus de calcul.\nLes autres sont mesurés par la FFT et passent à tour de rôle toutes les 5 s.":
        "How many mics are demodulated at the same time (sound, deviation, drift). More = more computing.\nThe others are measured by the FFT and take turns every 5 s.",
    "Coupures de son alors que la RF est bonne : câble, capsule, bouton mute ?": "Sound dropouts while RF is good: cable, capsule, mute button?",
    "Diagnostic": "Diagnosis",
    "Décrochages RF répétés : antenne masquée, trop loin, ou brouillage.": "Repeated RF dropouts: antenna blocked, too far, or interference.",
    "Fenêtre : {} – {} MHz · {} fréquence(s) surveillée(s)": "Window: {} – {} MHz · {} frequency(ies) monitored",
    "Fréquence qui dérive ({} kHz) : pack froid, quartz, mauvais réglage.": "Frequency drifting ({} kHz): cold pack, crystal, wrong setting.",
    "Historique du micro choisi (10 dernières minutes) : RF, bruit, son.": "History of the chosen mic (last 10 minutes): RF, noise, sound.",
    "Lance / arrête le moniteur multicanal.": "Starts / stops the multichannel monitor.",
    "Le SDR qui écoute (il faut ses outils, ou la DLL WiNRADiO).": "The SDR that listens (its tools are needed, or the WiNRADiO DLL).",
    "Moniteur multicanal SDR": "SDR multichannel monitor",
    "Performances : échantillons perdus (le PC ou l'USB ne suit pas), charge du calcul, retard.": "Performance: lost samples (the PC or USB can't keep up), computing load, delay.",
    "Porteuse là mais pas de son : micro coupé (mute) ou pack sans audio.": "Carrier present but no sound: mic muted or pack without audio.",
    "RAS": "All good",
    "RF": "RF",
    "RF = niveau (dBFS) et écart au bruit · Son = RMS / crête (🎧 = récepteur virtuel) ·\nSanté = déviation et dérive · Largeur = 99 % de la puissance · Voisins = marge sur les canaux\nadjacents · Diagnostic = croisement RF + son.":
        "RF = level (dBFS) and margin above noise · Sound = RMS / peak (🎧 = virtual receiver) ·\nHealth = deviation and drift · Width = 99 % of the power · Neighbours = margin over the adjacent\nchannels · Diagnosis = RF + sound combined.",
    "RF trop faible : risque de décrochage (antenne, distance, pile ?).": "RF too weak: dropout risk (antenna, distance, battery?).",
    "Rien à surveiller avec ce SDR.": "Nothing to monitor with this SDR.",
    "Récepteurs virtuels :": "Virtual receivers:",
    "Santé": "Health",
    "Signal fort dans le canal voisin ({} dB sous le canal) : désensibilisation, intermod.": "Strong signal in the adjacent channel ({} dB below the channel): desensitisation, intermod.",
    "Son saturé : gain du pack trop fort (ou chanteur très près).": "Sound clipping: pack gain too high (or singer very close).",
    "Toutes tes fréquences qui tiennent dans la fenêtre du SDR sont mesurées en même temps (niveau, voisins, largeur). Les plus importantes ont en plus un":
        "All your frequencies that fit in the SDR window are measured at the same time (level, neighbours, width). The most important ones also get a",
    "Voisins": "Neighbours",
    "Waterfall du micro choisi (± 150 kHz) : le temps descend.": "Waterfall of the chosen mic (± 150 kHz): time flows down.",
    "kHz autour du micro": "kHz around the mic",
    "qui les démodule : son, déviation, dérive, coupures. Clique une ligne pour l'écouter et voir son waterfall et son historique.":
        "that demodulates them: sound, deviation, drift, dropouts. Click a row to listen and see its waterfall and history.",
    "récepteur virtuel": "virtual receiver",
    "▶ Surveiller": "▶ Monitor",
    "⚙ SDR : {} · {} récepteur(s) virtuel(s)": "⚙ SDR: {} · {} virtual receiver(s)",
    "⚠ Le SDR est déjà pris (écoute ou temps réel) : ferme-les d'abord.": "⚠ The SDR is already in use (listening or real time): close them first.",
    "⚠ Moniteur arrêté : {}": "⚠ Monitor stopped: {}",
    "📡 Moniteur multicanal SDR (tous tes micros, son, santé)…": "📡 SDR multichannel monitor (all your mics, sound, health)…",
})
TEMPLATES.update({
    " · silence {} s": " · silence {} s",
    "📡 {} : {} canaux autour de {} MHz": "📡 {}: {} channels around {} MHz",
    "pertes {} % · charge {} % · retard {} s": "loss {} % · load {} % · delay {} s",
})
SAME_TEMPLATES += ["🎧 {} ({} MHz) : ", "{} / {} dB", "{} dBFS · "]
EXACT["V8 : tous tes micros de la fenêtre du SDR mesurés en même temps (niveau, voisins,\nlargeur) ; les plus importants démodulés (son, déviation, dérive, coupures)."] = \
    "V8: all your mics in the SDR window measured at the same time (level, neighbours,\nwidth); the most important ones demodulated (sound, deviation, drift, dropouts)."
EXACT["📡 Moniteur multicanal"] = "📡 Multichannel monitor"

# ---------------------------------------------------------------- V8 étape 10 : incidents (lot B)
EXACT.update({
    " (sans IQ)": " (no IQ)",
    " : {} dB": ": {} dB",
    " : {} en 10 min": ": {} in 10 min",
    " · dossier : {}": " · folder: {}",
    "Alarme": "Alarm",
    "Aussi pendant ce temps : ": "Also during this time: ",
    "Bruit qui monte": "Noise rising",
    "Choisis dans la chronologie une ligne qui a un dossier.": "Pick a line with a folder in the timeline.",
    "Chronologie": "Timeline",
    "Chronologie du micro": "Mic timeline",
    "Crée tout de suite un dossier d'incident pour le micro choisi (ou le 1er de la liste).":
        "Creates an incident folder right now for the selected mic (or the first one in the list).",
    "Diagnostic RF + son": "RF + audio diagnosis",
    "Dossier": "Folder",
    "Dossier d'incident à rejouer": "Incident folder to replay",
    "Décrochage RF": "RF dropout",
    "Décrochages répétés": "Repeated dropouts",
    "Garde le signal brut (IQ) pour pouvoir REJOUER l'incident et l'écouter.\nGros fichiers : environ 10 à 20 Mo par "
    "seconde selon le SDR.": "Keeps the raw signal (IQ) so you can REPLAY the incident and listen to it.\nBig files: about "
                             "10 to 20 MB per second depending on the SDR.",
    "INCIDENT SDR": "SDR INCIDENT",
    "IQ (SigMF) : {} — {} s, {} MHz autour de {} MHz": "IQ (SigMF): {} — {} s, {} MHz around {} MHz",
    "IQ non gardé (case décochée)": "IQ not kept (box unticked)",
    "Incident": "Incident",
    "Incident noté à la main": "Incident noted by hand",
    "Lance d'abord le moniteur (▶ Surveiller).": "Start the monitor first (▶ Monitor).",
    "Mesures : mesures.json": "Measurements: mesures.json",
    "Mesures autour du moment (trait rouge)": "Measurements around the moment (red line)",
    "Micro choisi": "Selected mic",
    "Ouvre le dossier des incidents.": "Opens the incidents folder.",
    "Ouvre le rapport de l'incident choisi et rejoue son IQ dans le temps réel (son, spectre).":
        "Opens the selected incident's report and replays its IQ in real-time view (sound, spectrum).",
    "Pas d'IQ dans ce dossier : seul le rapport s'ouvre.": "No IQ in this folder: only the report opens.",
    "Pas d’IQ enregistré : {}": "No IQ recorded: {}",
    "Quand un micro a un souci (alarme, décrochage, bruit qui monte, voisin trop fort…), garde\ntout seul ses mesures, un "
    "rapport et l'IQ des secondes AVANT et APRÈS (à rejouer).\nUn dossier toutes les 2 min au plus ; les plus anciens sont "
    "effacés au-delà de 2 Go.": "When a mic has a problem (alarm, dropout, rising noise, strong neighbour…), automatically\n"
                                "keeps its measurements, a report and the IQ of the seconds BEFORE and AFTER (to replay).\n"
                                "At most one folder every 2 min; the oldest are deleted beyond 2 GB.",
    "Rejouer : 📡 Moniteur multicanal › Chronologie › ▶ Rejouer, ou Temps réel › Relire un enregistrement.":
        "Replay: 📡 Multichannel monitor › Timeline › ▶ Replay, or Real time › Replay a recording.",
    "Signal bref inconnu": "Unknown short signal",
    "Signal sur la fréquence": "Signal on the frequency",
    "Tout ce qui est arrivé à tes micros pendant la surveillance (le plus récent en haut).\nDouble-clic sur une ligne avec "
    "un dossier = rejouer l'incident.": "Everything that happened to your mics while monitoring (newest at the top).\n"
                                        "Double-click a line with a folder = replay the incident.",
    "V8 : choisis un dossier d'incident du moniteur multicanal : son rapport s'ouvre et\nson IQ est rejoué dans le temps "
    "réel (écouter, revoir le spectre).": "V8: pick an incident folder from the multichannel monitor: its report opens and\n"
                                         "its IQ is replayed in real-time view (listen, review the spectrum).",
    "Voisin trop fort": "Neighbour too strong",
    "avec l'IQ": "with IQ",
    "dérive": "drift",
    "moniteur arrêté": "monitor stopped",
    "{} MHz, {} s, {} dBFS": "{} MHz, {} s, {} dBFS",
    "⏳ en cours…": "⏳ in progress…",
    "▶ Rejouer": "▶ Replay",
    "📂 Dossiers": "📂 Folders",
    "📦 Dossier d'incident automatique": "📦 Automatic incident folder",
    "📦 Noter un incident": "📦 Note an incident",
    "📦 Rejouer un incident": "📦 Replay an incident",
    "📦 Rejouer un incident SDR…": "📦 Replay an SDR incident…",
})
SAME_TEMPLATES = list(SAME_TEMPLATES) + [
    "<h1>⚠ {} : {} · {} MHz</h1>", "{} : {}{} dB", "<p class='muted'>{} · {}</p>", "<tr><td>{}</td><td>{}</td></tr>",
    "<title>{} · {}</title>", "<text x='{}' y='{}' font-size='10' text-anchor='end' fill='#6b7488'>{} s</text>",
    "<text x='{}' y='{}' font-size='11' fill='{}'>■ {}</text>",
    "<text x='{}' y='{}' font-size='10' text-anchor='end' fill='#6b7488'>{}</text>",
    "<text x='4' y='{}' font-size='10' fill='#6b7488'>{}</text></svg>", "<h2>{}</h2><table><tr><th>{}</th><th>{}</th></tr>",
    "<p class='muted'>{}</p>", "<svg viewBox='0 0 {} {}' width='100%' style='max-width:{}px'>",
    "<line x1='{}' x2='{}' y1='{}' y2='{}' stroke='#ff3b30' stroke-dasharray='4 3'/>",
    "<polyline fill='none' stroke='{}' stroke-width='1.5' points='{}'/>", "incident_{}_{}",
    "<text x='{}' y='{}' font-size='10' fill='#6b7488'>{} s</text>",
    "<rect x='{}' y='{}' width='{}' height='{}' fill='#f7f9fc' stroke='#d8dde8'/>", "<li>{}</li></ul>",
    "<li class='{}'>{}</li>"]

# ---------------------------------------------------------------- V8 étape 11 : répétition, comparaison, Shure, kit
EXACT.update({k: k for k in ("< GET 0 ALL >", "AB", "ALL", "FREQUENCY", "SAMPLE", "UNKN", "UNKNOWN", "[AX][BX]")})
EXACT.update({
    " · décrochages vus seulement par {} : {}, seulement par {} : {}": " · dropouts seen only by {}: {}, only by {}: {}",
    "Adresses :": "Addresses:",
    "Adresses IP des récepteurs (port 2202 par défaut, sinon « adresse:port »).":
        "IP addresses of the receivers (port 2202 by default, otherwise “address:port”).",
    "Aucun récepteur : tape une adresse puis Connecter.": "No receiver: type an address then Connect.",
    "Bruit plus haut qu'en répétition ({} dB)": "Noise higher than in rehearsal ({} dB)",
    "Connecter": "Connect",
    "Diversity A / B": "Diversity A / B",
    "Le plus simple : le kit SDR. Télécharge kit-sdr-windows.zip (pré-release « Kit SDR » du dépôt) et dézippe-le À CÔTÉ "
    "de RF-Technical-Monitor.exe (dossier « kit-sdr ») : hackrf_sweep, rtl_power, rx_tools et SoapySDR sont trouvés tout seuls. "
    "Restent à installer à part : le pilote USB (Zadig), et pour un SDRplay ou un WiNRADiO, le logiciel de la marque.":
        "Easiest: the SDR kit. Download kit-sdr-windows.zip (the “Kit SDR” pre-release of the repository) and unzip it "
        "NEXT TO RF-Technical-Monitor.exe (“kit-sdr” folder): hackrf_sweep, rtl_power, rx_tools and SoapySDR are found "
        "automatically. Still to install separately: the USB driver (Zadig), and for an SDRplay or a WiNRADiO, the "
        "brand's software.",
    "Pile": "Battery",
    "RF = niveau reçu par le récepteur (dBm) · Antenne = A, B ou aucune · Diversity = part du\ntemps sur chaque antenne et "
    "bascules (beaucoup de bascules / « aucune » = antennes à revoir).":
        "RF = level received by the receiver (dBm) · Antenna = A, B or none · Diversity = share of\ntime on each antenna "
        "and switches (many switches / “none” = check the antennas).",
    "RF bien plus faible qu'en répétition ({} dB)": "RF much weaker than in rehearsal ({} dB)",
    "Retient ce qui a été appris pendant la répétition (gardé dans les réglages) : il sert en mode 🎤 Spectacle.":
        "Keeps what was learned during rehearsal (saved in the settings): it is used in 🎤 Show mode.",
    "Rien d'appris pour l'instant : laisse tourner la répétition (30 s par micro au moins).":
        "Nothing learned yet: let the rehearsal run (at least 30 s per mic).",
    "Récepteur": "Receiver",
    "Récepteurs Shure (télémétrie)": "Shure receivers (telemetry)",
    "Se connecte aux récepteurs (et retient les adresses).": "Connects to the receivers (and remembers the addresses).",
    "Son plus fort qu'en répétition ({} dB)": "Sound louder than in rehearsal ({} dB)",
    "Surveillance : comme d'habitude.\n🎭 Répétition : le moniteur APPREND ce qui est normal pour chaque micro (niveau, "
    "bruit, son).\n🎤 Spectacle : il prévient quand un micro s'écarte de sa répétition.":
        "Monitoring: as usual.\n🎭 Rehearsal: the monitor LEARNS what is normal for each mic (level, noise, sound).\n"
        "🎤 Show: it warns when a mic drifts away from its rehearsal.",
    "Tes récepteurs Shure en réseau (ULX-D, QLX-D, SLX-D, Axient Digital…) disent eux-mêmes ce qu'ils reçoivent : niveau "
    "RF, antenne utilisée, son, pile. Tape leur adresse IP (séparées par des virgules) puis":
        "Your networked Shure receivers (ULX-D, QLX-D, SLX-D, Axient Digital…) tell you themselves what they receive: RF "
        "level, antenna in use, sound, battery. Type their IP address (comma-separated) then",
    "V8 : niveau RF, antenne A / B, diversity, son et pile que voient tes récepteurs\nShure en réseau, reliés à ta liste ; "
    "comparés au SDR dans le moniteur multicanal.":
        "V8: RF level, antenna A / B, diversity, sound and battery seen by your networked\nShure receivers, linked to your "
        "list; compared with the SDR in the multichannel monitor.",
    "aucune : {} %": "none: {} %",
    "connexion fermée par le récepteur": "connection closed by the receiver",
    "connexion…": "connecting…",
    "plus de réponse depuis 15 s": "no answer for 15 s",
    "récepteur": "receiver",
    "{} / {} : décalage {} dB (± {})": "{} / {}: offset {} dB (± {})",
    "{} / {} : pas assez de mesures communes": "{} / {}: not enough common measurements",
    "{} bascules": "{} switches",
    "⚠ Pas encore de répétition gardée : passe en 🎭 Répétition pendant les balances.":
        "⚠ No rehearsal saved yet: switch to 🎭 Rehearsal during the soundcheck.",
    "🎤 Comparé à la répétition « {} » ({} micros).": "🎤 Compared with the rehearsal “{}” ({} mics).",
    "🎤 Spectacle (comparer)": "🎤 Show (compare)",
    "🎭 J'apprends : {} micro(s) appris (30 s de mesures chacun au moins).":
        "🎭 Learning: {} mic(s) learned (at least 30 s of measurements each).",
    "🎭 Répétition (apprendre)": "🎭 Rehearsal (learn)",
    "💾 Garder la répétition": "💾 Keep the rehearsal",
    "💾 Répétition gardée : {} micros. Passe en 🎤 Spectacle pour comparer.":
        "💾 Rehearsal saved: {} mics. Switch to 🎤 Show to compare.",
    "📦 avec {}": "📦 with {}",
    "📶 Récepteurs Shure": "📶 Shure receivers",
    "📶 Récepteurs Shure en réseau (télémétrie)…": "📶 Networked Shure receivers (telemetry)…",
})
SAME_TEMPLATES += ["< SET {} METER_RATE {} >"]

# ---------------------------------------------------------------- V8 étape 12 : fondations + compléments (lot D)
EXACT.update({k: k for k in ("ALARM|WARN|FAULT|ERROR|INTERFERENCE|RF_INT_DET", "CLEAR", "NONE", "_lastFL")})
EXACT.update({
    " · stabilité ± {} / ± {} dB": " · stability ± {} / ± {} dB",
    " · {} HORS de la fenêtre : pas surveillées par ce SDR": " · {} OUTSIDE the window: not monitored by this SDR",
    " · {} démodulées en continu": " · {} demodulated continuously",
    " · {} à tour de rôle (toutes les 5 s)": " · {} in turn (every 5 s)",
    " · ⚠ {} critique(s) sans récepteur : le PC ne suit pas, baisse le nombre de micros ou ferme d'autres fenêtres":
        " · ⚠ {} critical one(s) without a receiver: the PC can't keep up, reduce the number of mics or close other windows",
    "1 jour": "1 day",
    "Alerte du récepteur": "Receiver alert",
    "Alertes": "Alerts",
    "Antenne {} presque jamais utilisée : câble, antenne ou booster à vérifier":
        "Antenna {} almost never used: check the cable, antenna or booster",
    "Balance": "Soundcheck",
    "Ce qu'il faut savoir avant d'enregistrer du son.": "What you should know before recording sound.",
    "Ce que le SDR couvre vraiment et ce que le PC arrive à démoduler en ce moment.":
        "What the SDR really covers and what the PC manages to demodulate right now.",
    "Ce qui est arrivé au micro, dans l'ordre. Double-clic = aller à ce moment dans l'IQ.":
        "What happened to the mic, in order. Double-click = go to that moment in the IQ.",
    "Chaque micro dans chaque phase apprise : écart au bruit, bruit de fond, niveau du son.\nUn micro bien plus faible au "
    "show qu'à la balance = antenne masquée, pack mal placé…":
        "Each mic in each learned phase: margin above noise, noise floor, sound level.\nA mic much weaker during the show "
        "than at soundcheck = antenna blocked, pack badly placed…",
    "Charge du calcul": "Processing load",
    "Conservation : {} (réglable dans 📡 Réglages SDR).": "Kept for: {} (adjustable in 📡 SDR settings).",
    "D'accord pour enregistrer ?": "OK to record?",
    "Disque libre": "Free disk",
    "Début du spectacle": "Start of the show",
    "Déconnexions du SDR": "SDR disconnections",
    "Enregistrements gardés :": "Recordings kept:",
    "Enregistrer du son ?": "Record sound?",
    "Exploitation": "Running the show",
    "File du son": "Sound queue",
    "IQ enregistré": "Recorded IQ",
    "Incidents gardés": "Incidents kept",
    "La phase du show : balance, répétition, début, exploitation… (tu peux en taper une autre).\nChaque phase apprise est "
    "gardée à part ; on compare le show à celle qu'on choisit.":
        "The phase of the show: soundcheck, rehearsal, start, running… (you can type another one).\nEach learned phase is "
        "kept separately; the show is compared with the one you choose.",
    "La santé du SDR et du PC : échantillons perdus, retard, charge, mémoire, disque,\ndéconnexions. Orange / rouge = la "
    "surveillance n'est plus complète.":
        "Health of the SDR and the PC: lost samples, delay, load, memory, disk,\ndisconnections. Orange / red = "
        "monitoring is no longer complete.",
    "Le canal voisin monte": "The adjacent channel is rising",
    "Le récepteur signale : {} {}": "The receiver reports: {} {}",
    "Le son démodulé contient des voix : artistes, équipes, public. Avant d'enregistrer :\n• n'enregistre que ce qui sert "
    "(preuve d'un brouillage, réglage d'un micro) ;\n• garde-le peu de temps (effacement automatique après la durée "
    "choisie) ;\n• ne le diffuse pas, et préviens les personnes concernées si les règles du lieu le demandent.\nLes "
    "enregistrements IQ des incidents contiennent aussi le son (on peut les réécouter).":
        "Demodulated sound contains voices: artists, crews, audience. Before recording:\n• only record what is useful "
        "(proof of interference, setting up a mic);\n• keep it for a short time (automatic deletion after the chosen "
        "period);\n• do not share it, and inform the people concerned if the venue's rules require it.\nIncident IQ "
        "recordings also contain the sound (they can be listened to again).",
    "Le son, l'IQ et les dossiers d'incident plus vieux que ça sont effacés tout seuls\n(ils contiennent des voix : ne les "
    "garde pas plus que nécessaire).":
        "Sound, IQ and incident folders older than this are deleted automatically\n(they contain voices: don't keep them "
        "longer than necessary).",
    "Mémoire du tampon IQ": "IQ buffer memory",
    "Pertes signalées par le SDR": "Losses reported by the SDR",
    "Phases": "Phases",
    "Pile du micro presque vide ({} barre)": "Mic battery almost empty ({} bar)",
    "Recalages d'horloge": "Clock resyncs",
    "Retard du calcul": "Processing delay",
    "Rouge = du son est enregistré en ce moment ; orange = il le sera si une alarme part.\nLes enregistrements sont effacés "
    "tout seuls après la durée choisie (📡 Réglages SDR).":
        "Red = sound is being recorded right now; orange = it will be if an alarm goes off.\nRecordings are deleted "
        "automatically after the chosen period (📡 SDR settings).",
    "RÉCEPTEUR": "RECEIVER",
    "Récepteurs virtuels": "Virtual receivers",
    "Répétition": "Rehearsal",
    "Signal plus large que prévu": "Signal wider than expected",
    "Signal plus large que prévu ({} kHz au lieu de {}) : déviation trop forte, pack déréglé, ou deux émetteurs l'un sur "
    "l'autre.": "Signal wider than expected ({} kHz instead of {}): deviation too high, pack misadjusted, or two "
                "transmitters on top of each other.",
    "Son enregistré": "Recorded sound",
    "Son enregistré et vie privée": "Recorded sound and privacy",
    "Son haché ({} coupures en 10 s) : contact, câble de capsule, squelch trop haut ?":
        "Choppy sound ({} cuts in 10 s): contact, capsule cable, squelch too high?",
    "Souffle dans le son ({} dBFS entre les mots) : réglage du compander, pack fatigué, ou RF juste.":
        "Hiss in the sound ({} dBFS between words): compander setting, tired pack, or marginal RF.",
    "Spectre au moment de l’incident": "Spectrum at the time of the incident",
    "Système": "System",
    "Waterfall du micro (± 150 kHz, le plus récent en haut)": "Mic waterfall (± 150 kHz, newest at the top)",
    "balaye, écoute et démodule": "sweeps, listens and demodulates",
    "bruit {}": "noise {}",
    "dans {} s : {}": "in {} s: {}",
    "disque presque plein : IQ non gardé": "disk almost full: IQ not kept",
    "durée : {} s": "duration: {} s",
    "il y a {} s : {}": "{} s ago: {}",
    "ne démodule pas": "does not demodulate",
    "son {}": "sound {}",
    "tout garder": "keep everything",
    "{} fréquences dans la fenêtre : niveau, voisins et largeur de toutes":
        "{} frequencies in the window: level, neighbours and width of all",
    "{} jours": "{} days",
    "{} pertes de diversité (aucune antenne) : micro hors de portée ?": "{} diversity losses (no antenna): mic out of range?",
    "Échantillons perdus": "Lost samples",
    "écoute et démodule ({} MHz d'un coup)": "listens and demodulates ({} MHz at once)",
    "⏺ SON ENREGISTRÉ": "⏺ SOUND RECORDING",
    "⏺ prêt à enregistrer sur alarme": "⏺ ready to record on alarm",
    "⚠ SDR décroché ({}) : nouvel essai dans {} s…": "⚠ SDR dropped ({}): retrying in {} s…",
    "⚠ « {} » pas encore apprise : choisis « 🎭 Apprendre » pendant cette phase.":
        "⚠ “{}” not learned yet: choose “🎭 Learn” during this phase.",
    "🎤 Comparer à la phase": "🎤 Compare with the phase",
    "🎤 Comparé à « {} » ({} micros, {}).": "🎤 Compared with “{}” ({} mics, {}).",
    "🎭 Apprendre la phase": "🎭 Learn the phase",
    "🎭 J'apprends « {} » : {} micro(s) appris (30 s de mesures chacun au moins).":
        "🎭 Learning “{}”: {} mic(s) learned (at least 30 s of measurements each).",
    "💾 « {} » gardée : {} micros. Choisis « 🎤 Comparer » pendant le show.":
        "💾 “{}” saved: {} mics. Choose “🎤 Compare” during the show.",
    "📦 Incident : {} · {} MHz": "📦 Incident: {} · {} MHz",
})
SAME_TEMPLATES += ["color: {}; font-weight: bold;", "<p class='muted'>{} · {}", " : {} kHz",
                   "<h2>{}</h2><img src='{}' style='width:100%;max-width:900px;image-rendering:pixelated'>", "{} Mo · {} s"]
EXACT["Fenêtre : {} – {} MHz"] = "Window: {} – {} MHz"
EXACT.update({                                      # étape 12 : rangement (menu SDR dans l'ordre d'usage)
    "Tous tes micros qui tiennent dans la fenêtre du SDR, surveillés en même temps (RF, son, santé). Clique une ligne "
    "pour l'écouter.": "All your mics that fit in the SDR window, monitored at the same time (RF, sound, health). Click a "
                       "line to listen to it.",
    "Toutes tes fréquences de la fenêtre sont mesurées en même temps (niveau, voisins, largeur). Les plus\nimportantes "
    "ont en plus un « récepteur virtuel » qui les démodule : son, déviation, dérive, coupures.":
        "All your frequencies in the window are measured at the same time (level, neighbours, width). The most\n"
        "important ones also get a “virtual receiver” that demodulates them: sound, deviation, drift, cuts.",
    "⏱ Temps réel (un bout de bande, sans trou)…": "⏱ Real time (a slice of band, without gaps)…",
    "🎧 Écouter un micro…": "🎧 Listen to a mic…",
    "📡 Moniteur multicanal (tous mes micros d'un coup)…": "📡 Multichannel monitor (all my mics at once)…",
    "📡 Réglages SDR (mon SDR, sensibilité)…": "📡 SDR settings (my SDR, sensitivity)…",
    "📡 SDR (écoute et moniteur)": "📡 SDR (listening and monitor)",
    "📦 Rejouer un incident…": "📦 Replay an incident…",
    "📶 Récepteurs Shure (pile, antennes)…": "📶 Shure receivers (battery, antennas)…",
})

# ---------------------------------------------------------------- V8 étape 13 : récepteurs d'autres marques
EXACT.update({k: k for k in ("AX", "XB", "MSG", "None", "Push 60 100 3\r", "Wisycom (MRK, MCR)",
                             "Sennheiser EW-DX / Digital 6000 / SpeechLine (SSC)", "Sennheiser evolution G3 / G4 / 2000",
                             "Shure (ULX-D, QLX-D, SLX-D, Axient Digital)")})
EXACT.update({
    "Adresse IP du récepteur (le port habituel de la marque est mis tout seul ; sinon « adresse:port »).":
        "IP address of the receiver (the brand's usual port is added automatically; otherwise “address:port”).",
    "Adresse illisible : tape une adresse IP (ex. 192.168.1.50).": "Unreadable address: type an IP address (e.g. 192.168.1.50).",
    "Ajoute ce récepteur et s'y connecte (retenu dans les réglages).": "Adds this receiver and connects to it (saved in the settings).",
    "Aucun récepteur : choisis la marque, tape une adresse puis ＋ Ajouter.": "No receiver: choose the brand, type an address then ＋ Add.",
    "Autre marque (Sony, Audio-Technica, Lectrosonics, Mipro…)": "Other brand (Sony, Audio-Technica, Lectrosonics, Mipro…)",
    "La marque / famille du récepteur (le protocole réseau en dépend).": "The brand / family of the receiver (the network protocol depends on it).",
    "Marque :": "Brand:",
    "Pas de protocole réseau public connu pour cette marque. Avec une doc ou une capture réseau (Wireshark) de son logiciel, "
    "on peut l'ajouter.": "No known public network protocol for this brand. With documentation or a network capture "
                         "(Wireshark) of its software, it can be added.",
    "Retire le récepteur choisi de la liste.": "Removes the selected receiver from the list.",
    "Récepteurs en réseau (télémétrie)": "Networked receivers (telemetry)",
    "Tes récepteurs en réseau disent eux-mêmes ce qu'ils reçoivent : niveau RF, antenne, son, pile, alertes. Choisis la "
    "marque, tape l'adresse IP, puis": "Your networked receivers tell you themselves what they receive: RF level, antenna, "
                                      "sound, battery, alerts. Choose the brand, type the IP address, then",
    "Tes récepteurs. Choisis-en un puis « Retirer » (ou touche Suppr).": "Your receivers. Pick one then “Remove” (or the Delete key).",
    "V8 : niveau RF, antenne A / B, diversity, son, pile et alertes de tes récepteurs en\nréseau (Shure, Sennheiser), reliés "
    "à ta liste ; comparés au SDR dans le moniteur.": "V8: RF level, antenna A / B, diversity, sound, battery and alerts of "
                                                     "your networked\nreceivers (Shure, Sennheiser), linked to your list; "
                                                     "compared with the SDR in the monitor.",
    "Wisycom n'a pas de protocole public (Wisycom Manager parle en privé avec ses récepteurs). Pour l'ajouter : une capture "
    "réseau (Wireshark) entre Wisycom Manager et un récepteur.": "Wisycom has no public protocol (Wisycom Manager talks "
                                                                 "privately with its receivers). To add it: a network "
                                                                 "capture (Wireshark) between Wisycom Manager and a receiver.",
    "pas de réponse": "no answer",
    "📶 Récepteurs en réseau": "📶 Networked receivers",
    "📶 Récepteurs en réseau (Shure, Sennheiser…)…": "📶 Networked receivers (Shure, Sennheiser…)…",
    "Retirer": "Remove",
    "＋ Ajouter": "＋ Add",
    "Adresse :": "Address:",
})

# ---------------------------------------------------------------- V8 étape 14 : fiabilité (2ᵉ audit)
EXACT.update({k: k for k in ("Found HackRF|Serial number", "SoapySDRUtil",
                             "error|not found|no .*device|failed|impossible|denied")})
EXACT.update({
    "(il y a {})": "({} ago)",
    "il y a {}": "{} ago",
    "{} min": "{} min",
    "Ce modèle n'est pas pris en charge.": "This model is not supported.",
    "Ce que l'appli garde, et quand :\n• En mémoire seulement (rien sur le disque) : le son que tu écoutes, et les ~20 "
    "dernières secondes de signal brut (IQ) du moniteur. Tout disparaît à l'arrêt.\n• Sur le disque, uniquement quand :\n"
    "  – tu cliques « ⏺ Enregistrer le son » ou « Enregistrer l'IQ » (jusqu'à ce que tu arrêtes) ;\n  – une alarme part et "
    "« Sur alarme : garder le son » est coché (10 s avant + 10 s après) ;\n  – un incident du moniteur est noté (dossier : "
    "IQ d'avant et d'après, mesures, rapport).\n• Où : dans le dossier des journaux (enregistrements_audio, "
    "enregistrements_iq, incidents).\n• Contenu : des VOIX (artistes, équipes, public) — l'IQ aussi, on peut le "
    "réécouter.\n• Combien de temps : effacés tout seuls après la durée choisie (vérifié toutes les heures). L'appli "
    "efface SES fichiers ; elle ne peut rien pour les copies faites ailleurs (clé USB, sauvegarde, e-mail).\nN'enregistre "
    "que ce qui sert, ne le diffuse pas, et préviens les personnes concernées si les règles du lieu le demandent.":
        "What the app keeps, and when:\n• In memory only (nothing on disk): the sound you listen to, and the last ~20 "
        "seconds of raw signal (IQ) of the monitor. Everything is gone when it stops.\n• On disk, only when:\n  – you "
        "click “⏺ Record sound” or “Record IQ” (until you stop);\n  – an alarm goes off and “On alarm: keep the sound” is "
        "ticked (10 s before + 10 s after);\n  – a monitor incident is noted (folder: IQ before and after, measurements, "
        "report).\n• Where: in the logs folder (enregistrements_audio, enregistrements_iq, incidents).\n• Content: VOICES "
        "(artists, crews, audience) — the IQ too, it can be listened to again.\n• How long: deleted automatically after "
        "the chosen period (checked every hour). The app deletes ITS files; it can do nothing about copies made "
        "elsewhere (USB stick, backup, e-mail).\nOnly record what is useful, don't share it, and inform the people "
        "concerned if the venue's rules require it.",
    "Débit tenu": "Rate sustained",
    "Essai du SDR": "SDR test",
    "Essaie VRAIMENT le SDR branché (quelques secondes) : outil trouvé, SDR vu par son pilote,\nsignal reçu, débit tenu. "
    "Ferme d'abord les autres logiciels qui l'utilisent.": "REALLY tries the connected SDR (a few seconds): tool found, "
                                                           "SDR seen by its driver,\nsignal received, rate sustained. "
                                                           "Close other software using it first.",
    "G39DDCAPI.dll introuvable : installe le logiciel WiNRADiO": "G39DDCAPI.dll not found: install the WiNRADiO software",
    "Outil du SDR trouvé": "SDR tool found",
    "SDR détecté (pilote OK)": "SDR detected (driver OK)",
    "Signal reçu (IQ)": "Signal received (IQ)",
    "Suivi": "Coverage",
    "Valeurs d'il y a {} : le récepteur ne répond plus (réseau, alimentation ?).":
        "Values from {} ago: the receiver no longer answers (network, power?).",
    "aucune donnée : SDR occupé par un autre logiciel ?": "no data: SDR busy with other software?",
    "code de sortie {}": "exit code {}",
    "enregistrement interrompu pendant l'écriture (fichier .part) : IQ incomplet":
        "recording interrupted while writing (.part file): incomplete IQ",
    "fichier IQ vide ou presque (moins de 0,05 s)": "IQ file empty or nearly (less than 0.05 s)",
    "flux figé : plus de données depuis {} s": "frozen stream: no data for {} s",
    "le PC ou l'USB ne suit pas (câble, port USB 3, autre logiciel)": "the PC or USB can't keep up (cable, USB 3 port, other software)",
    "le tinySA ou le balayage s'en occupe": "the tinySA or the sweep handles it",
    "vérifié à l'ouverture du flux": "checked when the stream opens",
    "{} MS/s reçus sur {} demandés": "{} MS/s received out of {} requested",
    "{} Mo en {} s": "{} MB in {} s",
    "{} introuvable : dézippe le kit SDR à côté de l'appli (ou installe les outils)":
        "{} not found: unzip the SDR kit next to the app (or install the tools)",
    "… en attente des premières mesures": "… waiting for the first measurements",
    "… essai en cours (quelques secondes)": "… test running (a few seconds)",
    "⏸ mesure ancienne": "⏸ old measurement",
    "■ arrêté": "■ stopped",
    "○ PAS surveillé (hors fenêtre)": "○ NOT monitored (outside the window)",
    "● RF + son en continu": "● RF + sound continuously",
    "◐ RF en continu, son à tour de rôle": "◐ RF continuously, sound in turn",
    "⚠ Flux du SDR figé (plus de données depuis {}) : je relance le SDR…": "⚠ SDR stream frozen (no data for {}): restarting the SDR…",
    "⚠ Le SDR est utilisé (moniteur, écoute ou temps réel) : arrête-les d'abord.":
        "⚠ The SDR is in use (monitor, listening or real time): stop them first.",
    "⚠ dégradée (pertes ou retard)": "⚠ degraded (losses or delay)",
    "✔ Ton SDR marche : il peut surveiller et écouter.": "✔ Your SDR works: it can monitor and listen.",
    "✗ Essai impossible : {}": "✗ Test impossible: {}",
    "✗ Il y a un souci : regarde la 1re ligne en rouge, puis « Comment l'installer ? ».":
        "✗ There is a problem: look at the first line in red, then “How to install it?”.",
    "🔌 Tester mon SDR": "🔌 Test my SDR",
})
EXACT[" · son démodulé pour le plus possible (selon le PC), les autres à tour de rôle"] = \
    " · sound demodulated for as many as possible (depending on the PC), the others in turn"

# ---------------------------------------------------------------- V8 étape 16 : le SDR au cœur (panneaux, modes)
EXACT.update({k: k for k in ("SdrMicsPanel", "SdrReceiverPanel", "SdrSpectrumPanel", "SdrWaterfallPanel", "⏺ IQ")})
EXACT.update({
    "A gauche / B droite": "A left / B right",
    "Au casque : A dans l'oreille gauche, B dans la droite (sinon mélangés).":
        "On headphones: A in the left ear, B in the right (otherwise mixed).",
    "B est hors de la fenêtre du SDR ({} MHz autour de A) : il ne s'entend pas.":
        "B is outside the SDR window ({} MHz around A): it can't be heard.",
    "Ce que tu utilises : 📟 tinySA, 📡 SDR, ou les deux (combiné). Chaque mode a sa disposition de base\net des "
    "pré-affichages ; ensuite tu bouges les panneaux comme tu veux (ta disposition est retenue).":
        "What you use: 📟 tinySA, 📡 SDR, or both (combined). Each mode has its basic layout\nand preset views; then you "
        "move the panels as you like (your layout is remembered).",
    "Charge du calcul et saturation de l'entrée du SDR.": "Processing load and SDR input saturation.",
    "Choisir le SDR, sa sensibilité, le tester.": "Choose the SDR, its sensitivity, test it.",
    "Clic = écouter": "Click = listen",
    "Clic = écouter (A) · clic droit = B": "Click = listen (A) · right-click = B",
    "Deuxième récepteur, écouté en même temps que A (dans la même fenêtre du SDR).":
        "Second receiver, heard at the same time as A (in the same SDR window).",
    "Enregistre ce que tu entends (WAV). Demande ton accord la 1re fois (voix).":
        "Records what you hear (WAV). Asks for your consent the first time (voices).",
    "Enregistre le signal brut de toute la fenêtre (gros fichiers), à relire dans le Temps réel.":
        "Records the raw signal of the whole window (big files), to replay in Real time.",
    "Finesse du spectre (plus grand = plus fin, plus de calcul).": "Spectrum resolution (larger = finer, more processing).",
    "Fréquence du récepteur B (clic droit sur le spectre ou un micro pour y aller).":
        "Frequency of receiver B (right-click on the spectrum or a mic to go there).",
    "Fréquence écoutée (récepteur A). Molette / flèches = d'un pas ; clique sur le spectre ou un micro pour y aller.":
        "Listened frequency (receiver A). Wheel / arrows = one step; click the spectrum or a mic to go there.",
    "Garde le plus haut niveau vu à chaque fréquence (repérer un signal bref).":
        "Keeps the highest level seen at each frequency (to spot a short signal).",
    "Lance / arrête le SDR : spectre sans trou, écoute de A (et B), surveillance de la fenêtre.":
        "Starts / stops the SDR: gap-free spectrum, listening to A (and B), monitoring of the window.",
    "Niveau SDR": "SDR level",
    "Pas de la molette.": "Wheel step.",
    "Pré-affichages SDR (ensuite, bouge tout comme tu veux)": "SDR preset views (then move everything as you like)",
    "S-mètre de A : niveau reçu dans le canal (dBm, à caler avec un tinySA).":
        "S-meter of A: level received in the channel (dBm, to calibrate with a tinySA).",
    "S-mètre de B.": "S-meter of B.",
    "Squelch : en dessous de ce niveau, le son est coupé (pas de souffle entre deux phrases).":
        "Squelch: below this level the sound is muted (no hiss between sentences).",
    "Tes fréquences dans la fenêtre du SDR. Clic = l'écouter (A) ; clic droit = en B.":
        "Your frequencies in the SDR window. Click = listen to it (A); right-click = in B.",
    "Ton SDR (📡 Réglages SDR pour le changer).": "Your SDR (📡 SDR settings to change it).",
    "Tu peux aussi faire glisser les bandes A et B.": "You can also drag the A and B bands.",
    "Un seul écran : tire le panneau « 📡 SDR · Spectre » par sa barre de titre pour en faire une fenêtre, ou branche le "
    "2ᵉ écran.": "Only one screen: drag the “📡 SDR · Spectrum” panel by its title bar to make it a window, or connect "
                 "the 2nd screen.",
    "charge {} % · saturation {} %": "load {} % · saturation {} %",
    "{} autre(s) fréquence(s) hors de la fenêtre du SDR : clique un micro ou tape sa fréquence en A pour y aller.":
        "{} other frequency(ies) outside the SDR window: click a mic or type its frequency in A to go there.",
    "↺ Disposition de base du mode": "↺ Basic layout of the mode",
    "⏺ Son": "⏺ Sound",
    "■ Arrêter le SDR": "■ Stop the SDR",
    "▶ Démarrer le SDR": "▶ Start the SDR",
    "⚙ Réglages SDR": "⚙ SDR settings",
    "⚠ Le SDR est déjà pris (moniteur, écoute ou temps réel) : ferme-les d'abord.":
        "⚠ The SDR is already in use (monitor, listening or real time): close them first.",
    "⚠ SDR arrêté : {}": "⚠ SDR stopped: {}",
    "👁 Surveiller mes micros": "👁 Monitor my mics",
    "📟 Mode tinySA seul": "📟 tinySA mode only",
    "📟 Mode tinySA.": "📟 tinySA mode.",
    "📟 tinySA": "📟 tinySA",
    "📟+📡 Combiné": "📟+📡 Combined",
    "📟+📡 Mode combiné (tinySA + SDR)": "📟+📡 Combined mode (tinySA + SDR)",
    "📟+📡 Mode combiné : tinySA et SDR côte à côte, tout est déplaçable.":
        "📟+📡 Combined mode: tinySA and SDR side by side, everything can be moved.",
    "📡 Mode SDR (panneaux SDR à l'écran)": "📡 SDR mode (SDR panels on screen)",
    "📡 Mode SDR : tout est déplaçable (barres de titre), ta disposition est retenue.":
        "📡 SDR mode: everything can be moved (title bars), your layout is remembered.",
    "📡 Réglages SDR…": "📡 SDR settings…",
    "📡 SDR · Mes micros": "📡 SDR · My mics",
    "📡 SDR · Récepteur": "📡 SDR · Receiver",
    "📡 SDR · Spectre": "📡 SDR · Spectrum",
    "📡 SDR · Waterfall": "📡 SDR · Waterfall",
    "📡 {} · fenêtre {} MHz": "📡 {} · window {} MHz",
    "🔎 Analyser le spectre": "🔎 Analyze the spectrum",
    "🖥 Spectre SDR sur l'autre écran": "🖥 SDR spectrum on the other screen",
})
SAME_TEMPLATES += ["{} · {} dBm", "sdr_{}_{}MHz.wav"]
TEMPLATES["FFT {}"] = "FFT {}"
EXACT.update({
    "V8 : le SDR à l'écran (récepteur, spectre, waterfall, mes micros) à la place du spectre tinySA.\nTous les panneaux se "
    "déplacent, s'empilent, se détachent ; ta disposition est retenue.":
        "V8: the SDR on screen (receiver, spectrum, waterfall, my mics) instead of the tinySA spectrum.\nAll panels can be "
        "moved, stacked, detached; your layout is remembered.",
    "V8 : tinySA et SDR ensemble, les deux spectres côte à côte.": "V8: tinySA and SDR together, both spectra side by side.",
    "V8 : la disposition tinySA seule (les panneaux SDR sont rangés, le SDR s'arrête).":
        "V8: the tinySA layout only (SDR panels put away, the SDR stops).",
    "📡 Mode SDR": "📡 SDR mode",
    "📟+📡 Mode combiné": "📟+📡 Combined mode",
    "📟 Mode tinySA": "📟 tinySA mode",
})

# ---------------------------------------------------------------- V8 étapes 16 bis / ter et 17
EXACT.update({k: k for k in ("DejaVu Sans Mono", "color: #8e8e93; font-family: monospace;", "SDR ", "SDR 1")})
EXACT.update({
    "(celui des Réglages SDR)": "(the one in SDR settings)",
    "4 SDR au plus.": "4 SDRs at most.",
    "Couper / remettre le son.": "Mute / unmute.",
    "Début · centre · fin de la fenêtre du SDR, et sa largeur.": "Start · centre · end of the SDR window, and its width.",
    "Démarre ou arrête le poste choisi.": "Starts or stops the selected SDR.",
    "Dézoomer.": "Zoom out.",
    "Force du signal reçu dans le canal écouté (dBm) :\nrouge à gauche = très faible (risque de décrochage), orange = "
    "faible, vert = bon,\nrouge à droite = trop fort (le SDR sature : baisse la sensibilité).\nLe petit trait orange = le "
    "plus fort récemment. Valeurs justes si le SDR est calé (avec un tinySA).":
        "Strength of the signal received in the listened channel (dBm):\nred on the left = very weak (dropout risk), orange "
        "= weak, green = good,\nred on the right = too strong (the SDR saturates: lower the sensitivity).\nThe small orange "
        "mark = the strongest recently. Values are right if the SDR is calibrated (with a tinySA).",
    "Fréquence : molette sur un chiffre = le change ; flèches ←/→ puis ↑/↓ au clavier ;\ndouble-clic = taper la "
    "fréquence.": "Frequency: wheel over a digit = changes it; ←/→ then ↑/↓ arrows on the keyboard;\ndouble-click = type "
                  "the frequency.",
    "Le 1er SDR reste (il suffit de ne pas le démarrer).": "The 1st SDR stays (just don't start it).",
    "Le type d'appareil que tu écoutes : règle tout seul la démodulation, le compander et la désaccentuation\n(Sennheiser "
    "evolution, Shure, Wisycom, ears, talkies…).": "The type of device you listen to: sets demodulation, compander and "
                                                   "de-emphasis automatically\n(Sennheiser evolution, Shure, Wisycom, "
                                                   "IEMs, walkie-talkies…).",
    "Mes SDR": "My SDRs",
    "Micro préc.": "Prev. mic",
    "Micro suiv.": "Next mic",
    "Modèle": "Model",
    "Nom et n° de série se tapent ; Modèle et Scènes se choisissent dans leur liste.":
        "Name and serial number are typed; Model and Scenes are picked from their list.",
    "N° de série": "Serial number",
    "Ouvre la carte : fais glisser un SDR sur une scène pour qu'il la surveille.":
        "Opens the map: drag an SDR onto a scene so it monitors it.",
    "Pas : clic sur le spectre et micro suivant arrondis à ce pas.": "Step: clicks on the spectrum and next mic rounded to this step.",
    "Pas de flux": "No stream",
    "Plusieurs SDR peuvent tourner en même temps que tes tinySA : chacun surveille et écoute les micros de SES scènes "
    "(aucune scène = tout le site), avec ses propres panneaux. Place-les sur la 🗺 carte comme les tinySA.":
        "Several SDRs can run at the same time as your tinySAs: each one monitors and listens to the mics of ITS scenes "
        "(no scene = the whole site), with its own panels. Place them on the 🗺 map like the tinySAs.",
    "RBW (finesse) · taille de FFT · fenêtre · détecteur · charge · échelle ; et le curseur.":
        "RBW (resolution) · FFT size · window · detector · load · scale; and the cursor.",
    "Retire le poste choisi (le 1er reste).": "Removes the selected SDR (the 1st stays).",
    "SATURATION {} %": "SATURATION {} %",
    "Scènes": "Scenes",
    "Spectre du son entendu (0 – 15 kHz) : voix, souffle, sifflement, ronflette.":
        "Spectrum of the heard sound (0 – 15 kHz): voice, hiss, whistle, hum.",
    "Toute la fenêtre du SDR.": "The whole SDR window.",
    "Un poste SDR de plus (4 au plus) : ses panneaux apparaissent en onglets, déplace-les où tu veux.":
        "One more SDR (4 at most): its panels appear as tabs, move them wherever you like.",
    "Zoom du canal écouté (A) : la porteuse, sa largeur, les voisins proches.":
        "Zoom on the listened channel (A): the carrier, its width, close neighbours.",
    "Zoomer autour de A.": "Zoom around A.",
    "charge {} %": "load {} %",
    "dBFS (non calé)": "dBFS (uncalibrated)",
    "dBm (calé)": "dBm (calibrated)",
    "kHz (son)": "kHz (sound)",
    "kHz autour de A": "kHz around A",
    "moyenne + crête": "average + peak",
    "trop fort": "too strong",
    "très faible": "very weak",
    "faible": "weak",
    "bon": "good",
    "fort": "strong",
    "{} — à éviter": "{} — avoid",
    "Écouter le micro précédent (A).": "Listen to the previous mic (A).",
    "Écouter le micro suivant (A).": "Listen to the next mic (A).",
    "▶ en marche": "▶ running",
    "⚠ Un autre poste utilise déjà un {} : donne à chacun son n° de série (📡 Mes SDR).":
        "⚠ Another SDR slot already uses a {}: give each one its serial number (📡 My SDRs).",
    "＋ Ajouter un SDR": "＋ Add an SDR",
    "🎧 Écoute :": "🎧 Listening:",
    "📡 Mes SDR (plusieurs, scènes, carte)…": "📡 My SDRs (several, scenes, map)…",
    "🗺 Carte": "🗺 Map",
    "Fréquence": "Frequency",
    "Fréquence (MHz) :": "Frequency (MHz):",
})
SAME_TEMPLATES += ["{} · {} · {} MHz ({} MHz)", "RBW {} · FFT {} · Blackman · ", "⌖ {} MHz · {} dBFS", "dock_sdr{}_", "{} Hz",
                   "color: {}; font-weight: bold; font-size: 18px;"]
SAME_TEMPLATES += ["{} dBm · {}"]
EXACT.update({
    "V8 : plusieurs SDR en même temps que les tinySA, chacun ses scènes et ses panneaux, placés sur la\ncarte comme les "
    "tinySA (glisser un SDR sur une scène = il la surveille).":
        "V8: several SDRs at the same time as the tinySAs, each with its scenes and panels, placed on the\nmap like the "
        "tinySAs (drag an SDR onto a scene = it monitors it).",
    "📡 Mes SDR": "📡 My SDRs",
})

# ---------------------------------------------------------------- V8 étape 18 : double-clic, pavé numérique
EXACT.update({
    "Tes fréquences dans la fenêtre du SDR. Clic = l'écouter (A) ; clic droit = en B, ou la mettre sur une touche du pavé "
    "numérique.": "Your frequencies in the SDR window. Click = listen (A); right-click = in B, or put it on a numeric "
                  "keypad key.",
    "Tes micros les plus importants sur les touches 1 à 9 du PAVÉ NUMÉRIQUE : un appui = le SDR se cale\ndessus et tu "
    "l'entends. Clic droit sur un bouton = y mettre le micro écouté (A).":
        "Your most important mics on keys 1 to 9 of the NUMERIC KEYPAD: one press = the SDR tunes to it\nand you hear "
        "it. Right-click on a button = put the listened mic (A) there.",
    "Touche {} du pavé numérique : libre (clic droit = y mettre le micro écouté)":
        "Numeric keypad key {}: free (right-click = put the listened mic there)",
    "Touche {} du pavé numérique : {}": "Numeric keypad key {}: {}",
    "Vider la touche {}": "Clear key {}",
    "⭐ Mettre ici : {}": "⭐ Put here: {}",
    "⭐ Mettre ici le micro écouté (règle A sur un micro d'abord)": "⭐ Put the listened mic here (tune A to a mic first)",
    "⭐ Touche du pavé numérique": "⭐ Numeric keypad key",
    "⭐ Touche {} du pavé numérique : {}": "⭐ Numeric keypad key {}: {}",
    "⭐ Touche {} libre : clic droit sur un micro (📡 Mes micros) ou sur le bouton {} du Récepteur pour l'y mettre.":
        "⭐ Key {} is free: right-click a mic (📡 My mics) or button {} of the Receiver to put it there.",
    "🎧 {} ({} MHz) sur {}": "🎧 {} ({} MHz) on {}",
    "🎧 Écouter (A)": "🎧 Listen (A)",
    "🎧 Écouter en B": "🎧 Listen in B",
})
SAME_TEMPLATES += ["{} ({} MHz)"]

# ---------------------------------------------------------------- V8 étape 19 : réglage d'écoute déduit du micro
EXACT.update({
    "auto (d'après le micro)": "auto (from the mic)",
    "« auto » : réglage déduit du micro (son appareil dans le plan importé, son groupe, son nom).\nChange-le ici : il est "
    "retenu pour CE micro (liste et shows).": "“auto”: setting deduced from the mic (its device in the imported plan, its "
                                             "group, its name).\nChange it here: it is remembered for THIS mic (list and "
                                             "shows).",
    "✋ choisi pour ce micro": "✋ chosen for this mic",
    "📵 {} : système numérique, il ne s'écoute pas (son chiffré). Le niveau et la santé RF restent surveillés.":
        "📵 {}: digital system, it can't be listened to (encrypted audio). Its level and RF health are still monitored.",
})

# ---------------------------------------------------------------- V8 étape 20 : patrouille, alarme, pilote, c'est quoi
EXACT.update({
    "(son non enregistré : accord pas encore donné)": "(sound not recorded: consent not given yet)",
    "Alarme si la porteuse n'a pas son pilote": "Alarm if the carrier has no pilot",
    "C'est quoi sur A (d'après la forme du spectre : une supposition, pas une certitude) et ce que\ndit le PILOTE : la "
    "tonalité inaudible de ton émetteur, retenue la 1re fois qu'on l'entend.\nPorteuse sans son pilote = ce n'est "
    "peut-être pas ton émetteur. Clic droit = oublier le pilote.":
        "What is on A (from the shape of the spectrum: a guess, not a certainty) and what the PILOT\nsays: the inaudible "
        "tone of your transmitter, remembered the 1st time it is heard.\nCarrier without its pilot = maybe not your "
        "transmitter. Right-click = forget the pilot.",
    "Enregistre le son de l'alarme : 10 s avant (si le SDR écoutait déjà ce micro) et 20 s\naprès, en WAV. Demande ton "
    "accord la 1re fois (voix).": "Records the sound of the alarm: 10 s before (if the SDR was already on this mic) and "
                                  "20 s\nafter, as WAV. Asks for your consent the 1st time (voices).",
    "Le SDR entend une porteuse sur ce micro, mais pas la tonalité pilote de ton émetteur (retenue la 1re fois) : un "
    "autre émetteur est peut-être sur ta fréquence, ou ton pack a changé de réglage.":
        "The SDR hears a carrier on this mic, but not the pilot tone of your transmitter (remembered the 1st time): "
        "another transmitter may be on your frequency, or your pack's settings changed.",
    "Écoute (le SDR y est calé) ; éteins ton pack : si la porteuse reste, c'est un brouilleur (chasse, fréquence de "
    "secours). Pilote changé exprès : clic droit sur la ligne d'info du Récepteur › Oublier le pilote.":
        "Listen (the SDR is tuned to it); switch your pack off: if the carrier stays, it's an interferer (hunt, backup "
        "frequency). Pilot changed on purpose: right-click the Receiver info line › Forget the pilot.",
    "Le SDR passe tout seul d'un micro à l'autre (tes favoris ⭐, sinon tous), avec la bonne\nécoute pour chacun. Une "
    "touche du pavé numérique ou un clic sur une fréquence l'arrête.":
        "The SDR goes from one mic to the next by itself (your ⭐ favourites, otherwise all), with the right\nlistening "
        "setting for each. A numeric keypad key or a click on a frequency stops it.",
    "Mes favoris ⭐ (pavé numérique)": "My ⭐ favourites (numeric keypad)",
    "Oublier le pilote (aucun retenu pour ce micro)": "Forget the pilot (none remembered for this mic)",
    "Oublier le pilote de {}": "Forget the pilot of {}",
    "PILOTE": "PILOT",
    "Quels micros la patrouille parcourt (les éteints 💤 et ceux en pause sont sautés).":
        "Which mics the patrol goes through (💤 switched-off and paused ones are skipped).",
    "Revenir où tu étais avant l'alarme (fréquence, écoute, patrouille).":
        "Go back to where you were before the alarm (frequency, listening, patrol).",
    "SDR (étape 20)": "SDR (step 20)",
    "SDR : ": "SDR: ",
    "SDR SUR ALARME": "SDR ON ALARM",
    "Temps passé sur chaque micro pendant la patrouille.": "Time spent on each mic during the patrol.",
    "Tous les micros de ce SDR": "All the mics of this SDR",
    "Une nouvelle alarme (conflit, intermod, absent, trop fort, pilote) sur un micro de ce SDR :\nle SDR s'y cale tout "
    "seul, tu entends ce qui se passe, et le journal dit ce que c'est.":
        "A new alarm (conflict, intermod, absent, too strong, pilot) on a mic of this SDR:\nthe SDR tunes to it by "
        "itself, you hear what's going on, and the log says what it is.",
    "pas de pilote vu (normal pour certains micros)": "no pilot seen (normal for some mics)",
    "pas de porteuse : pilote non jugé": "no carrier: pilot not judged",
    "pilote attendu ({} kHz)…": "pilot expected ({} kHz)…",
    "pilote {} kHz vu (il sera retenu pour ce micro)": "pilot {} kHz seen (it will be remembered for this mic)",
    "{} s par micro": "{} s per mic",
    "↩ Reprendre la patrouille": "↩ Resume the patrol",
    "↩ Revenir": "↩ Go back",
    "Revenir": "Go back",
    "↩ Revenir à {}": "↩ Back to {}",
    "⏺ Son enregistré ({} s avant, {} s après).": "⏺ Sound recorded ({} s before, {} s after).",
    "⏺ et enregistrer le son": "⏺ and record the sound",
    "⚠ pilote {} kHz au lieu de {} kHz : un autre émetteur ?": "⚠ pilot {} kHz instead of {} kHz: another transmitter?",
    "⚠ porteuse SANS son pilote : ce n'est peut-être pas ton émetteur (brouilleur ?)":
        "⚠ carrier WITHOUT its pilot: maybe not your transmitter (interferer?)",
    "✔ pilote {} kHz : c'est bien ton émetteur": "✔ pilot {} kHz: it really is your transmitter",
    "🏷 Rien de net sur A": "🏷 Nothing clear on A",
    "🔁 Patrouille": "🔁 Patrol",
    "Patrouille": "Patrol",
    "🔁 Patrouille arrêtée.": "🔁 Patrol stopped.",
    "🔁 Patrouille arrêtée : tu as choisi une fréquence.": "🔁 Patrol stopped: you chose a frequency.",
    "🔁 Rien à parcourir : mets des micros en favoris ⭐ (clic droit sur 1…9) ou choisis « Tous les micros ».":
        "🔁 Nothing to go through: put mics in ⭐ favourites (right-click 1…9) or choose “All the mics”.",
    "🔁 {} / {} · {} · encore {} s": "🔁 {} / {} · {} · {} s left",
    "🔊 Pilote de {} retenu : {} kHz (il sert à reconnaître TON émetteur).":
        "🔊 Pilot of {} remembered: {} kHz (used to recognise YOUR transmitter).",
    "🚨 Se caler sur les alarmes": "🚨 Tune to alarms",
    "🚨 {} sur {} : le SDR s'y est calé.": "🚨 {} on {}: the SDR tuned to it.",
    "⏺ Son de l'alarme enregistré : {}": "⏺ Alarm sound recorded: {}",
    "{} · {} : {}": "{} · {}: {}",
})

# ---------------------------------------------------------------- V8 étape 21 : SDR démo + émission HackRF
EXACT.update({
    " Pas de SDR sous la main ? Essaie 🧪 SDR démo (menu du mode).": " No SDR at hand? Try 🧪 SDR demo (mode menu).",
    " · ampli": " · amp",
    "Ajoute au moins un signal.": "Add at least one signal.",
    "Ajoute les micros choisis dans « Mes fréquences » (ou les 3 premiers).":
        "Adds the mics selected in “My frequencies” (or the first 3).",
    "Allumé 1 s toutes les 4 s : un brouilleur qui va et vient (chasse, alarmes).":
        "On 1 s every 4 s: an interferer that comes and goes (hunt, alarms).",
    "Ampli (+ ~11 dB)": "Amp (+ ~11 dB)",
    "Ampli de sortie du HackRF. Inutile en câble : laisse-le coupé.": "HackRF output amp. Useless on a cable: leave it off.",
    "Bips": "Beeps",
    "Bloc large (numérique, TNT)": "Wide block (digital, DTT)",
    "Ce que le HackRF émet en même temps (8 au plus, tous dans une même fenêtre de quelques MHz).":
        "What the HackRF transmits at the same time (8 at most, all in one window of a few MHz).",
    "Centre {} MHz · débit {} MS/s · {} signal(aux)": "Centre {} MHz · rate {} MS/s · {} signal(s)",
    "Coche d'abord « en câble avec un atténuateur ».": "First tick “on a cable with an attenuator”.",
    "Depuis ma liste": "From my list",
    "FIN D'ÉMISSION SDR": "SDR TRANSMISSION END",
    "Ferme la fenêtre (l'émission s'arrête).": "Closes the window (transmission stops).",
    "Gain :": "Gain:",
    "Gain d'émission du HackRF (0 à 47 dB). Commence à 0 : en câble, c'est déjà bien assez.":
        "HackRF transmit gain (0 to 47 dB). Start at 0: on a cable, that's already plenty.",
    "Intermittent": "Intermittent",
    "Je suis EN CÂBLE avec un atténuateur, aucune antenne branchée": "I am ON A CABLE with an attenuator, no antenna connected",
    "L'émission s'arrête toute seule au bout de ce temps.": "Transmission stops by itself after this time.",
    "Lance / arrête l'émission.": "Starts / stops the transmission.",
    "Micro FM (large)": "FM mic (wide)",
    "Mélodie": "Melody",
    "Niveau par rapport au signal le plus fort (0 dB).": "Level relative to the strongest signal (0 dB).",
    "Numérique": "Digital",
    "Pilote": "Pilot",
    "Retire les lignes choisies.": "Removes the selected rows.",
    "Réserve": "Reserve",
    "SDR démo": "SDR demo",
    "SDR démo coupé : le poste SDR reprendra ton vrai SDR au prochain ▶.":
        "SDR demo off: the SDR station will use your real SDR on the next ▶.",
    "MHz": "MHz",
    "Type": "Type",
    "Son": "Sound",
    "Niveau": "Level",
    "Durée :": "Duration:",
    "Fermer": "Close",
    "Ajoute au moins un signal": "Add at least one signal",
    "Émission SDR": "SDR transmission",
    "ÉMISSION SDR": "SDR TRANSMISSION",
    "arrêtée": "stopped",
    "en câble": "on a cable",
    "simulée (SDR démo)": "simulated (SDR demo)",
    "{} min": "{} min",
    "{} · gain {} dB{} · {}": "{} · gain {} dB{} · {}",
    "⚠ Émission arrêtée : {}": "⚠ Transmission stopped: {}",
    "⚠ Impossible de lancer hackrf_transfer : {}": "⚠ Can't start hackrf_transfer: {}",
    "hackrf_transfer introuvable (outils HackRF : PothosSDR, ou 📡 Réglages SDR).":
        "hackrf_transfer not found (HackRF tools: PothosSDR, or 📡 SDR settings).",
    "Un poste SDR utilise le HackRF : arrête-le d'abord (un HackRF reçoit OU émet).":
        "An SDR station is using the HackRF: stop it first (a HackRF receives OR transmits).",
    "📡 Émission en cours · {} min {:02d} s restantes": "📡 Transmitting · {} min {:02d} s left",
    "■ Arrêter l'émission": "■ Stop transmitting",
    "📡 Émettre": "📡 Transmit",
    "Émettre": "Transmit",
    "📡 Émettre avec un HackRF (en câble)": "📡 Transmit with a HackRF (on a cable)",
    "📡 Émettre avec un HackRF (en câble)…": "📡 Transmit with a HackRF (on a cable)…",
    "＋ Ajouter un signal": "＋ Add a signal",
    "Ajouter un signal": "Add a signal",
    "Retirer": "Remove",
    "Un faux micro FM de plus (change le type, le son…).": "One more fake FM mic (change the type, the sound…).",
    "Tonalité pilote inaudible (32,768 kHz) comme beaucoup de micros analogiques.":
        "Inaudible pilot tone (32.768 kHz) like many analog mics.",
    "Obligatoire pour émettre.": "Required to transmit.",
    "Lance / arrête l'émission": "Starts / stops the transmission",
    "Porteuse pure": "Pure carrier",
    "Talkie (FM étroite)": "Walkie-talkie (narrow FM)",
    "Voix « un, deux »": "Voice “one, two”",
    "Tonalité 1 kHz": "1 kHz tone",
    "⚠ Émettre à l'antenne sans autorisation est interdit. En CÂBLE seulement, avec un atténuateur (30 dB ou plus) avant "
    "l'entrée du récepteur ou du tinySA.": "⚠ Transmitting over the air without authorisation is forbidden. ON A CABLE "
                                          "only, with an attenuator (30 dB or more) before the receiver's or tinySA's "
                                          "input.",
    "🧪 SDR démo allumé : émission SIMULÉE, rien ne sort. Le SDR démo la « reçoit » : regarde le spectre et écoute.":
        "🧪 SDR demo on: SIMULATED transmission, nothing goes out. The SDR demo “receives” it: watch the spectrum and "
        "listen.",
    "🧪 SDR démo (sans matériel)": "🧪 SDR demo (no hardware)",
    "🧪 SDR démo (sans matériel, avec du son)": "🧪 SDR demo (no hardware, with sound)",
    "🧪 SDR démo (allumer / éteindre)": "🧪 SDR demo (on / off)",
    "🧪 SDR démo : tes micros sont « reçus » avec du son et un pilote ; un brouilleur passe de temps en temps, un micro "
    "s'éteint, un autre perd son pilote.": "🧪 SDR demo: your mics are “received” with sound and a pilot; an interferer "
                                           "passes now and then, a mic switches off, another loses its pilot.",
    "Signaux fabriqués par l'appli à partir de tes micros (son, pilote, brouilleur qui passe, micro qui s'éteint) : pour "
    "découvrir le poste SDR sans matériel.": "Signals made by the app from your mics (sound, pilot, passing interferer, mic "
                                            "switching off): to discover the SDR station without hardware.",
    "SDR démo (sans matériel)": "SDR demo (no hardware)",
    "SDR démo (sans matériel, avec du son)": "SDR demo (no hardware, with sound)",
})
TEMPLATES.update({
    "Signaux trop écartés ({} MHz) : {} MHz au plus en une fois.": "Signals too far apart ({} MHz): {} MHz at most at once.",
    "{} signaux au plus.": "{} signals at most.",
    "Fréquences entre {} et {} MHz.": "Frequencies between {} and {} MHz.",
})
SAME_TEMPLATES += ["HF {}"]
EXACT.update({
    "V8 : pas de SDR ? L'appli fabrique les signaux de tes micros (son, pilote, brouilleur qui passe,\nmicro qui s'éteint) : "
    "tout le poste SDR marche, écoute comprise.": "V8: no SDR? The app makes the signals of your mics (sound, pilot, passing "
                                                 "interferer,\nmic switching off): the whole SDR station works, listening "
                                                 "included.",
    "V8 : faux micros FM, porteuses, brouilleur intermittent émis par un HackRF, EN CÂBLE\navec un atténuateur (tester un "
    "récepteur, l'intermod, s'entraîner à la chasse).": "V8: fake FM mics, carriers, intermittent interferer transmitted "
                                                         "by a HackRF, ON A CABLE\nwith an attenuator (test a receiver, "
                                                         "intermod, practise hunting).",
})
EXACT.update({"📡 Émettre avec un HackRF": "📡 Transmit with a HackRF", "🧪 SDR démo": "🧪 SDR demo"})

# ---------------------------------------------------------------- V8 étape 21 : sources sonores / générateur audio
EXACT.update({
    "(aucun fichier)": "(no file)",
    "Alarme critique": "Critical alarm",
    "Alarme info": "Info alarm",
    "Alarme normale": "Normal alarm",
    "Appel des micros ✓": "Mic roll call ✓",
    "Balayage {} → {} Hz en {} s ({})": "Sweep {} → {} Hz in {} s ({})",
    "Bruit blanc": "White noise",
    "Bruit rose": "Pink noise",
    "Coché : chaque octave dure le même temps (comme à l'oreille). Décoché : linéaire en Hz.":
        "Ticked: each octave lasts the same time (like the ear). Unticked: linear in Hz.",
    "D'où vient le son.": "Where the sound comes from.",
    "Dans l'écoute d'un micro HF (FM), les aigus au-delà de ~15 kHz sont coupés : c'est la bande audio d'un micro, pas "
    "un défaut.": "When listening to a wireless mic (FM), highs above ~15 kHz are cut: that's a mic's audio band, not a "
                  "fault.",
    "Durée d'un balayage (il recommence ensuite).": "Duration of one sweep (then it starts again).",
    "Fichier :": "File:",
    "Fichier WAV": "WAV file",
    "Fréquence d'arrivée du balayage.": "End frequency of the sweep.",
    "Fréquence de départ du balayage.": "Start frequency of the sweep.",
    "Fréquence du son (20 Hz – 20 kHz).": "Frequency of the sound (20 Hz – 20 kHz).",
    "Générateur : balayage (sweep)": "Generator: sweep",
    "Générateur : une fréquence (20 Hz – 20 kHz)": "Generator: one frequency (20 Hz – 20 kHz)",
    "Joue le son sur la sortie audio de l'appli (⚙ Réglages › Son).": "Plays the sound on the app's audio output (⚙ Settings › Sound).",
    "Le son qui module ce signal : générateur, balayage, bruit, sons de l'appli, ton WAV…":
        "The sound modulating this signal: generator, sweep, noise, app sounds, your WAV…",
    "Les sons que joue l'appli (alarmes, appel des micros), répétés.": "The sounds the app plays (alarms, mic roll call), repeated.",
    "Logarithmique (autant de temps par octave)": "Logarithmic (same time per octave)",
    "Mon fichier WAV": "My WAV file",
    "Silence (porteuse seule)": "Silence (carrier only)",
    "Son :": "Sound:",
    "Source :": "Source:",
    "Ton fichier WAV (voix, musique, signal de test), joué en boucle.": "Your WAV file (voice, music, test signal), looped.",
    "Tonalité {} Hz": "Tone {} Hz",
    "Un son de l'appli": "An app sound",
    "Fréquence :": "Frequency:",
    "De :": "From:",
    "À :": "To:",
    "Volume :": "Volume:",
    "Volume (commence bas : un générateur peut être fort).": "Volume (start low: a generator can be loud).",
    "▶ Écouter ici": "▶ Listen here",
    "Écouter ici": "Listen here",
    "📂 Choisir un WAV…": "📂 Choose a WAV…",
    "Choisir un WAV…": "Choose a WAV…",
    "🎵 Choisir un son": "🎵 Choose a sound",
    "🎵 Générateur audio (20 Hz – 20 kHz)": "🎵 Audio generator (20 Hz – 20 kHz)",
    "🎵 Générateur audio (20 Hz – 20 kHz)…": "🎵 Audio generator (20 Hz – 20 kHz)…",
    "🎵 Générateur audio": "🎵 Audio generator",
    "🎵 Son de {} dans le SDR démo": "🎵 Sound of {} in the SDR demo",
    "🎵 Son de ce micro dans le SDR démo…": "🎵 Sound of this mic in the SDR demo…",
    "V8 : une fréquence de 20 Hz à 20 kHz, un balayage, du bruit, les sons de l'appli ou ton\nWAV, joués sur la sortie "
    "audio de l'appli (et utilisables pour l'émission / le SDR démo).": "V8: a frequency from 20 Hz to 20 kHz, a sweep, "
                                                                        "noise, the app's sounds or your\nWAV, played on "
                                                                        "the app's audio output (and usable for "
                                                                        "transmission / the SDR demo).",
    "WAV : {}": "WAV: {}",
    "WAV illisible : {}": "Unreadable WAV: {}",
    "WAV : format non pris en charge": "WAV: format not supported",
    "WAV vide": "Empty WAV",
    "{} s de son": "{} s of sound",
    "▶ {} (en boucle)": "▶ {} (looped)",
    "⚠ Son impossible ici : {}": "⚠ Sound impossible here: {}",
    "log": "log",
    "linéaire": "linear",
    "Son WAV (*.wav);;Tous (*)": "WAV sound (*.wav);;All (*)",
})
SAME_TEMPLATES += ["tsm_gen_{}.wav"]
EXACT["color: #8e8e93;"] = "color: #8e8e93;"
EXACT.update({
    "(générateur, sons, ton WAV…)": "(generator, sounds, your WAV…)",
    "Le son joué pour : {}. Clic = choisir (générateur, bruit, autre son, ton WAV…).":
        "The sound played for: {}. Click = choose (generator, noise, another sound, your WAV…).",
    "Revenir au son d'origine.": "Back to the original sound.",
    "Réglages (sons des alarmes)": "Settings (alarm sounds)",
    "Sons des alarmes": "Alarm sounds",
    "Écouter ce son.": "Listen to this sound.",
    "🎵 Son : {}": "🎵 Sound: {}",
    "🎵 Son d'origine": "🎵 Original sound",
    "🎵 {}": "🎵 {}",
    "{} :": "{}:",
})

# ---------------------------------------------------------------- V8 étape 22 : premier branchement, calibration, ⏪
EXACT.update({
    " · ⚠ écarts importants : antennes à des endroits différents ?": " · ⚠ large differences: antennas in different places?",
    ".wav / .png": ".wav / .png",
    "1. Mon SDR": "1. My SDR", "2. Le trouver": "2. Find it", "3. Régler le gain tout seul": "3. Set the gain automatically",
    "4. Écouter un micro": "4. Listen to a mic", "5. Caler les niveaux (facultatif)": "5. Calibrate the levels (optional)",
    "6. Diagnostic": "6. Diagnostics",
    "Branche ton SDR, puis fais les étapes dans l'ordre. Si une étape bloque, le 🩺 diagnostic en bas résume tout pour le "
    "support.": "Plug in your SDR, then do the steps in order. If a step gets stuck, the 🩺 diagnostics at the bottom sums "
                "everything up for support.",
    "Choisis d'abord un instant (clic sur le waterfall).": "First pick a moment (click on the waterfall).",
    "Clique sur le waterfall pour choisir un instant.": "Click on the waterfall to pick a moment.",
    "Combien de temps le poste SDR garde en mémoire (son : ~11 Mo par minute).":
        "How long the SDR station keeps in memory (sound: ~11 MB per minute).",
    "Compare les mêmes signaux vus par le tinySA et le SDR : niveaux du SDR en vrais dBm.":
        "Compares the same signals seen by the tinySA and the SDR: SDR levels in real dBm.",
    "Correction de niveau": "Level correction",
    "Correction mesurée : {} dB (± {} dB sur {} signaux) · actuelle : {} dB":
        "Measured correction: {} dB (± {} dB over {} signals) · current: {} dB",
    "Couper le SDR démo": "Turn the SDR demo off",
    "Dossier des outils": "Tools folder",
    "ENREGISTRÉ (SDR)": "RECORDED (SDR)",
    "Enregistre le son (WAV, 60 s) et l'image du waterfall. Demande ton accord la 1re fois.":
        "Saves the sound (WAV, 60 s) and the waterfall image. Asks for your consent the 1st time.",
    "Essaie chaque gain et garde le plus fort qui ne sature pas.": "Tries each gain and keeps the highest that doesn't saturate.",
    "Ferme l'assistant (ce qui est réglé reste réglé).": "Closes the wizard (what's set stays set).",
    "Ferme la fenêtre (la mémoire continue de se remplir).": "Closes the window (the memory keeps filling).",
    "Gains": "Gains",
    "Garde cette correction pour ce modèle de SDR (📡 Réglages SDR › correction de niveau).":
        "Keeps this correction for this SDR model (📡 SDR settings › level correction).",
    "Il y a {} min {:02d} s · A = {}": "{} min {:02d} s ago · A = {}",
    "Lance d'abord la surveillance du tinySA (▶ Démarrer).": "First start the tinySA monitoring (▶ Start).",
    "Lance d'abord le poste SDR (▶ du Récepteur), en mode combiné avec le tinySA.":
        "First start the SDR station (▶ of the Receiver), in combined mode with the tinySA.",
    "Lance la comparaison.": "Starts the comparison.",
    "Lance le poste SDR sur un de tes micros : tu dois l'entendre.": "Starts the SDR station on one of your mics: you should hear it.",
    "Le SDR démo est allumé : coupe-le pour régler ton vrai SDR.": "The SDR demo is on: turn it off to set up your real SDR.",
    "Le SDR démo n'a rien à caler : ses niveaux sont fabriqués. Coupe-le pour caler ton vrai SDR.":
        "The SDR demo has nothing to calibrate: its levels are made up. Turn it off to calibrate your real SDR.",
    "Le modèle exact de ton SDR (règle ses débits, gains et plage).": "The exact model of your SDR (sets its rates, gains and range).",
    "Le plus récent en haut. Clic = choisir cet instant.": "Most recent at the top. Click = pick this moment.",
    "Le tinySA mesure en dBm, le SDR en dBFS (relatif à son convertisseur). Avec les DEUX en marche (mode combiné) et des "
    "signaux dans la fenêtre du SDR (tes micros allumés), l'appli compare les mêmes signaux pendant 15 s et en déduit la "
    "correction du SDR. Mets les deux antennes au même endroit.":
        "The tinySA measures in dBm, the SDR in dBFS (relative to its converter). With BOTH running (combined mode) and "
        "signals in the SDR window (your mics on), the app compares the same signals for 15 s and deduces the SDR's "
        "correction. Put both antennas in the same place.",
    "Les signaux vus par les deux (puissance sur ± 100 kHz).": "The signals seen by both (power over ± 100 kHz).",
    "Manuel SDR introuvable.": "SDR manual not found.",
    "Mesure… {} s": "Measuring… {} s",
    "Outil trouvé, SDR détecté, signal reçu, débit tenu.": "Tool found, SDR detected, signal received, rate kept up.",
    "Pas assez de signaux vus par les deux (il en faut {}) : allume des micros dans la fenêtre du SDR, ou rapproche les "
    "antennes.": "Not enough signals seen by both ({} needed): switch on mics in the SDR window, or bring the antennas "
                 "closer.",
    "Pas de son gardé à cet instant (poste arrêté, ou trop ancien).": "No sound kept at this moment (station stopped, or too old).",
    "Recharge les dernières secondes.": "Reloads the latest seconds.",
    "Rejoue ce que le poste SDR faisait entendre à cet instant (60 s au plus).":
        "Replays what the SDR station was playing at that moment (60 s at most).",
    "Rien en mémoire : lance le poste SDR (▶ du Récepteur), puis reviens ici.":
        "Nothing in memory: start the SDR station (▶ of the Receiver), then come back here.",
    "Rien à comparer : le tinySA balaye-t-il la fenêtre du SDR ?": "Nothing to compare: does the tinySA sweep the SDR window?",
    "Réglage du gain": "Gain setting",
    "Test du SDR": "SDR test",
    "aucun essai": "no test",
    "aucun micro dans la plage du SDR : règle A à la main (fréquence du Récepteur)":
        "no mic in the SDR range: set A by hand (Receiver frequency)",
    "aucune donnée reçue": "no data received",
    "ce SDR n'a pas de gain réglable ici : règle-le dans 📡 Réglages SDR": "this SDR has no adjustable gain here: set it in 📡 SDR settings",
    "en marche": "running",
    "essai des gains…": "trying the gains…",
    "essai impossible : {}": "test impossible: {}",
    "gain auto {} : {} dB ({})": "auto gain {}: {} dB ({})",
    "gain maximal sans saturer": "maximum gain without saturating",
    "le plus haut sans saturer ({} dB de marge)": "the highest without saturating ({} dB of headroom)",
    "niveaux calés sur le tinySA : {} dB ({})": "levels calibrated on the tinySA: {} dB ({})",
    "passage gardé : {}": "passage kept: {}",
    "poste SDR lancé sur {} : tu dois l'entendre (🔊 volume du Récepteur)":
        "SDR station started on {}: you should hear it (🔊 Receiver volume)",
    "premier branchement SDR": "first SDR connection",
    "recherche…": "searching…",
    "rien reçu": "nothing received",
    "rien": "nothing",
    "sature même au plus bas : éloigne l'antenne ou ajoute un atténuateur":
        "saturates even at the lowest: move the antenna away or add an attenuator",
    "signal très fort : peu de marge, même au plus bas (atténuateur conseillé)":
        "very strong signal: little headroom, even at the lowest (attenuator advised)",
    "tinySA (dBm)": "tinySA (dBm)",
    "SDR (dBFS)": "SDR (dBFS)",
    "{} : {} – {} MHz, fenêtre jusqu'à {} MHz": "{}: {} – {} MHz, window up to {} MHz",
    "{} Mo en mémoire": "{} MB in memory",
    "{} min gardées": "{} min kept",
    "Écart (dB)": "Difference (dB)",
    "Écrit un fichier qui résume tout (à m'envoyer si ça coince).": "Writes a file that sums everything up (send it to me if it gets stuck).",
    "↻ Mettre à jour": "↻ Refresh", "Mettre à jour": "Refresh",
    "⏪ Remonter le temps · {}": "⏪ Go back in time · {}",
    "▶ Mesurer (15 s)": "▶ Measure (15 s)", "Mesurer (15 s)": "Measure (15 s)",
    "▶ Réécouter à partir d'ici": "▶ Replay from here", "Réécouter à partir d'ici": "Replay from here",
    "✔ Appliquer la correction": "✔ Apply the correction", "Appliquer la correction": "Apply the correction",
    "✔ Correction gardée pour {} : {} dB.": "✔ Correction kept for {}: {} dB.",
    "✔ Gardé : {}": "✔ Kept: {}",
    "🎚 Régler le gain": "🎚 Set the gain", "Régler le gain": "Set the gain",
    "🎧 Écouter": "🎧 Listen",
    "💾 Garder ce passage": "💾 Keep this passage", "Garder ce passage": "Keep this passage",
    "📏 Caler les niveaux du SDR sur le tinySA": "📏 Calibrate the SDR levels on the tinySA",
    "📏 Caler les niveaux du SDR sur le tinySA…": "📏 Calibrate the SDR levels on the tinySA…",
    "📏 Caler sur le tinySA": "📏 Calibrate on the tinySA", "Caler sur le tinySA": "Calibrate on the tinySA",
    "🔌 Chercher mon SDR": "🔌 Look for my SDR", "Chercher mon SDR": "Look for my SDR",
    "🔌 Premier branchement SDR": "🔌 First SDR connection",
    "🔌 Premier branchement SDR (assistant)…": "🔌 First SDR connection (wizard)…",
    "🧪 Le SDR démo est allumé : l'assistant règle ton VRAI SDR, coupe la démo d'abord.":
        "🧪 The SDR demo is on: the wizard sets up your REAL SDR, turn the demo off first.",
    "🩺 Diagnostic à envoyer": "🩺 Diagnostics to send", "Diagnostic à envoyer": "Diagnostics to send",
    "⏪ Remonter le temps": "⏪ Go back in time", "Remonter le temps": "Go back in time",
    "⏪ Remonter le temps (dernières minutes)…": "⏪ Go back in time (last minutes)…",
    "📖 Manuel SDR": "📖 SDR manual",
    "Les dernières minutes de ce poste : waterfall, réécouter un passage, le garder.":
        "The last minutes of this station: waterfall, replay a passage, keep it.",
    "il y a (s)": "ago (s)",
    "Modèle": "Model", "Poste": "Station", "arrêté": "stopped", "saturation": "saturation", "bruit": "noise",
    "crête": "peak",
    "V8 : choisir son SDR, le trouver, régler le gain tout seul, écouter un micro,\ncaler les niveaux, et un diagnostic à "
    "envoyer si ça coince.": "V8: choose your SDR, find it, set the gain automatically, listen to a mic,\ncalibrate the "
                             "levels, and diagnostics to send if it gets stuck.",
    "V8 : compare les mêmes signaux vus par le tinySA et le SDR : niveaux du SDR en vrais dBm.":
        "V8: compares the same signals seen by the tinySA and the SDR: SDR levels in real dBm.",
    "V8 : les dernières minutes du poste SDR (waterfall + son) : réécouter un passage, le garder.":
        "V8: the last minutes of the SDR station (waterfall + sound): replay a passage, keep it.",
    "V8 : le manuel du poste SDR (écoute, surveillance, démo, émission, calibration…).":
        "V8: the SDR station manual (listening, monitoring, demo, transmission, calibration…).",
})
SAME_TEMPLATES += ["RF Technical Monitor {} — {} — {}", "  gain {} : {} {} %, {} {} dBFS, {} {} dBFS", "{} : {} dB",
                   "tsm_rewind_{}.wav", "diagnostic_sdr_{}.txt", "  err : {}", "{} : {}", "{} {}", "{}:{}%"]
EXACT.update({"peu de marge": "little headroom", "{} = {} dB : {}": "{} = {} dB: {}",
              "📏 Caler les niveaux du SDR": "📏 Calibrate the SDR levels"})
EXACT[" · ⚠ pas du tinySA ({} kHz) plus grand que sa RBW ({} kHz) : mesure moins sûre (zoome ou affine le pas)"] = \
    " · ⚠ tinySA step ({} kHz) larger than its RBW ({} kHz): less reliable measurement (zoom in or use a finer step)"

# ---------------------------------------------------------------- V8 : points de l'audit vus avec Clément
EXACT.update({
    "Ce n'est pas ton émetteur (brouilleur ?) : ce pilote n'est pas retenu.":
        "It's not your transmitter (interferer?): this pilot isn't remembered.",
    "Ce pilote sert ensuite à reconnaître ton émetteur (alarme PILOTE s'il manque).":
        "This pilot is then used to recognise your transmitter (PILOT alarm if it's missing).",
    "Combien de temps CHAQUE poste SDR garde en mémoire (son : ~11 Mo par minute et par poste ;\n5 min avec 4 postes ≈ "
    "230 Mo). « Désactivé » : rien n'est gardé.": "How long EACH SDR station keeps in memory (sound: ~11 MB per minute "
                                                  "and per station;\n5 min with 4 stations ≈ 230 MB). “Off”: nothing is "
                                                  "kept.",
    "Désactivé (rien gardé)": "Off (nothing kept)",
    "Désactivé : choisis une durée en haut à gauche.": "Off: choose a duration at the top left.",
    "L'alarme est hors de la fenêtre du SDR : y aller (les autres micros ne sont plus mesurés\npar le SDR pendant ce "
    "temps ; « ↩ Revenir » pour revenir).": "The alarm is outside the SDR window: go there (the other mics are no longer "
                                           "measured\nby the SDR meanwhile; “↩ Go back” to return).",
    "Le poste SDR est en marche : l'arrêter le temps du test ?\n(un SDR ne sert qu'à un logiciel à la fois)":
        "The SDR station is running: stop it for the test?\n(an SDR serves only one program at a time)",
    "Poste SDR en marche": "SDR station running",
    "✔ Oui, le retenir": "✔ Yes, remember it", "Oui, le retenir": "Yes, remember it",
    "✖ Non": "✖ No", "Non": "No",
    "🔊 Pilote {} kHz entendu sur {} : c'est bien ton émetteur ?": "🔊 Pilot {} kHz heard on {}: is it really your transmitter?",
    "🚨 Aller à l'alarme": "🚨 Go to the alarm", "Aller à l'alarme": "Go to the alarm",
    "🚨 {} sur {} : hors de la fenêtre du SDR.": "🚨 {} on {}: outside the SDR window.",
})

# ---------------------------------------------------------------- 8.0 : SDR en bêta
EXACT.update({"📡 SDR (bêta)": "📡 SDR (beta)", "📟+📡 Combiné (bêta)": "📟+📡 Combined (beta)",
              "📡 SDR (bêta : écoute et moniteur)": "📡 SDR (beta: listening and monitor)",
              "SDR (bêta)": "SDR (beta)", "Combiné (bêta)": "Combined (beta)"})

# ---------------------------------------------------------------- 8.0 : c'est quoi un tinySA, un SDR
EXACT.update({
    "📟 tinySA = un petit analyseur de spectre. Il BALAYE toute une bande (par exemple 470–694 MHz), fréquence après "
    "fréquence, et mesure la puissance de chacune en dBm. Parfait pour SURVEILLER tous tes micros d'un coup et voir ce "
    "qui occupe le site. Il ne fait pas entendre le son.":
        "📟 tinySA = a small spectrum analyser. It SWEEPS a whole band (for example 470–694 MHz), frequency after "
        "frequency, and measures the power of each in dBm. Perfect to MONITOR all your mics at once and see what "
        "occupies the site. It doesn't let you hear the sound.",
    "📡 SDR = une radio logicielle (HackRF, SDRplay, RTL-SDR…). Elle reçoit d'un coup une FENÊTRE de quelques MHz, sans "
    "trou, et peut DÉMODULER : tu ENTENDS le son d'un micro analogique. Elle voit moins large d'un coup que le balayage "
    "du tinySA, et ses niveaux sont en vrais dBm une fois calés sur un tinySA. (Fonctions SDR en bêta.)":
        "📡 SDR = a software-defined radio (HackRF, SDRplay, RTL-SDR…). It receives a WINDOW of a few MHz at once, "
        "without gaps, and can DEMODULATE: you HEAR the sound of an analog mic. It sees less wide at once than the "
        "tinySA's sweep, and its levels are in real dBm once calibrated on a tinySA. (SDR features in beta.)",
    "📟+📡 Les deux ensemble : le tinySA surveille tout le site, le SDR écoute et regarde de près un micro ou une zone.":
        "📟+📡 Both together: the tinySA monitors the whole site, the SDR listens and looks closely at a mic or an area.",
    "tinySA": "tinySA", "SDR": "SDR", "Démoduler": "Demodulate",
    "Un petit analyseur de spectre : il balaye toute une bande, fréquence après fréquence, et mesure la puissance de "
    "chacune en dBm. C'est l'appareil de base de l'appli pour SURVEILLER tous tes micros. Il ne fait pas entendre le son.":
        "A small spectrum analyser: it sweeps a whole band, frequency after frequency, and measures the power of each in "
        "dBm. It's the app's basic device to MONITOR all your mics. It doesn't let you hear the sound.",
    "Radio logicielle (HackRF, SDRplay, RTL-SDR…) : elle reçoit d'un coup une fenêtre de quelques MHz, sans trou, et "
    "peut démoduler : tu entends un micro analogique. Moins large d'un coup que le tinySA ; ses niveaux sont justes une "
    "fois calés sur un tinySA. (Bêta.)": "Software-defined radio (HackRF, SDRplay, RTL-SDR…): it receives a window of a "
                                         "few MHz at once, without gaps, and can demodulate: you hear an analog mic. "
                                         "Less wide at once than the tinySA; its levels are right once calibrated on a "
                                         "tinySA. (Beta.)",
    "Retrouver le son transporté par une onde radio (ce que fait un récepteur de micro). Le SDR sait le faire, le tinySA "
    "non. Les micros numériques ne se démodulent pas : leur son est codé, souvent chiffré.":
        "Recovering the sound carried by a radio wave (what a mic receiver does). The SDR can do it, the tinySA can't. "
        "Digital mics can't be demodulated: their sound is coded, often encrypted.",
    "Ce que tu utilises :": "What you use:",
    "Chaque mode a sa disposition de base et des pré-affichages ; ensuite tu bouges les panneaux comme tu veux (ta "
    "disposition est retenue).": "Each mode has its base layout and preset views; then you move the panels as you like "
                                 "(your layout is remembered).",
    "Ton SDR : 📡 Réglages SDR pour le changer.": "Your SDR: 📡 SDR settings to change it.",
    "Le spectre du SDR : la fenêtre de quelques MHz qu'il reçoit en entier, sans trou (ce n'est pas le balayage du "
    "tinySA, qui couvre toute la bande).": "The SDR spectrum: the window of a few MHz it receives in full, without gaps "
                                          "(it's not the tinySA's sweep, which covers the whole band).",
    "Clic = écouter (A) · clic droit = B · molette = zoom.": "Click = listen (A) · right-click = B · wheel = zoom.",
})

# 8.0.2 : plusieurs écrans
EXACT.update({
    'Affiche un grand numéro sur chaque écran pendant 3 secondes.': 'Shows a big number on each screen for 3 seconds.',
    'Caché': 'Hidden',
    'Choisir quel panneau va sur quel écran.': 'Choose which panel goes on which screen.',
    "Choisis quel panneau va sur quel écran : tinySA complet sur l'un, SDR complet sur l'autre, ou ton mélange.": 'Choose which panel goes on which screen: full tinySA on one, full SDR on the other, or your own mix.',
    'Fenêtre de cet écran : ses panneaux se déplacent par leur barre de titre (côte à côte, en onglets). F11 : plein écran.': "This screen's window: move its panels by their title bar (side by side, in tabs). F11: full screen.",
    'Ferme cette fenêtre (la répartition reste en place).': 'Closes this window (the layout stays in place).',
    'Met les panneaux sur les écrans choisis.': 'Puts the panels on the chosen screens.',
    'Panneau': 'Panel',
    'Plein écran sur les autres écrans (sans barre des tâches)': 'Full screen on the other screens (no taskbar)',
    "Pour chaque panneau : l'écran où il va (« fenêtre principale » = celui de la fenêtre avec les menus), ou caché. Les panneaux d'un même autre écran sont réunis dans une fenêtre complète, où tu les ranges comme tu veux.": 'For each panel: the screen it goes on (“main window” = the one with the menus), or hidden. Panels sent to the same other screen are gathered in a full window, where you arrange them as you like.',
    'Préréglages': 'Presets',
    'Remet tous les panneaux dans la fenêtre principale (disposition de base du mode).': "Puts every panel back in the main window (the mode's base layout).",
    'Remet tous les panneaux dans la fenêtre principale.': 'Puts every panel back in the main window.',
    'Remplit le tableau ci-dessous ; « Appliquer » pour le mettre en place.': 'Fills the table below; “Apply” to put it in place.',
    'Sinon : fenêtre agrandie (la barre des tâches reste visible). F11 pour basculer.': 'Otherwise: maximized window (the taskbar stays visible). F11 to switch.',
    'Va sur': 'Goes on',
    'fenêtre principale': 'main window',
    'fenêtre principale ici': 'main window here',
    'Écran où va ce panneau, ou « Caché ».': 'Screen this panel goes on, or “Hidden”.',
    '⚠ Un seul écran détecté : branche le 2ᵉ (Windows : Paramètres › Affichage › « Étendre ces affichages »), puis rouvre cette fenêtre. Tu peux déjà cacher ou montrer des panneaux.': '⚠ Only one screen detected: plug in the 2nd one (Windows: Settings › Display › “Extend these displays”), then reopen this window. You can already hide or show panels.',
    '✔ Appliquer': '✔ Apply',
    '👋 Identifier les écrans': '👋 Identify screens',
    '📋 Mes fréquences': '📋 My frequencies',
    "📋 Mes fréquences et journal sur l'autre écran": '📋 My frequencies and log on the other screen',
    '📌 Tous les panneaux sont revenus dans la fenêtre principale.': '📌 All panels are back in the main window.',
    '📌 Tout ramener': '📌 Bring all back',
    '📝 Journal': '📝 Log',
    '📟 Spectre tinySA': '📟 tinySA spectrum',
    '📟 Waterfall tinySA': '📟 tinySA waterfall',
    '🔔 Alarmes': '🔔 Alarms',
    '📡 SDR · Récepteur': '📡 SDR · Receiver',
    '📡 SDR · Spectre': '📡 SDR · Spectrum',
    '📡 SDR · Waterfall': '📡 SDR · Waterfall',
    '📡 SDR · Mes micros': '📡 SDR · My mics',
    "📟 tinySA ici · 📡 SDR sur l'autre écran": '📟 tinySA here · 📡 SDR on the other screen',
    "📡 SDR ici · 📟 tinySA sur l'autre écran": '📡 SDR here · 📟 tinySA on the other screen',
    '🧩 Tout dans la fenêtre principale': '🧩 Everything in the main window',
    '🖥 Plusieurs écrans': '🖥 Several screens',
    '🖥 Plusieurs écrans (tinySA, SDR, listes)…': '🖥 Several screens (tinySA, SDR, lists)…',
    "🖥 Plusieurs écrans (tinySA sur l'un, SDR sur l'autre…)": '🖥 Several screens (tinySA on one, SDR on the other…)',
    '🖥 Tout est dans la fenêtre principale.': '🖥 Everything is in the main window.',
    '⛶ Plein écran': '⛶ Full screen',
    '🖥 Écrans…': '🖥 Screens…',
    'Plein écran sur cet écran (F11 ; Échap pour sortir).': 'Full screen on this screen (F11; Esc to leave).',
    'Fermer': 'Close',
})
EXACT.update({
    'Écran {}': 'Screen {}',
    'Écran {} : {} · {}×{}': 'Screen {}: {} · {}×{}',
    "🖥 « {} » est sur l'écran {} — cliquer pour tout ramener": '🖥 “{}” is on screen {} — click to bring everything back',
    '🖥 Panneaux répartis sur {} écran(s) : bouge-les par leur barre de titre ; « 📌 Tout ramener » pour revenir.': '🖥 Panels spread over {} screen(s): move them by their title bar; “📌 Bring all back” to undo.',
})

# 8.0.2 : micros suivis par le SDR
EXACT.update({
    'Ajoute les lignes choisies dans « Mes fréquences » aux micros suivis par ce SDR (aussi : clic droit dans Mes fréquences › 📡, ou Ctrl+Maj+F).': 'Adds the rows selected in “My frequencies” to the mics followed by this SDR (also: right-click in My frequencies › 📡, or Ctrl+Shift+F).',
    "Aucun de tes micros choisis n'est dans la plage de ce SDR.": 'None of your chosen mics is within this SDR range.',
    'Ce que suit ce SDR : les micros que tu as choisis, ou tous ceux de ses scènes.': 'What this SDR follows: the mics you chose, or all those of its scenes.',
    "Choisis d'abord une ou plusieurs lignes dans « Mes fréquences ».": 'First select one or more rows in “My frequencies”.',
    'Ctrl+Shift+F': 'Ctrl+Shift+F',
    'Le SDR suit de nouveau tous les micros (de ses scènes).': 'The SDR follows all mics again (of its scenes).',
    'Ne plus suivre': 'Stop following',
    "Pour n'en suivre que quelques-uns : choisis-les dans « Mes fréquences » puis « ＋ Ajouter ma sélection » (ou clic droit › 📡).": 'To follow only some of them: select them in “My frequencies” then “＋ Add my selection” (or right-click › 📡).',
    'Retire les micros choisis ici de ceux que suit ce SDR (Suppr).': 'Removes the mics selected here from those this SDR follows (Del).',
    'Suivre ({} micro(s))': 'Follow ({} mic(s))',
    'Suivre de nouveau tous les micros': 'Follow all mics again',
    'Tous les micros suivis par ce SDR': 'All mics followed by this SDR',
    'de ses scènes': 'of its scenes',
    '↪ hors de la fenêtre (clic = y aller)': '↪ outside the window (click = go there)',
    '↺ Tous': '↺ All',
    '＋ Ajouter ma sélection': '＋ Add my selection',
    '📡 Le SDR suit de nouveau tous les micros': '📡 The SDR follows all mics again',
    '📡 Le SDR suit de nouveau tous les micros.': '📡 The SDR follows all mics again.',
    '📡 Ne plus suivre avec le SDR': '📡 Stop following with the SDR',
    '📡 Suit tous les micros': '📡 Follows all mics',
    '📡 Suit {} micro(s) choisi(s)': '📡 Follows {} chosen mic(s)',
    '📡 Suivre avec le SDR ({} micro(s))  Ctrl+Maj+F': '📡 Follow with the SDR ({} mic(s))  Ctrl+Shift+F',
    '📡 Suivre avec {}': '📡 Follow with {}',
    '📡 {} : {} micro(s) ajouté(s), {} suivi(s) en tout.': '📡 {}: {} mic(s) added, {} followed in all.',
    '📡 {} : {} micro(s) retiré(s), {} suivi(s) en tout.': '📡 {}: {} mic(s) removed, {} followed in all.',
    '📡 {} suit de nouveau tous les micros.': '📡 {} follows all mics again.',
    'Retirer': 'Remove',
})

SAME_TEMPLATES += ["tsm_{}_{}_{}.wav", "tsm_{}_{}_"]   # 8.0.2 : noms de fichiers temporaires

# 8.0.3 : une seule instance, générateur affectable, carillons
EXACT.update({
    'Applique ce son (et ce type de signal) à la cible choisie.': 'Applies this sound (and this signal type) to the chosen target.',
    "Automatique (d'après le statut)": 'Automatic (from the status)',
    'Brouilleur': 'Jammer',
    'Ce que ce micro émet dans les démos (tinySA et SDR) : micro FM avec ce son, micro numérique, coupures, brouilleur, rien.': 'What this mic transmits in the demos (tinySA and SDR): FM mic with this sound, digital mic, dropouts, jammer, nothing.',
    'Cible :': 'Target:',
    'Coupe de temps en temps': 'Drops out now and then',
    'Micro FM (avec son)': 'FM mic (with sound)',
    'Micro numérique (bloc)': 'Digital mic (block)',
    "Où va ce son : un micro de ta liste (il l'émet dans les démos tinySA / SDR), un son d'alarme, ou l'émission avec un HackRF.": 'Where this sound goes: a mic of your list (it transmits it in the tinySA / SDR demos), an alarm sound, or transmission with a HackRF.',
    'PySide6.QtNetwork': 'PySide6.QtNetwork',
    'Rien (éteint)': 'Nothing (off)',
    'Signal (démos) :': 'Signal (demos):',
    'RF Technical Monitor est déjà ouvert sur ce PC (regarde dans la barre des tâches).': 'RF Technical Monitor is already open on this PC (look in the taskbar).',
    'RF Technical Monitor était déjà ouvert : le voici.': 'RF Technical Monitor was already open: here it is.',
    'RFTechnicalMonitor-': 'RFTechnicalMonitor-',
    'Utiliser ce son pour…': 'Use this sound for…',
    'une seule instance (PySide6.QtNetwork)': 'single instance (PySide6.QtNetwork)',
    "À quoi ça sert ? Écouter un son de test ici, ou l'affecter (en bas) : à un micro de ta liste (il l'émet dans les modes démo tinySA et SDR), à un son d'alarme, ou à l'émission avec un HackRF.": 'What is it for? Listen to a test sound here, or assign it (below): to a mic of your list (it transmits it in the tinySA and SDR demo modes), to an alarm sound, or to transmission with a HackRF.',
    "✓ Son de l'appel des micros": '✓ Mic roll-call sound',
    '✔ Affecter': '✔ Assign',
    "✔ Ligne ajoutée à l'émission HackRF : règle sa fréquence.": '✔ Row added to the HackRF transmission: set its frequency.',
    '✔ Son « {} » affecté : {}.': '✔ Sound “{}” assigned: {}.',
    "✔ {} : « {} », {} — lance le mode démo (tinySA ou 🧪 SDR démo) pour le voir et l'écouter.": '✔ {}: “{}”, {} — start the demo mode (tinySA or 🧪 SDR demo) to see and hear it.',
    '🎤 {} · {} MHz (démos tinySA / SDR)': '🎤 {} · {} MHz (tinySA / SDR demos)',
    '🎵 Carillons doux (sortie audio au choix)': '🎵 Soft chimes (audio output of your choice)',
    '📟 Bips nets (anciens sons)': '📟 Sharp beeps (old sounds)',
    '📡 Émettre avec un HackRF (nouvelle ligne)': '📡 Transmit with a HackRF (new row)',
    "🔔 Son d'alarme critique": '🔔 Critical alarm sound',
    "🔔 Son d'alarme info": '🔔 Info alarm sound',
    "🔔 Son d'alarme normale": '🔔 Normal alarm sound',
})

# 8.1 : anciens noms (migration des dossiers) et notes de migration.txt : pas du texte d'interface
EXACT.update({"TinySA Monitor": "TinySA Monitor", "TinySAMonitor": "TinySAMonitor"})
SAME_TEMPLATES += ["dossier {} renommé en {}", "dossier {} gardé tel quel ({})", "config : copie impossible ({})",
                   "config copiée de {}"]
EXACT.update({"Anciennement « TinySA Monitor » (jusqu’à la 8.0).": "Formerly “TinySA Monitor” (up to 8.0)."})
TEMPLATES.update({
    "<b>{}</b> version <b>{}</b><br><i>{}</i><br>Python {} · Qt {}<br><br>tinySA : {}{}<br><br>Config : {}<br>Journaux : {}<br><br><small>{}<br>{}</small>":
        "<b>{}</b> version <b>{}</b><br><i>{}</i><br>Python {} · Qt {}<br><br>tinySA: {}{}<br><br>Config: {}<br>Logs: {}<br><br><small>{}<br>{}</small>",
})
EXACT.update({"À propos, version, où sont tes fichiers": "About, version, where your files are"})
# 8.1 : liste épurée
EXACT.update({
    "Astuces de la liste": "List tips",
    "Plus d'actions sur la liste : coller, exporter, supprimer, bandes, astuces.": "More list actions: paste, export, delete, bands, tips.",
    "Raccourcis et doubles-clics de la liste.": "List shortcuts and double-clicks.",
    "Remplace les bandes par des zones qui couvrent juste tes\nfréquences (scan plus rapide).": "Replaces the bands with zones that just cover your\nfrequencies (faster scan).",
    "↔ Bandes d'après la liste": "↔ Bands from the list",
    "❓ Astuces de la liste": "❓ List tips",
    "📤 Exporter la liste": "📤 Export the list",
    "🗑 Supprimer la sélection  (Suppr)": "🗑 Delete the selection  (Del)",
    "📋 Coller une liste": "📋 Paste a list",
})
# 8.1 : feuilles de style (pas du texte)
EXACT.update({"QFrame#carte{border:%s; border-radius:10px; background:%s}":
              "QFrame#carte{border:%s; border-radius:10px; background:%s}"})
SAME_TEMPLATES += ["2px solid {}", "1px solid {}", "rgba({},{},{},{})"]
EXACT.update({
    "Même sortie que les sons de l'appli": "Same output as the app sounds",
    "Où sort le son des micros écoutés avec le SDR (poste SDR, 🎧 Écouter, moniteur, temps\nréel). Par ex. l'écoute dans un casque, les alarmes sur les enceintes.":
        "Where the sound of the mics heard with the SDR comes out (SDR station, 🎧 Listen, monitor, real\ntime). E.g. listening in headphones, alarms on the speakers.",
    "Sortie de l'écoute SDR :": "SDR listening output:",
})
EXACT.update({
    "calcul {} %, attente {} %": "computing {} %, waiting {} %",
    "Le PC ne suit pas le débit du SDR : le son aura des trous.\n« Calcul » = le temps que le traitement prend vraiment ; « attente » = le temps où il attend le processeur\n(l'affichage ou un autre programme l'occupe). Beaucoup d'attente : ferme des panneaux SDR,\nbaisse la FFT, ou passe en mode Simple.":
        "The PC can't keep up with the SDR rate: the sound will have gaps.\n“Computing” = the time the processing really takes; “waiting” = the time it waits for the processor\n(the display or another program is using it). Lots of waiting: close SDR panels,\nlower the FFT, or switch to Simple mode.",
})

# 8.1 : échelles de niveau
EXACT.update({
    '1 mW sur 50 Ω': '1 mW into 50 Ω',
    'Spectre, seuils, niveaux mesurés (tinySA, SDR)': 'Spectrum, thresholds, measured levels (tinySA, SDR)',
    "L'unité de base de l'appli. −100 dBm = bruit de fond typique, −30 dBm = signal très fort.": "The app's base unit. −100 dBm = typical noise floor, −30 dBm = very strong signal.",
    '1 µV sur 50 Ω (= dBm + 107)': '1 µV into 50 Ω (= dBm + 107)',
    'Fiches de récepteurs, Wisycom Manager, normes': 'Receiver data sheets, Wisycom Manager, standards',
    '« Sensibilité 10 dBµV » = −97 dBm. ⚙ › Unité des niveaux.': '“Sensitivity 10 dBµV” = −97 dBm. ⚙ › Level unit.',
    '1 W (= dBm − 30)': '1 W (= dBm − 30)',
    "Puissance d'émetteurs, réglementation": 'Transmitter power, regulations',
    'Un émetteur de 50 mW = 17 dBm = −13 dBW.': 'A 50 mW transmitter = 17 dBm = −13 dBW.',
    '1 µW (= dBm + 30)': '1 µW (= dBm + 30)',
    'Fiches techniques, très petits niveaux': 'Data sheets, very small levels',
    '−70 dBm = −40 dBµW.': '−70 dBm = −40 dBµW.',
    'valeurs directes sur 50 Ω': 'direct values into 50 Ω',
    "Lecture « physique » d'un niveau": 'A “physical” reading of a level',
    'Affichées au survol du spectre à côté du dBm.': 'Shown when hovering the spectrum, next to the dBm.',
    'échelle WSM : 0 % = −120 dBm, 100 % = 0 dBm': 'WSM scale: 0 % = −120 dBm, 100 % = 0 dBm',
    'Sennheiser WSM': 'Sennheiser WSM',
    'Pour comparer avec un scan WSM.': 'To compare with a WSM scan.',
    'pleine échelle numérique (sinus crête = 0)': 'digital full scale (sine peak = 0)',
    'Son numérique : générateur, écoute SDR, WAV': 'Digital sound: generator, SDR listening, WAV',
    "Le niveau des vu-mètres de l'appli. Jamais au-dessus de 0 : ça coupe.": "The level of the app's meters. Never above 0: it clips.",
    '0,775 V RMS': '0.775 V RMS',
    'Niveau analogique pro (consoles, sorties de récepteurs)': 'Pro analog level (desks, receiver outputs)',
    "+4 dBu = niveau ligne pro. Avec l'alignement EBU, −18 dBFS = 0 dBu.": '+4 dBu = pro line level. With EBU alignment, −18 dBFS = 0 dBu.',
    '1 V RMS (= dBu − 2,21)': '1 V RMS (= dBu − 2.21)',
    'Matériel grand public, certaines fiches': 'Consumer gear, some data sheets',
    '−10 dBV = niveau ligne grand public (0,316 V).': '−10 dBV = consumer line level (0.316 V).',
    'tension efficace': 'RMS voltage',
    "Multimètre, fiches d'entrées / sorties": 'Multimeter, input / output specs',
    '+4 dBu = 1,228 V ; 0 dBu = 0,775 V ; 0 dBV = 1 V.': '+4 dBu = 1.228 V; 0 dBu = 0.775 V; 0 dBV = 1 V.',
    '+4 dBu (1,228 V)': '+4 dBu (1.228 V)',
    'Vu-mètres analogiques à aiguille': 'Analog needle VU meters',
    '0 VU = +4 dBu. Le VU est lent (300 ms) : il montre la moyenne, pas les crêtes.': '0 VU = +4 dBu. The VU is slow (300 ms): it shows the average, not the peaks.',
    'une référence que TU choisis': 'a reference YOU choose',
    'Comparer à un niveau de base (« ce pack = 0 »)': 'Compare to a base level (“this pack = 0”)',
    "Règle la référence dBr dans l'échelle des vu-mètres.": 'Set the dBr reference in the meter scale.',
    'pleine échelle, crêtes entre échantillons comprises': 'full scale, including peaks between samples',
    'Diffusion, mastering': 'Broadcast, mastering',
    'Une crête à 0 dBFS peut dépasser après conversion : on vise ≤ −1 dBTP.': 'A peak at 0 dBFS can go over after conversion: aim for ≤ −1 dBTP.',
    'Alignement': 'Alignment',
    'EBU R68 : −18 dBFS = 0 dBu · SMPTE RP155 : −20 dBFS = +4 dBu': 'EBU R68: −18 dBFS = 0 dBu · SMPTE RP155: −20 dBFS = +4 dBu',
    'Faire correspondre numérique et analogique': 'Matching digital and analog',
    'Le ton de référence 1 kHz à −18 dBFS (EBU) ou −20 dBFS (SMPTE).': 'The 1 kHz reference tone at −18 dBFS (EBU) or −20 dBFS (SMPTE).',
    'sonie perçue (EBU R128)': 'perceived loudness (EBU R128)',
    'Diffusion, streaming': 'Broadcast, streaming',
    'Cibles : −23 LUFS (EBU R128), −24 LKFS (USA), ~−14 LUFS en streaming. LU = écart à la cible.': 'Targets: −23 LUFS (EBU R128), −24 LKFS (USA), ~−14 LUFS for streaming. LU = gap to the target.',
    'crête-mètres de consoles ; K-20 / K-14 / K-12 = 0 à −20 / −14 / −12 dBFS': 'desk peak meters; K-20 / K-14 / K-12 = 0 at −20 / −14 / −12 dBFS',
    'Habitudes de studio et de diffusion': 'Studio and broadcast habits',
    "Pour lire une console ; l'appli reste en dBFS.": 'To read a desk; the app stays in dBFS.',
    'Déviation FM': 'FM deviation',
    "déviation crête (kHz) ; « 0 dB » = la nominale de l'appareil": 'peak deviation (kHz); “0 dB” = the device nominal',
    'Calibrer une liaison émetteur / récepteur': 'Calibrating a transmitter / receiver link',
    "Le générateur affiche la déviation d'un niveau ; l'écoute SDR mesure celle d'un pack et dit de combien de dB il est au-dessus / au-dessous de la nominale.": 'The generator shows the deviation of a level; SDR listening measures a pack’s and says how many dB it is above / below the nominal.',
    'Sensibilité micro': 'Mic sensitivity',
    'mV/Pa ou dBV/Pa (1 Pa = 94 dB SPL)': 'mV/Pa or dBV/Pa (1 Pa = 94 dB SPL)',
    "Régler le gain d'entrée d'un pack": "Setting a pack's input gain",
    'Un micro de 10 mV/Pa sort −40 dBV à 94 dB SPL.': 'A 10 mV/Pa mic outputs −40 dBV at 94 dB SPL.',
    'S/B et THD+N': 'S/N and THD+N',
    'rapport signal / bruit (dB), distorsion + bruit (%)': 'signal-to-noise ratio (dB), distortion + noise (%)',
    "Qualité de la sortie d'un récepteur": "Quality of a receiver's output",
    "Avec un sinus de test, l'écoute SDR montre le souffle (niveau sans modulation) ; la distorsion n'est pas encore mesurée par l'appli.": 'With a test sine, SDR listening shows the hiss (level without modulation); distortion is not measured by the app yet.',
    "20 µPa (seuil d'audition)": '20 µPa (threshold of hearing)',
    'Niveau sonore dans la salle': 'Sound level in the room',
    "94 dB SPL = 1 Pa. Pas mesuré par l'appli (il faut un sonomètre).": '94 dB SPL = 1 Pa. Not measured by the app (you need a sound level meter).',
    "pondérations de l'oreille / des graves ; moyenne sur 10–15 min": 'ear / low-end weightings; average over 10–15 min',
    'Réglementation des concerts (102 dB(A) en France)': 'Concert regulations (102 dB(A) in France)',
    "Pour la fiche : pas mesuré par l'appli.": 'For reference: not measured by the app.',
    '1 mW sur 600 Ω (≈ dBu)': '1 mW into 600 Ω (≈ dBu)',
    'Vieille référence téléphonique': 'Old telephone reference',
    "⚠ Ne pas confondre avec le dBm RF (50 Ω) de l'appli.": "⚠ Not to be confused with the app's RF dBm (50 Ω).",
    'EBU R68 : −18 dBFS = 0 dBu': 'EBU R68: −18 dBFS = 0 dBu',
    'SMPTE RP155 : −20 dBFS = +4 dBu': 'SMPTE RP155: −20 dBFS = +4 dBu',
    'Broadcast / streaming : −14 dBFS = +4 dBu': 'Broadcast / streaming: −14 dBFS = +4 dBu',
    'RF (antenne, 50 Ω)': 'RF (antenna, 50 Ω)',
    'Audio (son électrique et numérique)': 'Audio (electrical and digital sound)',
    'Liaisons sans fil (calibration)': 'Wireless links (calibration)',
    'Son dans la salle': 'Sound in the room',
    'Deux mondes à ne pas mélanger : la RF (ce que reçoit l’antenne, en dBm sur 50 Ω) et l’audio (le son, en dBFS / dBu / dBV). Le tableau dit où chaque unité sert et comment l’utiliser ici. En gras : l’essentiel ; « option » : utile seulement dans certains cas.': 'Two worlds not to mix up: RF (what the antenna receives, in dBm into 50 Ω) and audio (the sound, in dBFS / dBu / dBV). The table says where each unit is used and how to use it here. In bold: the essentials; “option”: only useful in some cases.',
    'Unité': 'Unit',
    '0 dB =': '0 dB =',
    'Où ça sert': 'Where it is used',
    'Comment l’utiliser ici': 'How to use it here',
    'option': 'option',
    'Repères audio': 'Audio landmarks',
    'Situation': 'Situation',
    'Référence dBu': 'dBu reference',
    'Référence dBV': 'dBV reference',
    'Niveau pro nominal (0 VU)': 'Pro nominal level (0 VU)',
    'Niveau grand public': 'Consumer level',
    'Niveau micro typique': 'Typical mic level',
    'dBm': 'dBm',
    'dBµV': 'dBµV',
    'dBW': 'dBW',
    'dBµW': 'dBµW',
    'µV / pW': 'µV / pW',
    'dBFS': 'dBFS',
    'dBu': 'dBu',
    'dBV': 'dBV',
    'V RMS': 'V RMS',
    'dB VU': 'dB VU',
    'dBr': 'dBr',
    'dBTP': 'dBTP',
    'LUFS / LU': 'LUFS / LU',
    'PPM / K-System': 'PPM / K-System',
    'dB SPL': 'dB SPL',
    'dB(A) / dB(C) / LAeq': 'dB(A) / dB(C) / LAeq',
    'dBm (audio)': 'dBm (audio)',
    'dBµV (50 Ω)': 'dBµV (50 Ω)',
    'Personnalisé': 'Custom',
})
SAME_TEMPLATES += ["<h3>{}</h3><table border='1' cellspacing='0' cellpadding='4'><tr><th>{}</th><th>{}</th><th>{}</th><th>{}</th></tr>", "<h3>{}</h3><table border='1' cellspacing='0' cellpadding='4'><tr><th>{}</th><th>dBu</th><th>dBV</th><th>V RMS</th></tr>", "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>"]
EXACT.update({
    'Alignement :': 'Alignment:',
    'Alignement perso : ce niveau numérique…': 'Custom alignment: this digital level…',
    'Avec ces réglages : {} = {} = {} = {} · niveau visé {} = {}': 'With these settings: {} = {} = {} = {} · target level {} = {}',
    "Coché : le son est amené à ce niveau (moyen, RMS). Décoché : son niveau d'origine.\nRepère d'alignement courant : −18 dBFS (EBU) ou −20 dBFS (SMPTE).": 'Ticked: the sound is brought to this level (average, RMS). Unticked: its original level.\nCommon alignment mark: −18 dBFS (EBU) or −20 dBFS (SMPTE).',
    "Déviation FM mesurée sur A (crête), comparée à la déviation max du réglage d'écoute :\n0 dB = pile la nominale ; au-dessus = pack trop chaud (gain à baisser).": 'FM deviation measured on A (peak), compared to the max deviation of the listening setting:\n0 dB = right on the nominal; above = pack too hot (lower its gain).',
    'Ferme cette fenêtre (les réglages sont gardés).': 'Closes this window (the settings are kept).',
    "Mesuré sur le son qui sera joué : moyen (RMS), crête, True Peak, et la déviation FM\nque ce niveau donne sur un micro (0 dBFS = déviation max du réglage d'écoute).": 'Measured on the sound that will play: average (RMS), peak, True Peak, and the FM deviation\nthis level gives on a mic (0 dBFS = max deviation of the listening setting).',
    'Mettre le niveau visé du réglage (📏 Échelles et niveaux).': 'Use the target level from the settings (📏 Scales and levels).',
    'Niveau du son que tu entends (A démodulé).': 'Level of the sound you hear (A demodulated).',
    'Niveau qui vaut 0 dBr (ta référence).': 'Level that equals 0 dBr (your reference).',
    'Niveau visé :': 'Target level:',
    "Niveau visé par défaut (générateur, réglage d'un pack).": 'Default target level (generator, setting a pack).',
    "Niveau visé, dans l'unité choisie dans 📏 Échelles et niveaux.": 'Target level, in the unit chosen in 📏 Scales and levels.',
    'Perso :': 'Custom:',
    'Quel niveau numérique (dBFS) correspond à quel niveau analogique (dBu) chez toi :\nEBU (Europe) −18 dBFS = 0 dBu ; SMPTE (USA) −20 dBFS = +4 dBu ; ou le tien.': 'Which digital level (dBFS) matches which analog level (dBu) in your setup:\nEBU (Europe) −18 dBFS = 0 dBu; SMPTE (USA) −20 dBFS = +4 dBu; or yours.',
    'Référence dBr :': 'dBr reference:',
    'Régler le niveau à': 'Set the level to',
    'Sur 50 Ω : {}': 'Into 50 Ω: {}',
    'Unité des vu-mètres :': 'Meter unit:',
    "Unité des vu-mètres audio de l'appli (générateur, écoute SDR).": "Unit of the app's audio meters (generator, SDR listening).",
    'Unité des vu-mètres, alignement numérique / analogique (EBU, SMPTE), niveau visé, et la\nfiche qui explique toutes les échelles (RF et audio).': 'Meter unit, digital / analog alignment (EBU, SMPTE), target level, and the\nsheet that explains all the scales (RF and audio).',
    "Vu-mètre : barre = niveau moyen (RMS), trait = crête, losange = niveau visé.\nRepères −18 et −20 dBFS = niveaux d'alignement EBU / SMPTE. Clic = fiche des échelles.": 'Meter: bar = average level (RMS), line = peak, diamond = target level.\nMarks −18 and −20 dBFS = EBU / SMPTE alignment levels. Click = scales sheet.',
    'déviation {} kHz · {} dB / nominale {} kHz': 'deviation {} kHz · {} dB / nominal {} kHz',
    'moyen {} · crête {} · True Peak {} · en FM : déviation crête {} kHz (0 dBFS = {} kHz)': 'average {} · peak {} · True Peak {} · in FM: peak deviation {} kHz (0 dBFS = {} kHz)',
    'Échelles et niveaux : unité, alignement, et la fiche qui explique dBFS, dBu, dBV…': 'Scales and levels: unit, alignment, and the sheet that explains dBFS, dBu, dBV…',
    '… correspond à ce niveau analogique.': '… matches this analog level.',
    '📏 Échelles et niveaux': '📏 Scales and levels',
    '📏 Échelles et niveaux (dBFS, dBu, dBV…)': '📏 Scales and levels (dBFS, dBu, dBV…)',
    '📏 Échelles et niveaux (dBm, dBFS, dBu…)': '📏 Scales and levels (dBm, dBFS, dBu…)',
})
SAME_TEMPLATES += [' · {} dBFS']
EXACT.update({
    'dBFS': 'dBFS',
    "Niveau d'un son NUMÉRIQUE par rapport au maximum possible (0 dBFS). Toujours négatif : au-dessus de 0, le son coupe. Les vu-mètres de l'appli (générateur, écoute SDR) sont en dBFS ; on cale souvent un récepteur avec un ton à −18 dBFS.": "Level of a DIGITAL sound relative to the maximum possible (0 dBFS). Always negative: above 0, the sound clips. The app's meters (generator, SDR listening) are in dBFS; a receiver is often calibrated with a tone at −18 dBFS.",
    'dBu / dBV': 'dBu / dBV',
    "Niveaux d'un son ANALOGIQUE (une tension). 0 dBu = 0,775 V, 0 dBV = 1 V (= +2,2 dBu). Niveau ligne pro : +4 dBu ; grand public : −10 dBV. Rien à voir avec le dBm de la RF.": 'Levels of an ANALOG sound (a voltage). 0 dBu = 0.775 V, 0 dBV = 1 V (= +2.2 dBu). Pro line level: +4 dBu; consumer: −10 dBV. Nothing to do with RF dBm.',
    'Alignement (EBU, SMPTE)': 'Alignment (EBU, SMPTE)',
    'La correspondance entre numérique et analogique de ton installation : EBU (Europe) −18 dBFS = 0 dBu ; SMPTE (USA) −20 dBFS = +4 dBu. Se règle dans 📏 Échelles et niveaux.': 'How digital and analog match in your setup: EBU (Europe) −18 dBFS = 0 dBu; SMPTE (USA) −20 dBFS = +4 dBu. Set in 📏 Scales and levels.',
    'True Peak (dBTP)': 'True Peak (dBTP)',
    "La vraie crête d'un son numérique, y compris entre deux échantillons : elle peut dépasser 0 dBFS après conversion. On vise ≤ −1 dBTP.": 'The real peak of a digital sound, including between two samples: it can go over 0 dBFS after conversion. Aim for ≤ −1 dBTP.',
    'Déviation FM': 'FM deviation',
    "De combien la fréquence d'un émetteur FM bouge avec le son (en kHz). Chaque appareil a une déviation nominale : trop de déviation = son qui sature au récepteur, trop peu = souffle. L'écoute SDR la mesure et la compare à la nominale.": "How much an FM transmitter's frequency moves with the sound (in kHz). Each device has a nominal deviation: too much = sound that distorts at the receiver, too little = hiss. SDR listening measures it and compares it to the nominal.",
})
EXACT.update({                                      # 8.1 : vu-mètres gradués, aiguille ou barre
    "🕐 Aiguille (vu-mètre analogique)": "🕐 Needle (analogue meter)",
    "▬ Barre (vu-mètre linéaire)": "▬ Bar (linear meter)",
    "Force du signal reçu dans le canal écouté (dBm) :\nrouge à gauche = très faible (risque de décrochage), orange = "
    "faible, vert = bon,\nrouge à droite = trop fort (le SDR sature : baisse la sensibilité).\nLe petit trait orange = le "
    "plus fort récemment. Valeurs justes si le SDR est calé (avec un tinySA).\nClic = changer d'affichage (aiguille / barre).":
        "Strength of the signal received in the listened channel (dBm):\nred on the left = very weak (dropout risk), orange "
        "= weak, green = good,\nred on the right = too strong (the SDR saturates: lower the sensitivity).\nThe small orange "
        "mark = the strongest recently. Values are right if the SDR is calibrated (with a tinySA).\n"
        "Click = change the display (needle / bar).",
})
EXACT["Volume de l'écoute sur ton PC (100 % = 0 dB). N'influence PAS le vu-mètre du son : il mesure le niveau reçu, avant le volume."] = \
    "Listening volume on your PC (100 % = 0 dB). Does NOT affect the sound meter: it measures the received level, before the volume."
SAME_TEMPLATES += ["{} % · {} dB"]
EXACT.update({"PRÉ": "PRE", "POST": "POST",
    "PRÉ : le vu-mètre mesure le son reçu, avant ton volume (pour caler un récepteur).\nPOST : il mesure ce que tu entends, après le volume et le mélange A + B.":
        "PRE: the meter measures the received sound, before your volume (to align a receiver).\nPOST: it measures what you hear, after the volume and the A + B mix."})
EXACT.update({                                      # 8.1 : gain du générateur
    "Gain appliqué au son. « Régler le niveau » décoché : c'est toi qui le règles.\nCoché : il est calculé pour atteindre le niveau visé (sur tout le fichier), sans jamais écrêter.":
        "Gain applied to the sound. “Set the level” unticked: you set it yourself.\nTicked: it is calculated to reach the target level (over the whole file), without ever clipping.",
    "calculé pour le niveau visé": "calculated for the target level",
    "⚠ limité par la crête : niveau visé pas atteint (le son écrêterait)": "⚠ limited by the peak: target level not reached (the sound would clip)",
    "color: #ff9f0a;": "color: #ff9f0a;",
    "Gain :": "Gain:",
})
EXACT["spectre {} · démod {} · reste {} ms/50"] = "spectrum {} · demod {} · other {} ms/50"
EXACT["spectre allégé (PC à la peine), son prioritaire"] = "lighter spectrum (PC struggling), sound first"
EXACT.update({"FM": "FM", "pilote+santé": "pilot+health", "mix": "mix", "filtre": "filter", "compander": "compander"})
EXACT["Volume. Double-clic = 100 % (0 dB)."] = "Volume. Double-click = 100 % (0 dB)."
EXACT.update({                                      # 8.1 : vues de phase du Récepteur
    "Ce que montre la fenêtre du canal écouté (A) :\nspectre = la porteuse et ses voisins ; constellation = le signal I/Q (un FM fait un cercle) ;\nphase = comment la phase bouge dans le temps ; fréquence instantanée = ce que le démodulateur FM entend (la modulation).":
        "What the listened channel window (A) shows:\nspectrum = the carrier and its neighbours; constellation = the I/Q signal (FM draws a circle);\nphase = how the phase moves over time; instantaneous frequency = what the FM demodulator hears (the modulation).",
    "Ce que montre la fenêtre du son :\nspectre = les fréquences du son ; oscilloscope = la forme d'onde (G en vert, D en orange) ;\ngoniomètre = la phase entre gauche et droite (trait vertical = mono, horizontal = hors phase).":
        "What the sound window shows:\nspectrum = the frequencies of the sound; oscilloscope = the waveform (L in green, R in orange);\ngoniometer = the phase between left and right (vertical line = mono, horizontal = out of phase).",
    "Constellation I/Q": "I/Q constellation", "Fréquence instantanée (FM)": "Instantaneous frequency (FM)",
    "Goniomètre (phase G/D)": "Goniometer (L/R phase)", "I / Q (normalisés)": "I / Q (normalised)",
    "Oscilloscope": "Oscilloscope", "Phase dans le temps": "Phase over time", "Spectre du canal": "Channel spectrum",
    "Spectre du son": "Sound spectrum", "corrélation G/D {}": "L/R correlation {}", "goniomètre G/D": "L/R goniometer",
    "ms (vert = G, orange = D)": "ms (green = L, orange = R)",
    "ms · phase (degrés)": "ms · phase (degrees)", "ms · kHz (écart de fréquence)": "ms · kHz (frequency offset)",
})
EXACT.update({                                      # 8.1 (audit) : fusion des dossiers à la migration
    "Changement de nom : tes fichiers": "Name change: your files",
    "RF Technical Monitor range maintenant tes shows, journaux et profils dans :\n{}\n\nL'ancien dossier existait encore : tout ce qui manquait a été déplacé. {} fichier(s) existaient des deux côtés avec le même nom : ils sont RESTÉS dans\n{}\n(rien n'a été écrasé ; la liste est dans LISEZMOI_migration.txt).":
        "RF Technical Monitor now keeps your shows, logs and profiles in:\n{}\n\nThe old folder still existed: everything missing was moved. {} file(s) existed on both sides with the same name: they STAYED in\n{}\n(nothing was overwritten; the list is in LISEZMOI_migration.txt).",
})
EXACT["LISEZMOI_migration.txt"] = "LISEZMOI_migration.txt"
SAME_TEMPLATES += [   # 8.1 : notes de migration (fichiers de l'utilisateur, en français)
    "RF Technical Monitor 8.1 utilise maintenant {}.\nCes fichiers existaient déjà là-bas avec le même nom : ils sont restés ici, rien n'a été écrasé. Compare-les et garde ceux que tu veux :\n",
    "dossier {} fusionné dans {} : {} fichier(s) déplacé(s), {} laissé(s) (déjà présents)"]
EXACT.update({                                      # 8.1 : données simulées toujours marquées
    " (SIMULÉ, démo)": " (SIMULATED, demo)", " · 🧪 DÉMO (simulé)": " · 🧪 DEMO (simulated)",
    "simulé (démo)": "simulated (demo)", "simulé (démo) · ": "simulated (demo) · ",
    "🧪 DÉMO : données simulées": "🧪 DEMO: simulated data", "🧪 SIMULÉ (démo)": "🧪 SIMULATED (demo)",
    "🧪 SIMULÉ (démo) · ": "🧪 SIMULATED (demo) · ",
})
EXACT.update({                                      # 8.2 : 🧪 Labo SDR / RF Compander Lab, flux, pannes simulées
    "1. Dans 🎵 Générateur audio, choisis « Signal de test : escalier de niveaux » et envoie-le dans l'entrée audio du pack (câble).\n2. Écoute ce micro au poste SDR (A).\n3. Attends au moins {} s, puis mesure : la pente donne le vrai taux de compression de l'émetteur.":
        "1. In 🎵 Audio generator, choose “Test signal: level staircase” and feed it into the pack's audio input (cable).\n2. Listen to this mic on the SDR station (A).\n3. Wait at least {} s, then measure: the slope gives the transmitter's real compression ratio.",
    "1. Son : entrée et sortie (100 ms)": "1. Audio: input and output (100 ms)",
    "2. Niveau dans le temps": "2. Level over time",
    "2:1, détecteur efficace": "2:1, RMS detector",
    "2:1, rapide": "2:1, fast",
    "2:1, redressement moyen": "2:1, average rectifier",
    "3. IQ dans le temps (2 ms) : I et Q": "3. IQ over time (2 ms): I and Q",
    "4. Constellation (canal)": "4. Constellation (channel)",
    "5. Spectre de l'IQ": "5. IQ spectrum",
    "6. Fréquence instantanée (ce qu'entend le démodulateur)": "6. Instantaneous frequency (what the demodulator hears)",
    "8.2 : ce que l'appli sait faire avec chaque SDR (balayage, écoute, émission, dBm) et ce qui\na été essayé en vrai.":
        "8.2: what the app can do with each SDR (sweep, listening, transmit, dBm) and what\nhas been tried for real.",
    "8.2 : le banc de mesure du SDR : chaîne complète d'un micro HF (son -> compresseur -> FM -> SDR ->\nexpanseur), comparaison des compandeurs (transfert, transitoires, EQ, phase, rapport), en direct sur\nle son reçu (écoute A/B, mesure d'un vrai émetteur), modulations, pannes simulées.":
        "8.2: the SDR test bench: the full chain of a wireless mic (audio -> compressor -> FM -> SDR ->\nexpander), compander comparison (transfer, transients, EQ, phase, report), live on\nthe received audio (A/B listening, measuring a real transmitter), modulations, simulated faults.",
    "A : {} dB": "A: {} dB",
    "AM (aviation)": "AM (aviation)",
    "Approché d'après une documentation publique": "Approximated from public documentation",
    "Aucun (pas d'expanseur)": "None (no expander)",
    "Aucun (pas de compresseur)": "None (no compressor)",
    "Aucun traitement": "No processing",
    "Aucune": "None",
    "Aucune panne en cours.": "No fault running.",
    "Autre signal dans le canal, à {} kHz de la porteuse": "Another signal in the channel, {} kHz from the carrier",
    "Bits": "Bits",
    "Blocs perdus (USB qui sature)": "Lost blocks (USB overloaded)",
    "Blocs perdus (trous dans l'IQ)": "Lost blocks (gaps in the IQ)",
    "Brouilleur juste à côté": "Interferer right next to it",
    "Brouilleur sur un micro": "Interferer on a mic",
    "Bruit fort (antenne loin)": "Strong noise (antenna far away)",
    "Calcule d'abord (▶ Calculer).": "Compute first (▶ Compute).",
    "Ce qu'on voit :": "What you see:",
    "Ce que l'appli sait faire avec chaque SDR (balayage, écoute, émission, dBm calibrés),\net ce qui a été essayé avec le vrai matériel.":
        "What the app can do with each SDR (sweep, listening, transmit, calibrated dBm),\nand what has been tried with the real hardware.",
    "Ce que l'appli sait faire avec chaque SDR. « Essayé en vrai » : non pour tous à ce jour (fait sur des faux SDR et le 🧪 SDR démo).":
        "What the app can do with each SDR. “Tried for real”: no for all so far (done on fake SDRs and the 🧪 SDR demo).",
    "Chaîne propre.": "Clean chain.",
    "Choisis un son, des compandeurs, une panne, puis ▶ Calculer.": "Choose an audio source, companders, a fault, then ▶ Compute.",
    "Clics / trous dans le son ; en direct, l'appli compte les « échantillons perdus » du flux.":
        "Clicks / gaps in the audio; live, the app counts the stream's “lost samples”.",
    "Coche au moins un modèle.": "Tick at least one model.",
    "Coche les modèles à comparer, puis ▶ Comparer.": "Tick the models to compare, then ▶ Compare.",
    "Compandeur RMS 2:1 (type dbx)": "RMS 2:1 compander (dbx type)",
    "Compandeur analogique": "Analog compander",
    "Compandeurs différents à l'émission et à la réception : la dynamique est faussée":
        "Different companders at transmit and receive: the dynamics are wrong",
    "Compare d'abord (▶ Comparer).": "Compare first (▶ Compare).",
    "Compresseur de l'émetteur (le pack).": "Transmitter compressor (the pack).",
    "Compresseur de l'émetteur, le même pour tous (la référence de la comparaison).":
        "Transmitter compressor, the same for all (the reference of the comparison).",
    "Conditions de comparaison": "Comparison conditions",
    "Courbe de transfert du récepteur (mesurée ; pointillés = formule)": "Receiver transfer curve (measured; dotted = formula)",
    "Courbe réelle non publiée : modèle 2:1 réglé au jugé d'après la description du fabricant. Non validé par une mesure sur le vrai matériel.":
        "Real curve not published: 2:1 model tuned by judgement from the maker's description. Not validated by a measurement on the real hardware.",
    "Crête": "Peak",
    "Crête entrée / sortie": "Peak in / out",
    "Descente": "Release",
    "Différences observées": "Observed differences",
    "Documentation": "Documentation",
    "Durée de la source": "Source duration",
    "Dynamique réduite (1,5:1)": "Reduced dynamics (1.5:1)",
    "Dynamique réduite, genou": "Reduced dynamics, knee",
    "Débit max": "Max rate",
    "Définition (sortie = entrée)": "Definition (output = input)",
    "Démarre un poste SDR (▶ dans le Récepteur) et écoute un micro FM en A : le son reçu passe ici dans chaque modèle. Pas de SDR ? 🧪 SDR démo.":
        "Start an SDR station (▶ in the Receiver) and listen to an FM mic on A: the received audio goes through each model here. No SDR? 🧪 SDR demo.",
    "Dépassement": "Overshoot",
    "Dérive mesurée : {} kHz": "Measured drift: {} kHz",
    "Désaccentuation": "De-emphasis",
    "Désaccentuation (et pré-accentuation de l'émetteur) quand le modèle n'impose pas la sienne.":
        "De-emphasis (and transmitter pre-emphasis) when the model doesn't impose its own.",
    "Désaccentuation 50 µs": "50 µs de-emphasis",
    "Désaccentuation 75 µs": "75 µs de-emphasis",
    "Désaccentuation par défaut": "Default de-emphasis",
    "Déviation": "Deviation",
    "Déviation crête de l'émetteur (= 0 dBFS du son).": "Transmitter peak deviation (= 0 dBFS audio).",
    "ENC": "ENC", "ENC 1.2": "ENC 1.2", "ENR": "ENR", "ENR 1.2": "ENR 1.2", "ENS": "ENS",
    "EQ en direct : sortie / son reçu": "Live EQ: output / received audio",
    "Erreur": "Error",
    "Erreur résiduelle": "Residual error",
    "Escalier non reconnu : vérifie que le signal de test passe bien (silence repère, marches qui montent), et que le son n'est pas coupé par le squelch.":
        "Staircase not recognised: check that the test signal gets through (marker silence, rising steps) and that the squelch isn't cutting the audio.",
    "Escalier pas encore complet : attends encore quelques secondes et recommence.":
        "Staircase not complete yet: wait a few more seconds and try again.",
    "Essayé en vrai": "Tried for real",
    "Expanseur du récepteur. Différent de l'émetteur = dynamique faussée (essaie !).":
        "Receiver expander. Different from the transmitter = wrong dynamics (try it!).",
    "FM large (micro HF)": "Wide FM (wireless mic)",
    "Fabricant": "Maker",
    "Fenêtre utile": "Usable window",
    "Fiche": "Datasheet",
    "Fiche du modèle": "Model sheet",
    "Fiche technique publique du circuit": "Public datasheet of the chip",
    "Fiches produit (nom du procédé seulement)": "Product sheets (name of the process only)",
    "Fidélité": "Fidelity",
    "Fidélité : erreur résiduelle {} dB (plus c'est bas, mieux c'est)": "Fidelity: residual error {} dB (lower is better)",
    "Fige le spectre actuel (ou les pics gardés) en pointillés, pour comparer plus tard :\n« avant / après », antenne A contre antenne B… Re-clic = l'effacer.":
        "Freezes the current spectrum (or the held peaks) as a dashed line, to compare later:\n“before / after”, antenna A versus antenna B… Click again = clear it.",
    "Filtre du 1er ordre (Amériques)": "1st-order filter (Americas)",
    "Filtre du 1er ordre (Europe)": "1st-order filter (Europe)",
    "Flux : {}": "Stream: {}",
    "Flux figé 3 s": "Stream frozen 3 s",
    "Formule exacte": "Exact formula",
    "Formule publique (exacte)": "Public formula (exact)",
    "Fréquence instantanée qui monte ; la santé du micro affiche la dérive.": "Instantaneous frequency rising; mic health shows the drift.",
    "HDX (evolution G2 / G3 / G4)": "HDX (evolution G2 / G3 / G4)",
    "HiDyn plus (3000 / 5000)": "HiDyn plus (3000 / 5000)",
    "Implémentation": "Implementation",
    "Indicateurs calculés": "Computed indicators",
    "Injecte une panne dans le 🧪 SDR démo, en direct, pour voir comment l'appli la détecte (ligne « Flux » du Récepteur, alarmes, journal). Tout est marqué SIMULÉ. Rien ne touche un vrai SDR.":
        "Injects a fault into the 🧪 SDR demo, live, to see how the app detects it (Receiver “Stream” line, alarms, log). Everything is marked SIMULATED. Nothing touches a real SDR.",
    "L'entrée du SDR est trop forte : le convertisseur écrête.": "The SDR input is too strong: the converter clips.",
    "L'entrée écrête : « Flux » signale la saturation, le spectre se remplit de raies.": "The input clips: “Stream” reports saturation, the spectrum fills with spurs.",
    "L'émetteur dérive de 0 à 15 kHz pendant l'essai.": "The transmitter drifts from 0 to 15 kHz during the test.",
    "Labo SDR": "SDR lab",
    "Le SDR démo perd 20 % de ses échantillons : la ligne « Flux » du poste passe en orange (échantillons perdus).":
        "The SDR demo loses 20 % of its samples: the station's “Stream” line turns orange (lost samples).",
    "Le SDR ne répond plus : le poste s'arrête (« débranché ou occupé ? ») puis repart quand la panne cesse.":
        "The SDR stops answering: the station stops (“unplugged or busy?”) then restarts when the fault ends.",
    "Le SDR perd des paquets d'échantillons (USB trop chargé, PC qui ne suit pas).": "The SDR loses sample packets (USB overloaded, PC can't keep up).",
    "Le bruit monte de 20 dB : marges qui fondent, micros « faibles ».": "Noise rises by 20 dB: margins melt, mics “weak”.",
    "Le flux s'arrête 3 s : « Flux » signale une coupure, le moniteur grise ses mesures.": "The stream stops for 3 s: “Stream” reports a dropout, the monitor greys its readings.",
    "Le même son, six façons d'occuper l'air : à quoi chacune ressemble sur un spectre, et ce que l'appli en devine (« C'est quoi ce signal ? »).":
        "The same audio, six ways to occupy the air: what each looks like on a spectrum, and what the app guesses (“What is this signal?”).",
    "Le pilote (tonalité ultrasonore) s'arrête à mi-chemin.": "The pilot (ultrasonic tone) stops halfway.",
    "Le pilote n'est plus vu ; sur une fréquence suivie, l'appli lève l'alarme PILOTE.": "The pilot is no longer seen; on a watched frequency, the app raises the PILOT alarm.",
    "Le récepteur A du poste SDR passe sur ce compandeur, tout de suite : compare à l'oreille (A/B) en changeant de ligne.":
        "The SDR station's receiver A switches to this compander right away: compare by ear (A/B) by changing rows.",
    "Le signal arrive faible (8 dB au-dessus du bruit).": "The signal arrives weak (8 dB above the noise).",
    "Le son reçu par un SDR a pu passer par d'autres traitements (limiteur, filtres de l'émetteur) : sans référence connue, une différence ne peut pas être attribuée au seul compandeur.":
        "Audio received by an SDR may have gone through other processing (limiter, transmitter filters): without a known reference, a difference cannot be put down to the compander alone.",
    "Lectrosonics": "Lectrosonics",
    "Les compandeurs des marques ne sont pas publiés : les modèles « approchés » sont des reproductions au jugé, pas les vrais traitements. Une différence entre deux modèles dit comment ces MODÈLES se comportent, pas les vrais appareils.":
        "Brand companders are not published: “approximated” models are reproductions by judgement, not the real processing. A difference between two models tells how these MODELS behave, not the real devices.",
    "Les pannes ne se posent que sur le 🧪 SDR démo : allume-le (menu du mode), puis ▶ dans le Récepteur.":
        "Faults only apply to the 🧪 SDR demo: turn it on (mode menu), then ▶ in the Receiver.",
    "Limites": "Limits",
    "Limites de validité": "Limits of validity",
    "Live, aigus relevés": "Live, raised treble",
    "Lmax": "Lmax",
    "Manuel Wisycom (description des modes)": "Wisycom manual (description of the modes)",
    "Mesures": "Measurements",
    "Mesures faites sur les MODÈLES de l'appli (simulation), sauf la section « Observation réelle ».":
        "Measurements made on the app's MODELS (simulation), except the “Real observation” section.",
    "Micro HF (FM ±30 kHz)": "Wireless mic (FM ±30 kHz)",
    "Micro numérique (bloc 200 kHz)": "Digital mic (200 kHz block)",
    "Mode SR / LEX": "SR / LEX mode",
    "Modulation": "Modulation",
    "Modèle générique (pas d'une marque)": "Generic model (not a brand's)",
    "Modèles appliqués au son reçu :": "Models applied to the received audio:",
    "Modèles comparés": "Compared models",
    "Modèles du récepteur à comparer :": "Receiver models to compare:",
    "Montée": "Attack",
    "NXP / Philips (circuit)": "NXP / Philips (chip)",
    "Ne correspond à aucune marque.": "Matches no brand.",
    "Ni compandeur ni désaccentuation": "Neither compander nor de-emphasis",
    "Niveau : la sortie retrouve l'entrée ({} dB)": "Level: the output matches the input ({} dB)",
    "Niveau : la sortie s'écarte de l'entrée ({} dB)": "Level: the output departs from the input ({} dB)",
    "Niveau de sortie de chaque modèle (20 s)": "Output level of each model (20 s)",
    "Niveau entrée / sortie": "Level in / out",
    "Niveau sortie − entrée": "Level out − in",
    "Non validé par une mesure sur le vrai matériel": "Not validated by a measurement on the real hardware",
    "Norme de radiodiffusion FM (constante de temps publique)": "FM broadcast standard (public time constant)",
    "Observation réelle": "Real observation",
    "PANNE SIMULÉE": "SIMULATED FAULT",
    "Panne": "Fault",
    "Pas de compandeur.": "No compander.",
    "Pas de poste SDR en marche.": "No SDR station running.",
    "Pas le circuit dbx (propriétaire).": "Not the dbx circuit (proprietary).",
    "Pente": "Slope",
    "Pente (récepteur seul)": "Slope (receiver only)",
    "Pente : 2 = expanseur 2:1. Niveau : sortie − entrée. Erreur : ce qui reste quand on retire le gain (plus bas = plus fidèle).\nPompage : le niveau qui bouge sans raison. Montée / descente : temps pour se poser après un saut de 20 dB.":
        "Slope: 2 = 2:1 expander. Level: output − input. Error: what remains once the gain is removed (lower = more faithful).\nPumping: level moving for no reason. Attack / release: time to settle after a 20 dB jump.",
    "Pente mesurée entre −40 et 0 dBFS ; sous −40 dBFS, le genou (ENR) et les butées changent le comportement.":
        "Slope measured between −40 and 0 dBFS; below −40 dBFS, the knee (ENR) and limits change the behaviour.",
    "Phase de la chaîne (retard pur retiré)": "Chain phase (pure delay removed)",
    "Phase en direct (retard pur retiré)": "Live phase (pure delay removed)",
    "Pilote qui disparaît": "Pilot disappearing",
    "Pilote vu au début, perdu à la fin : alarme PILOTE en direct": "Pilot seen at the start, lost at the end: PILOT alarm live",
    "Pilote vu tout le long": "Pilot seen throughout",
    "Pilotes coupés": "Pilots cut",
    "Plage": "Range",
    "Pompage": "Pumping",
    "Pompage : le niveau de sortie suit mal l'entrée (écart ± {} dB)": "Pumping: the output level follows the input poorly (± {} dB)",
    "Principe général d'un compandeur": "General principle of a compander",
    "Principe public du détecteur efficace": "Public principle of the RMS detector",
    "Qualité du flux du SDR : échantillons perdus (USB ou PC qui ne suit pas), coupures,\nsaturation de l'entrée, reconnexions. Orange / rouge = ce que tu entends et vois n'est\npas complet.":
        "SDR stream quality: lost samples (USB or PC can't keep up), dropouts,\ninput saturation, reconnections. Orange / red = what you hear and see is\nnot complete.",
    "RF Compander Lab — rapport comparatif": "RF Compander Lab — comparison report",
    "Rapport porteuse / bruit dans le canal (C/N).": "Carrier-to-noise ratio in the channel (C/N).",
    "Retard": "Delay",
    "Retard de la chaîne : {} ms": "Chain delay: {} ms",
    "Rien à signaler : niveau de sortie ≈ niveau d'entrée si les compandeurs sont les mêmes.": "Nothing to report: output level ≈ input level if the companders match.",
    "Réduction de bruit, genou, détecteur sans les aigus": "Noise reduction, knee, detector without the treble",
    "Réf. {}": "Ref. {}",
    "Réf. {} : autre fenêtre": "Ref. {}: other window",
    "Réglages du modèle": "Model settings",
    "Rémanence : les derniers spectres restent visibles et s'effacent doucement ;\nce qui revient souvent brille (signal intermittent, saut de fréquence).":
        "Persistence: recent spectra stay visible and fade slowly;\nwhat comes back often glows (intermittent signal, frequency hopping).",
    "Réponse en fréquence (EQ) de la chaîne": "Chain frequency response (EQ)",
    "SA572 / NE570": "SA572 / NE570",
    "SDR débranché": "SDR unplugged",
    "SDR démo : débranché (panne simulée)": "SDR demo: unplugged (simulated fault)",
    "Saturation (entrée trop forte)": "Saturation (input too strong)",
    "Saturation : {} % des échantillons à pleine échelle": "Saturation: {} % of samples at full scale",
    "Saut de 20 dB rendu": "20 dB jump rendered",
    "Saut de niveau −30 → −10 → −30 dBFS (émetteur + récepteur)": "Level jump −30 → −10 → −30 dBFS (transmitter + receiver)",
    "Sert de référence.": "Serves as reference.",
    "Sifflements / craquements, fréquence instantanée qui saute ; le spectre montre la 2ᵉ porteuse.":
        "Whistles / crackles, instantaneous frequency jumping; the spectrum shows the 2nd carrier.",
    "Signal de test : escalier de niveaux (mesurer un émetteur)": "Test signal: level staircase (measure a transmitter)",
    "Signal faible (bruit)": "Weak signal (noise)",
    "Son reçu (avant expanseur) : niveau": "Received audio (before expander): level",
    "Souffle, crépitements ; le compandeur du récepteur « pompe » le bruit.": "Hiss, crackles; the receiver compander “pumps” the noise.",
    "Source : {} · A = {} MHz · écouté avec {}": "Source: {} · A = {} MHz · heard with {}",
    "Spectre qui s'élargit (raies parasites), constellation carrée ; en direct : indicateur « saturation ».":
        "Spectrum widening (spurs), square constellation; live: “saturation” indicator.",
    "TNT (bloc 7,6 MHz)": "DTT (7.6 MHz block)",
    "Talkie (FM ±5 kHz)": "Walkie-talkie (FM ±5 kHz)",
    "Technologie": "Technology",
    "Temps de montée / descente : à 1 dB près du niveau posé, après un saut de 20 dB à 1 kHz.":
        "Attack / release time: to within 1 dB of the settled level, after a 20 dB jump at 1 kHz.",
    "Temps de montée / descente dépendent des condensateurs du fabricant du micro.": "Attack / release times depend on the mic maker's capacitors.",
    "Tous les pilotes s'arrêtent : alarme PILOTE sur les micros dont le pilote est appris.": "All pilots stop: PILOT alarm on mics whose pilot is learned.",
    "Traitement propriétaire autorisé": "Authorised proprietary processing",
    "Un autre émetteur à 70 kHz entre dans le canal.": "Another transmitter 70 kHz away enters the channel.",
    "Un banc de mesure : les mêmes signaux et les mêmes mesures pour tous les modèles. Chaque résultat dit d'où il vient : 🧪 simulé, 📡 observé (SDR réel) ou 🧮 calculé.":
        "A test bench: the same signals and the same measurements for all models. Each result says where it comes from: 🧪 simulated, 📡 observed (real SDR) or 🧮 computed.",
    "Un brouilleur se pose sur le 1er micro : alarme CONFLIT / son qui grésille.": "An interferer lands on the 1st mic: CONFLICT alarm / crackling audio.",
    "Voix, pré-accentuation réduite": "Voice, reduced pre-emphasis",
    "après le compresseur": "after the compressor",
    "dBm calibrés": "Calibrated dBm",
    "degrés": "degrees",
    "deviné : {}": "guessed: {}",
    "entrée": "input",
    "entrée dBFS": "input dBFS",
    "escalier de sinus 1 kHz (−60 → 0 dBFS, 0,4 s par marche) ; saut −30 → −10 dBFS ; bruit rose à −20 dBFS (réponse et phase, retard retiré) ; passage de la source":
        "1 kHz sine staircase (−60 → 0 dBFS, 0.4 s per step); −30 → −10 dBFS jump; pink noise at −20 dBFS (response and phase, delay removed); source pass",
    "kHz autour de la porteuse": "kHz around the carrier",
    "montée": "attack",
    "nouvel essai dans {} s": "retrying in {} s",
    "pas de case « AM » dans la détection": "no “AM” class in the detection",
    "plus gros écart {} dB à {} MHz": "largest difference {} dB at {} MHz",
    "saturation {} %": "saturation {} %",
    "son reçu": "received audio",
    "sortie dBFS": "output dBFS",
    "version des modèles": "model version",
    "{} % d'échantillons perdus": "{} % samples lost",
    "{} contre {} : niveau {} dB, pompage {} dB, montée {} ms": "{} versus {}: level {} dB, pumping {} dB, attack {} ms",
    "{} coupure(s) du flux": "{} stream dropout(s)",
    "{} reconnexion(s)": "{} reconnection(s)",
    "{} · pente {} → taux de compression ≈ {}:1 · linéarité R² {}": "{} · slope {} → compression ratio ≈ {}:1 · linearity R² {}",
    "{} · {} modèle(s) · mêmes signaux et mêmes mesures pour tous. Les modèles « approchés » ne sont PAS les vrais traitements des marques.":
        "{} · {} model(s) · same signals and same measurements for all. “Approximated” models are NOT the brands' real processing.",
    "Écart au son reçu": "Difference to received audio",
    "Écart entre maintenant et la référence, à la fréquence de A et au plus fort changement.": "Difference between now and the reference, at A's frequency and at the largest change.",
    "Échantillons perdus : {}": "Lost samples: {}",
    "Écoute / IQ": "Listening / IQ",
    "Émetteur": "Transmitter",
    "Émetteur (compresseur)": "Transmitter (compressor)",
    "Émetteur mesuré avec l'escalier : pente {} (taux ≈ {}:1), linéarité R² = {}.": "Transmitter measured with the staircase: slope {} (ratio ≈ {}:1), linearity R² = {}.",
    "Émetteur qui dérive": "Drifting transmitter",
    "Émission": "Transmit",
    "⏳ Calcul…": "⏳ Computing…",
    "① Chaîne complète": "① Full chain",
    "② Comparer les compandeurs": "② Compare companders",
    "③ En direct (SDR)": "③ Live (SDR)",
    "④ Modulations": "④ Modulations",
    "⑤ Pannes simulées": "⑤ Simulated faults",
    "■ Arrêter la panne": "■ Stop the fault",
    "▶ Calculer": "▶ Compute",
    "▶ Comparer": "▶ Compare",
    "▶ Comparer les modulations": "▶ Compare modulations",
    "⚠ Calcul impossible : {}": "⚠ Computation failed: {}",
    "⚠ Rapport impossible : {}": "⚠ Report failed: {}",
    "✔ Flux propre (aucune perte, aucune saturation)": "✔ Clean stream (no loss, no saturation)",
    "🎧 A écoute maintenant avec : {}": "🎧 A now listens with: {}",
    "🎧 Écouter avec le modèle choisi": "🎧 Listen with the chosen model",
    "🎵 Ouvrir le générateur audio": "🎵 Open the audio generator",
    "📄 Rapport : {}": "📄 Report: {}",
    "📄 Rapport comparatif": "📄 Comparison report",
    "📋 SDR pris en charge": "📋 Supported SDRs",
    "📋 SDR pris en charge (tableau)…": "📋 Supported SDRs (table)…",
    "📋 Tous les SDR": "📋 All SDRs",
    "📌 Référence": "📌 Reference",
    "📏 Mesurer maintenant": "📏 Measure now",
    "📏 Mesurer mon vrai émetteur": "📏 Measure my real transmitter",
    "📡 observé (SDR réel)": "📡 observed (real SDR)",
    "🔊 Entrée": "🔊 Input",
    "🔊 Sortie": "🔊 Output",
    "🔊 Écouter le modèle choisi": "🔊 Listen to the chosen model",
    "🧪 Labo SDR": "🧪 SDR lab",
    "🧪 Labo SDR (RF Compander Lab)…": "🧪 SDR lab (RF Compander Lab)…",
    "🧪 Labo SDR — RF Compander Lab": "🧪 SDR lab — RF Compander Lab",
    "🧪 Panne en cours : {} · encore {} s": "🧪 Fault running: {} · {} s left",
    "🧪 simulé": "🧪 simulated",
    "🧮 calculé (formule)": "🧮 computed (formula)",
})
TEMPLATES.update({
    "Pas assez de son : il faut au moins une période complète de l'escalier ({} s), mieux deux.":
        "Not enough audio: at least one full period of the staircase is needed ({} s), two is better.",
})
SAME_TEMPLATES += [
    "<tr><th>{}</th><td>{} s</td></tr>", "<div class='warn'>{}</div>", "<tr><th>{}</th><td>{}</td></tr>",
    "<h2>{}</h2><table><tr><th>{}</th><th>{}</th><th>{}</th><th>{}</th><th>{}</th><th>{}</th><th>{}</th><th>{}</th><th>{}</th><th>{}</th></tr>",
    "{} MS/s", "compander_lab_{}.html", "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>",
    "<tr><th>{}</th><td>{} µs</td></tr>", "color: {}; font-weight: 600;", "\n−20 dB : {} kHz",
    "<h2>{}</h2><table><tr><th>{}</th><th>{}</th><th>{}</th><th>{}</th><th>{}</th><th>{}</th><th>{}</th></tr>",
    "<h2>{}</h2><table>", "{} / {} dBFS", "{} / {} dBFS ({} dB)",
    "<tr><td>{}</td><td>{}</td><td>{} dB</td><td>{} dB</td><td>± {} dB</td><td>{} ms</td><td>{} ms</td><td>{} dB</td><td>{} dB</td><td>{} ms</td></tr>",
    "<span style='color:#8e8e93'>{}</span> : {}", "<tr><th>{}</th><td>{}</td></tr></table>", " · {} {} dB", "± {} dB",
    "<p>{} · <span class='prov'>{}</span> · {} {}</p>", "<ul>{}</ul>", "<h2>{} <span class='prov'>{}</span></h2>",
    "<b>{}</b><br>", "<li style='color:{}'>{}</li>",
]
EXACT.update({                                      # 8.2 : labo SDR en panneaux
    "Le chapitre du manuel sur le labo SDR.": "The manual chapter about the SDR lab.",
    "🧪 ① Chaîne complète": "🧪 ① Full chain",
    "🧪 ② Compandeurs": "🧪 ② Companders",
    "🧪 ③ En direct (son reçu)": "🧪 ③ Live (received sound)",
    "🧪 ④ Modulations": "🧪 ④ Modulations",
    "🧪 ⑤ Pannes simulées": "🧪 ⑤ Simulated faults",
})
EXACT.update({                                      # 8.2 : affichage Labo
    "La fenêtre ne montre plus que le labo, ses 5 panneaux en grille (re-clic : retour). Chaque panneau se déplace, se sort en vraie fenêtre ou part sur un autre écran.":
        "The window shows only the lab, its 5 panels in a grid (click again: back). Each panel can be moved, pulled out as a real window or sent to another screen.",
    "La fenêtre ne montre plus que le labo, ses 5 panneaux en grille.": "The window shows only the lab, its 5 panels in a grid.",
    "↩ Quitter l'affichage Labo": "↩ Leave the Lab view",
    "⛶ Affichage Labo": "⛶ Lab view",
    "⛶ Affichage Labo (tout l'écran)": "⛶ Lab view (whole screen)",
    "🧪 Affichage Labo : bouge les panneaux comme tu veux ; « ↩ Quitter l'affichage Labo » (menu du mode ou panneau Chaîne) pour revenir.":
        "🧪 Lab view: move the panels as you like; “↩ Leave the Lab view” (mode menu or Chain panel) to go back.",
    "🧪 Labo sur l'autre écran · le reste ici": "🧪 Lab on the other screen · the rest here",
})
EXACT.update({                                      # 8.2 : poste SDR — diagnostic, historique, sessions, scénarios
    "/ : rien du son, seulement des niveaux et des événements (quelques Ko par heure).":
        "/: no audio, only levels and events (a few KB per hour).",
    "À chaque ▶ du poste, deux fichiers CSV dans": "At each ▶ of the station, two CSV files in",
    "A (MHz)": "A (MHz)",
    "Allume le 🧪 SDR démo et ▶ le poste pour voir aussi l'effet en direct.": "Turn on the 🧪 SDR demo and ▶ the station to see the effect live too.",
    "Aucun événement": "No event",
    "Capacités": "Capabilities",
    "Ce qui s'est passé sur ce poste SDR, le plus récent en haut. Une ligne n'est pas forcément une panne :\nà recouper avec ce que tu entendais.":
        "What happened on this SDR station, newest at the top. A line is not necessarily a fault:\ncross-check with what you were hearing.",
    "Chaque graphe montre une étape : les numéros renvoient aux titres des graphes.": "Each graph shows a step: the numbers refer to the graph titles.",
    "Charge du poste": "Station load",
    "Choisis un scénario : le labo le joue, tu regardes ce qui change.": "Choose a scenario: the lab plays it, you watch what changes.",
    "Constellation carrée, raies parasites dans le spectre ; en direct, « saturation » dans Flux.": "Square constellation, spurs in the spectrum; live, “saturation” in Stream.",
    "Constellation qui s'épaissit, fréquence instantanée pleine de pics (clics FM), souffle à l'écoute ; en direct, marges qui fondent.":
        "Constellation thickening, instantaneous frequency full of spikes (FM clicks), hiss when listening; live, margins melting.",
    "Coupure du flux": "Stream dropout",
    "D'où viennent ces données (SDR réel ou simulé) et la qualité du flux en ce moment.": "Where this data comes from (real or simulated SDR) and the stream quality right now.",
    "Dernière communication": "Last communication",
    "Dernières erreurs de l'outil": "Last tool errors",
    "Deux compandeurs 2:1 proches mais pas identiques : le récepteur « corrige » mal les attaques.": "Two close but not identical 2:1 companders: the receiver “corrects” the attacks badly.",
    "Données SIMULÉES (SDR démo) : rien de tout ça n'a été mesuré sur un vrai récepteur.": "SIMULATED data (SDR demo): none of this was measured on a real receiver.",
    "Débit reçu": "Received rate",
    "Débit réglé": "Set rate",
    "Débit traité": "Processed rate",
    "En direct : le niveau RF reste bon mais le son disparaît ; après 3 s, l'historique du poste note « Porteuse sans son ».":
        "Live: the RF level stays good but the audio disappears; after 3 s, the station history notes “Carrier without audio”.",
    "Enregistre l'historique des événements en CSV (tableur).": "Saves the event history as CSV (spreadsheet).",
    "Enregistrer chaque session (CSV : mesures toutes les 2 s + événements)": "Record each session (CSV: readings every 2 s + events)",
    "Genre": "Kind",
    "Historique du poste SDR": "SDR station history",
    "Horodatage incohérent": "Inconsistent timestamp",
    "Horodatages incohérents": "Inconsistent timestamps",
    "I et Q dans le temps": "I and Q over time",
    "L'heure des données saute en arrière de temps en temps : « Flux » compte les horodatages incohérents (sur un vrai PC : horloge recalée, mise en veille).":
        "The data time jumps back now and then: “Stream” counts the inconsistent timestamps (on a real PC: clock reset, sleep).",
    "L'émetteur a compressé (moitié de la dynamique en dB), personne ne ré-étend : son plat, souffle remonté.":
        "The transmitter compressed (half the dynamics in dB), nobody expands again: flat sound, raised hiss.",
    "Le PC ou le câble ne suit pas le débit du SDR : des paquets d'échantillons manquent.": "The PC or the cable can't keep up with the SDR rate: sample packets are missing.",
    "Le convertisseur du SDR écrête : baisse le gain ou mets un atténuateur.": "The SDR converter clips: lower the gain or add an attenuator.",
    "Le son qui module les micros démo disparaît (fichier introuvable) : porteuse là, mais plus rien à entendre ; le poste le signale (« porteuse sans son ») et l'historique le note.":
        "The audio modulating the demo mics disappears (file not found): carrier there, but nothing to hear; the station reports it (“carrier without audio”) and the history notes it.",
    "Le son revient": "Audio back",
    "Le trajet du signal :  🎵 son  →  compresseur (émetteur)  →  modulation FM = I et Q (3, 4)  →  l'air : bruit, panne (5)  →  démodulation (6)  →  expanseur (récepteur)  →  🔊 son (1, 2, 7)":
        "The signal path:  🎵 audio  →  compressor (transmitter)  →  FM modulation = I and Q (3, 4)  →  the air: noise, fault (5)  →  demodulation (6)  →  expander (receiver)  →  🔊 audio (1, 2, 7)",
    "Les sessions SDR enregistrées (un dossier par jour).": "The recorded SDR sessions (one folder per day).",
    "Mémoire (toute l'appli)": "Memory (whole app)",
    "Même compandeur à l'émission et à la réception, signal fort : la chaîne rend le son tel quel.": "Same compander at transmit and receive, strong signal: the chain renders the audio as is.",
    "Niveau 2 : la sortie (orange) ne suit plus l'entrée, les silences remontent ; le labo dit « dynamique faussée ».":
        "Graph 2: the output (orange) no longer follows the input, silences rise; the lab says “wrong dynamics”.",
    "Niveau A": "A level",
    "Panne posée dans le SDR démo en direct ({} s).": "Fault placed in the live SDR demo ({} s).",
    "Panne simulée": "Simulated fault",
    "Pas de session en cours (poste arrêté, ou enregistrement coupé).": "No session running (station stopped, or recording off).",
    "Peu de différence de niveau moyen, mais des transitoires et un pompage différents : écoute l'entrée puis la sortie.":
        "Little difference in average level, but different transients and pumping: listen to the input then the output.",
    "Plus de pertes": "No more losses",
    "Porteuse sans son": "Carrier without audio",
    "Poste arrêté": "Station stopped",
    "Poste démarré": "Station started",
    "Pourquoi :": "Why:",
    "Problèmes seulement": "Problems only",
    "Processeur (toute l'appli)": "CPU (whole app)",
    "Près du seuil FM, le bruit fait tourner la phase d'un coup : ce sont les « clics » typiques d'un micro HF loin des antennes.":
        "Near the FM threshold, noise suddenly spins the phase: these are the typical “clicks” of a wireless mic far from the antennas.",
    "Rapport de la session : courbes (niveau de A, pertes, charge) et événements, en HTML ou PDF.": "Session report: curves (A level, losses, load) and events, as HTML or PDF.",
    "Rapport de la session SDR": "SDR session report",
    "Reconnexion": "Reconnection",
    "Reconnexions": "Reconnections",
    "Réglage de A": "A tuning",
    "Résumé": "Summary",
    "SDR FLUX": "SDR STREAM",
    "SDR démo : appareil simulé par l'appli, aucune mesure réelle.": "SDR demo: device simulated by the app, no real measurement.",
    "SDR perdu": "SDR lost",
    "SDR revenu": "SDR back",
    "Saturation de l'entrée": "Input saturation",
    "Saturation finie": "Saturation over",
    "Session SDR": "SDR session",
    "Session du poste SDR": "SDR station session",
    "Session en cours : {}": "Current session: {}",
    "Son en attente": "Audio waiting",
    "Sortie au niveau de l'entrée, constellation en cercle propre, fréquence instantanée qui suit le son. Garde ces images en tête : c'est la référence.":
        "Output at the input level, clean circular constellation, instantaneous frequency following the audio. Keep these images in mind: this is the reference.",
    "Source audio indisponible": "Audio source unavailable",
    "Spectre : une 2ᵉ porteuse à +70 kHz ; constellation déformée ; en direct, alarme sur le 1er micro démo.": "Spectrum: a 2nd carrier at +70 kHz; distorted constellation; live, alarm on the 1st demo mic.",
    "Spectre calculé sur": "Spectrum computed on",
    "Temps par morceau de 50 ms": "Time per 50 ms chunk",
    "Tout": "All",
    "Tout l'historique, ou seulement ce qui demande de l'attention (orange / rouge).": "The whole history, or only what needs attention (orange / red).",
    "Trous / clics dans le son ; en direct, la ligne « Flux » passe à l'orange et l'historique du poste note « Échantillons perdus ».":
        "Gaps / clicks in the audio; live, the “Stream” line turns orange and the station history notes “Lost samples”.",
    "Un scénario règle la chaîne complète (et pose une panne dans le SDR démo s'il est allumé), puis dit quoi regarder et pourquoi.":
        "A scenario sets the full chain (and places a fault in the SDR demo if it is on), then says what to look at and why.",
    "Un émetteur peut émettre sans moduler (mute, micro débranché du pack) : la RF seule ne le voit pas.": "A transmitter can transmit without modulating (mute, mic unplugged from the pack): RF alone doesn't see it.",
    "Un émetteur trop proche entre dans le filtre du récepteur : il s'ajoute au micro.": "A transmitter too close gets into the receiver filter: it adds to the mic.",
    "Vide l'historique affiché (la session enregistrée sur le disque reste).": "Clears the displayed history (the session recorded on disk stays).",
    "après {} reconnexion(s)": "after {} reconnection(s)",
    "charge (%)": "load (%)",
    "d'un cœur": "of one core",
    "dans la variation normale (± {} dB)": "within normal variation (± {} dB)",
    "dont calcul": "of which computing",
    "détail": "detail",
    "essai n° {}": "attempt {}",
    "il y a {} s": "{} s ago",
    "ms (bleu = I, violet = Q)": "ms (blue = I, purple = Q)",
    "niveau A (dBFS)": "A level (dBFS)",
    "pertes (%)": "losses (%)",
    "poste arrêté": "station stopped",
    "reconnexion en cours": "reconnecting",
    "saturation (%)": "saturation (%)",
    "simulé": "simulated",
    "spectre {} · démod {} · reste {} ms": "spectrum {} · demod {} · other {} ms",
    "{} horodatage(s) incohérent(s)": "{} inconsistent timestamp(s)",
    "{} échantillons invalides": "{} invalid samples",
    "« Pertes » = échantillons que le SDR n'a pas livrés (USB, PC qui ne suit pas). « Saturation » = échantillons à pleine échelle (entrée trop forte). Un événement n'est pas forcément une panne : à recouper avec ce que tu entendais.":
        "“Losses” = samples the SDR didn't deliver (USB, PC can't keep up). “Saturation” = samples at full scale (input too strong). An event is not necessarily a fault: cross-check with what you were hearing.",
    "À regarder :": "Look at:",
    "Écart entre maintenant et la référence, à la fréquence de A et au plus fort changement.\n« Notable » seulement s'il dépasse la variation normale du spectre (6 dB ou 3 écarts-types) :\nune différence n'est pas forcément une anomalie.":
        "Difference between now and the reference, at A's frequency and at the largest change.\n“Notable” only if it exceeds the normal variation of the spectrum (6 dB or 3 standard deviations):\na difference is not necessarily an anomaly.",
    "Échantillons invalides": "Invalid samples",
    "Échantillons reçus": "Samples received",
    "① Tout va bien (référence)": "① All is well (reference)",
    "② Compandeur oublié au récepteur": "② Compander forgotten at the receiver",
    "③ Mauvais compandeur (HDX contre Shure)": "③ Wrong compander (HDX versus Shure)",
    "④ Micro loin (signal faible)": "④ Mic far away (weak signal)",
    "⑤ Brouilleur juste à côté": "⑤ Interferer right next to it",
    "⑥ USB qui sature (blocs perdus)": "⑥ USB overloaded (lost blocks)",
    "⑦ Entrée trop forte (saturation)": "⑦ Input too strong (saturation)",
    "⑧ Pack en mute (porteuse sans son)": "⑧ Pack on mute (carrier without audio)",
    "▶ Lancer le scénario": "▶ Run the scenario",
    "⚠ écart notable {} dB à {} MHz": "⚠ notable difference {} dB at {} MHz",
    "🎬 Scénarios guidés": "🎬 Guided scenarios",
    "💾 CSV…": "💾 CSV…",
    "📁 Ouvrir le dossier des sessions": "📁 Open the sessions folder",
    "📄 Rapport…": "📄 Report…",
    "📡 SDR · Diagnostic": "📡 SDR · Diagnostics",
})
EXACT.update({k: k for k in ("PageFaultCount", "PagefileUsage", "PeakPagefileUsage", "PeakWorkingSetSize",
                             "QuotaNonPagedPoolUsage", "QuotaPagedPoolUsage", "QuotaPeakNonPagedPoolUsage",
                             "QuotaPeakPagedPoolUsage", "WorkingSetSize", "SdrDiagPanel")})
SAME_TEMPLATES += ["<p><span class='prov'>{}</span> · {} · {} → {}</p>", "<tr class='{}'>", "sdr{}_{}", "session_sdr_{}.html",
                   "<br><i>{}</i>", "<li>{} : {}</li>", "{} MS/s ({} %)", "<b>{}</b><br>{} {}<br>{} {}",
                   "<h2>{}</h2><table><tr>", "<tr><td style='color:#8e8e93;padding-right:10px'>{}</td><td>{}</td></tr>",
                   "evenements_{}.csv"]
EXACT.update({                                      # 8.2 : titres courts des graphes du labo
    "6. Fréquence instantanée": "6. Instantaneous frequency",
    "Courbe de transfert du récepteur, MESURÉE avec un escalier de sinus ; pointillés = formule.":
        "Receiver transfer curve, MEASURED with a sine staircase; dotted = formula.",
    "EQ de la chaîne": "Chain EQ", "EQ en direct": "Live EQ", "Niveau de chaque modèle": "Level of each model",
    "Phase (retard retiré)": "Phase (delay removed)", "Phase de la chaîne, retard pur retiré.": "Chain phase, pure delay removed.",
    "Phase en direct": "Live phase",
    "Réponse en fréquence (EQ) de la chaîne émetteur + récepteur (bruit rose à −20 dBFS).":
        "Frequency response (EQ) of the transmitter + receiver chain (pink noise at −20 dBFS).",
    "Saut de niveau −30 → −10 → −30 dBFS à travers émetteur + récepteur : montée, descente, dépassement.":
        "Level jump −30 → −10 → −30 dBFS through transmitter + receiver: attack, release, overshoot.",
    "Saut −30 → −10 → −30 dBFS": "Jump −30 → −10 → −30 dBFS", "Son reçu (avant expanseur)": "Received audio (before expander)",
    "Transfert du récepteur": "Receiver transfer",
})
EXACT.update({                                      # 8.2 : affichages du labo, graphes détachables / masquables
    "Ce graphe est dans sa propre fenêtre. Clic : le remettre ici.": "This graph is in its own window. Click: put it back here.",
    "Envoie cette fenêtre sur l'écran suivant.": "Sends this window to the next screen.",
    "Graphe masqué : clic droit sur un autre graphe › « ↺ Remettre tous les graphes ».": "Graph hidden: right-click another graph › “↺ Restore all graphs”.",
    "La fenêtre ne montre plus que le labo : rangé en onglets, tout en grille, ou sur 2 écrans. Clic droit sur un graphe : le détacher en fenêtre ou le masquer.":
        "The window shows only the lab: tidy in tabs, all in a grid, or on 2 screens. Right-click a graph: pull it out as a window or hide it.",
    "La fenêtre ne montre plus que le labo : rangé, en grille ou sur 2 écrans.": "The window shows only the lab: tidy, in a grid or on 2 screens.",
    "Remet ce graphe dans son panneau du labo.": "Puts this graph back in its lab panel.",
    "Un seul écran : déplace la fenêtre où tu veux.": "Only one screen: move the window wherever you like.",
    "Un seul écran : le labo s'affiche en grille.": "Only one screen: the lab is shown in a grid.",
    "↺ Remettre tous les graphes": "↺ Restore all graphs",
    "▤ Rangé : un panneau à la fois (onglets)": "▤ Tidy: one panel at a time (tabs)",
    "▦ Tout à l'écran (grille)": "▦ Everything on screen (grid)",
    "✕ Masquer ce graphe": "✕ Hide this graph",
    "⧉ Détacher ce graphe (fenêtre)": "⧉ Pull this graph out (window)",
    "⧉ graphe détaché — cliquer pour le raccrocher": "⧉ graph pulled out — click to put it back",
    "🖥🖥 Sur 2 écrans (chaîne et direct ici, le reste sur l'autre)": "🖥🖥 On 2 screens (chain and live here, the rest on the other)",
    "🧪 Labo · {}": "🧪 Lab · {}",
})
EXACT.update({                                      # 8.2 : Full Lab v2 (aide par graphe, focus, sessions, sources réelles, quiz)
    "A est au bord de la fenêtre du SDR : recentre-le.": "A is at the edge of the SDR window: recentre it.",
    "Afficher :": "Show:",
    "Capture 1 s d'IQ du poste SDR autour du récepteur A et montre la même chaîne sur ce VRAI signal (sans le son d'origine : pas d'« erreur » mesurable).":
        "Captures 1 s of IQ from the SDR station around receiver A and shows the same chain on this REAL signal (without the original audio: no “error” can be measured).",
    "Ce que montre ce graphe : {}": "What this graph shows: {}",
    "Ces deux sessions ne sont pas du même genre : rien à comparer.": "These two sessions are not of the same kind: nothing to compare.",
    "Chaque comparaison et chaque mesure à l'escalier est gardée ici (conditions + résultats chiffrés). Choisis-en deux du même genre pour voir ce qui a changé.":
        "Every comparison and every staircase measurement is kept here (conditions + figures). Pick two of the same kind to see what changed.",
    "Chaque échantillon du canal comme un point (I, Q), normalisé.": "Each sample of the channel as an (I, Q) point, normalised.",
    "Chaîne complète": "Full chain",
    "Choisis exactement 2 sessions du même genre.": "Pick exactly 2 sessions of the same kind.",
    "Choisis un nom sous chaque spectre, puis ✔ Vérifier.": "Pick a name under each spectrum, then ✔ Check.",
    "Comment la chaîne réagit à un saut brusque de 20 dB, à la montée puis à la descente.":
        "How the chain reacts to a sudden 20 dB jump, going up then going down.",
    "Compandeurs sur un son reçu": "Companders on received audio",
    "Comparaison de compandeurs": "Compander comparison",
    "Comparaisons et mesures gardées : les retrouver, en comparer deux, les exporter.":
        "Saved comparisons and measurements: find them, compare two, export them.",
    "D'où viennent les résultats de ce panneau : 🧪 simulé (signal fabriqué par l'appli), 📡 observé (reçu par un vrai SDR) ou 🧮 calculé (formule). Un résultat simulé n'est jamais une mesure.":
        "Where this panel's results come from: 🧪 simulated (signal made by the app), 📡 observed (received by a real SDR) or 🧮 calculated (formula). A simulated result is never a measurement.",
    "Des filtres (passe-bas, désaccentuation) : la phase tourne là où l'EQ bouge.": "Filters (low-pass, de-emphasis): the phase turns where the EQ moves.",
    "Dynamique": "Dynamic range",
    "Déviation crête ≈ ± {} kHz, dérive {} kHz": "Peak deviation ≈ ± {} kHz, drift {} kHz",
    "Efface les sessions choisies.": "Deletes the selected sessions.",
    "En cours": "Running",
    "Enregistrement IQ": "IQ recording",
    "Escalier non reconnu.": "Staircase not recognised.",
    "FM propre = un cercle fin ; bruit = cercle épais ; saturation = coins carrés ; brouilleur = cercle déformé.":
        "Clean FM = thin circle; noise = thick circle; clipping = square corners; interferer = distorted circle.",
    "Focus : double-clic sur le graphe (ou clic droit) pour revoir les autres.": "Focus: double-click the graph (or right-click) to see the others again.",
    "Garde les 4 dernières secondes du son reçu, les passe dans chaque modèle coché et ouvre la comparaison détaillée (marquée 📡 observé avec un vrai SDR).":
        "Keeps the last 4 seconds of received audio, runs them through each ticked model and opens the detailed comparison (marked 📡 observed with a real SDR).",
    "Interrompu": "Interrupted",
    "Invalide": "Invalid",
    "L'écart de fréquence à chaque instant : c'est exactement ce que le démodulateur FM transforme en son.":
        "The frequency offset at each instant: exactly what the FM demodulator turns into audio.",
    "La compression de l'émetteur (courbe verte plus « plate »), le travail de l'expanseur, le pompage.":
        "The transmitter's compression (flatter green curve), the expander's work, pumping.",
    "La couleur que chaque modèle donne au son reçu.": "The colour each model gives the received audio.",
    "La déviation (le volume) : un cercle ne dit pas à quelle vitesse il est parcouru.": "The deviation (the volume): a circle doesn't tell how fast it is travelled.",
    "La déviation (± kHz), une dérive (courbe qui monte), les clics FM (pics brefs) d'un signal faible.":
        "The deviation (± kHz), a drift (rising curve), FM clicks (short spikes) of a weak signal.",
    "La forme d'onde du son, avant l'émetteur (bleu) et après le récepteur (orange), alignées.":
        "The audio waveform, before the transmitter (blue) and after the receiver (orange), aligned.",
    "La largeur occupée, la forme du dessus (plat = numérique, pointu = porteuse), ce que l'appli en devine.":
        "The occupied width, the shape of the top (flat = digital, peaked = carrier), what the app guesses.",
    "La largeur occupée, un autre signal dans ou près du canal, le niveau de bruit.": "The occupied width, another signal in or near the channel, the noise level.",
    "La même chaîne sur un enregistrement IQ SigMF (⏺ du temps réel, dossier d'incident).":
        "The same chain on a SigMF IQ recording (⏺ from real-time, incident folder).",
    "La puissance en fonction de la fréquence autour de la porteuse (moyenne et max).": "Power versus frequency around the carrier (average and max).",
    "La qualité d'un compandeur de marque : c'est un MODÈLE approché.": "The quality of a brand's compander: this is an approximate MODEL.",
    "La qualité du son ; deux appareils d'une même famille se ressemblent beaucoup ici.": "Audio quality; two devices of the same family look very alike here.",
    "La qualité du son à elle seule.": "Audio quality on its own.",
    "La qualité perçue : deux formes un peu différentes peuvent sonner pareil (la phase change la forme, pas le son).":
        "Perceived quality: two slightly different shapes can sound the same (phase changes the shape, not the sound).",
    "La réponse en fréquence de la chaîne émetteur + récepteur (bruit rose).": "The frequency response of the transmitter + receiver chain (pink noise).",
    "La sensation à l'oreille, qui dépend du programme.": "How it feels to the ear, which depends on the programme.",
    "Le comportement en musique réelle (dépend aussi des temps de montée / descente).": "Behaviour with real music (also depends on attack / release times).",
    "Le contenu audio : il est dans la vitesse de rotation, pas dans la forme de I ou de Q seuls.":
        "The audio content: it is in the rotation speed, not in the shape of I or Q alone.",
    "Le décalage de phase de la chaîne selon la fréquence, une fois le retard pur retiré.": "The chain's phase shift versus frequency, once the pure delay is removed.",
    "Le niveau (dBFS, fenêtres de 10 ms) de l'entrée, du son compressé par l'émetteur et de la sortie.":
        "The level (dBFS, 10 ms windows) of the input, of the audio compressed by the transmitter and of the output.",
    "Le niveau RF : un signal fort et un faible peuvent avoir la même fréquence instantanée.": "The RF level: a strong and a weak signal can have the same instantaneous frequency.",
    "Le niveau au micro : l'émetteur a déjà compressé.": "The level at the mic: the transmitter has already compressed.",
    "Le niveau de sortie de chaque modèle appliqué au son reçu, dans le temps.": "The output level of each model applied to the received audio, over time.",
    "Le niveau du son démodulé tel qu'il arrive de l'émetteur, avant tout expanseur.": "The level of the demodulated audio as it arrives from the transmitter, before any expander.",
    "Le son ni le compandeur ; un spectre « propre » ne garantit pas un son propre.": "The audio or the compander; a “clean” spectrum doesn't guarantee clean audio.",
    "Le spectre d'une façon d'émettre (FM, AM, numérique, TNT…) avec le même son, centré sur la porteuse.":
        "The spectrum of one way of transmitting (FM, AM, digital, DTT…) with the same audio, centred on the carrier.",
    "Le taux d'expansion (pente 2 = 2:1), le genou (ENR), les butées.": "The expansion ratio (slope 2 = 2:1), the knee (ENR), the limits.",
    "Le vrai spectre autour du récepteur A du poste SDR, avec ce que l'appli en devine.": "The real spectrum around receiver A of the SDR station, with what the app guesses.",
    "Lequel est le bon : sans le son d'origine, on ne peut pas le dire (seul l'escalier donne une vraie référence).":
        "Which one is right: without the original audio it can't be told (only the staircase gives a true reference).",
    "Les 4 graphes en grand dans une fenêtre, modèles à cocher, EQ et phase zoomés ensemble.":
        "The 4 graphs large in one window, models to tick, EQ and phase zoomed together.",
    "Les aigus relevés (ENS), coupés (ENR), la désaccentuation mal assortie.": "Treble lifted (ENS), cut (ENR), mismatched de-emphasis.",
    "Les deux composantes du signal radio reçu (I en phase, Q en quadrature), vues à la loupe.":
        "The two components of the received radio signal (I in phase, Q in quadrature), seen up close.",
    "Les filtres de chaque modèle.": "Each model's filters.",
    "Les fréquences absentes de la source : là, rien n'est mesuré (courbe interrompue).": "Frequencies missing from the source: nothing is measured there (broken curve).",
    "Les fréquences que ce son ne contient pas (courbe interrompue).": "Frequencies this audio doesn't contain (broken curve).",
    "Les sessions choisies (ou toutes) en CSV.": "The selected sessions (or all of them) as CSV.",
    "Les temps de montée / descente, le dépassement (attaque trop forte) : le « pompage » se voit ici.":
        "Attack / release times, overshoot (attack too strong): “pumping” shows here.",
    "Linéarité R²": "Linearity R²",
    "Mesure d'un émetteur (escalier)": "Transmitter measurement (staircase)",
    "Mêmes signaux et mêmes mesures pour tous les modèles · modèles {}": "Same signals and same measurements for all models · models {}",
    "Niveau de sortie en fonction du niveau d'entrée, MESURÉ avec un escalier de sinus (pointillés = formule).":
        "Output level versus input level, MEASURED with a sine staircase (dotted = formula).",
    "Niveau du son": "Audio level",
    "On ne peut PAS en déduire : {}": "It can NOT tell you: {}",
    "On peut en déduire : {}": "It can tell you: {}",
    "Ouvre le dossier des sessions.": "Opens the sessions folder.",
    "Pas assez de son reçu (au moins 1 s) ou aucun modèle coché.": "Not enough received audio (at least 1 s) or no model ticked.",
    "Pas d'explication pour ce graphe.": "No explanation for this graph.",
    "Pas de poste SDR en marche : démarre-le (▶ dans le Récepteur) et cale A sur un micro.":
        "No SDR station running: start it (▶ in the Receiver) and tune A to a mic.",
    "Pas de poste SDR en marche : démarre-le et cale A sur un signal.": "No SDR station running: start it and tune A to a signal.",
    "Pilote vu": "Pilot seen",
    "Pilote vu au début, perdu à la fin": "Pilot seen at the start, lost at the end",
    "Pour chaque modèle : phase sortie / son reçu, retard pur retiré.": "For each model: output / received audio phase, pure delay removed.",
    "Pour chaque modèle : sortie / son reçu, selon la fréquence (en direct).": "For each model: output / received audio, versus frequency (live).",
    "Presque pas de son démodulé : pack en mute, mauvaise fréquence ou mauvais mode ?": "Almost no demodulated audio: pack muted, wrong frequency or wrong mode?",
    "Prêt": "Ready",
    "Quel est ce signal ?": "What is this signal?",
    "Quel modèle « remonte » ou « écrase » le plus ce son-là.": "Which model “lifts” or “squashes” this audio the most.",
    "S'il y a du son (pack en mute ?), sa dynamique compressée, les silences.": "Whether there is audio (pack muted?), its compressed dynamics, the silences.",
    "Si les deux se superposent : la chaîne rend le son fidèlement. Un écart de taille = un écart de niveau.":
        "If the two overlap: the chain reproduces the audio faithfully. A size difference = a level difference.",
    "SigMF (*.sigmf-meta *.sigmf-data)": "SigMF (*.sigmf-meta *.sigmf-data)",
    "Signal réel : le son d'origine est inconnu, donc pas d'« erreur » ni de « retard » mesurables":
        "Real signal: the original audio is unknown, so no “error” or “delay” can be measured",
    "Signal {}": "Signal {}",
    "Son reçu très faible : vérifie le niveau envoyé dans le pack.": "Very weak received audio: check the level sent into the pack.",
    "Son reçu, {} s · chaque modèle appliqué au même son (sans le son d'origine, on voit ce qu'il en fait, pas lequel est juste).":
        "Received audio, {} s · each model applied to the same audio (without the original, you see what it does with it, not which one is right).",
    "Spectre d'une modulation": "Spectrum of a modulation",
    "Taux de compression": "Compression ratio",
    "Terminé": "Done",
    "Tous les graphes du panneau sont revenus.": "All the panel's graphs are back.",
    "Un défaut audible à elle seule : une phase qui tourne lentement ne s'entend en général pas.":
        "An audible fault on its own: a slowly turning phase is usually not heard.",
    "Un écart dit seulement ce qui a changé, pas lequel est « juste ».": "A difference only says what changed, not which one is “right”.",
    "Une porteuse FM = deux sinus décalés d'un quart de tour, d'amplitude constante ; le bruit les rend irrégulières.":
        "An FM carrier = two sines a quarter turn apart, of constant amplitude; noise makes them irregular.",
    "assez de son pour mesurer": "enough audio to measure",
    "dessus irrégulier": "irregular top",
    "dessus plat": "flat top",
    "démarre un poste SDR et écoute le micro en A": "start an SDR station and listen to the mic on A",
    "enregistrement {} ({} MHz)": "recording {} ({} MHz)",
    "largeur ≈ {} kHz": "width ≈ {} kHz",
    "le poste SDR s'est arrêté pendant l'enregistrement": "the SDR station stopped during the recording",
    "mesure valable": "valid measurement",
    "poste SDR, A = {} MHz": "SDR station, A = {} MHz",
    "son démodulé": "demodulated audio",
    "{} / {} bonnes réponses · réponses : {}": "{} / {} correct · answers: {}",
    "{} modèle(s)": "{} model(s)",
    "À côté des modèles : le vrai signal de A. Compare sa largeur et sa forme.": "Next to the models: the real signal of A. Compare its width and shape.",
    "Écarts entre les deux sessions.": "Differences between the two sessions.",
    "État de la mesure : prêt, en cours (le son s'accumule), terminé (valable), invalide (avec la raison) ou interrompu (le poste SDR s'est arrêté).":
        "Measurement state: ready, running (audio is building up), done (valid), invalid (with the reason) or interrupted (the SDR station stopped).",
    "— ta réponse —": "— your answer —",
    "⏳ Capture de {} s d'IQ autour de A…": "⏳ Capturing {} s of IQ around A…",
    "① Découverte (noms et réponse de l'appli)": "① Discover (names and the app's answer)",
    "① les noms et ce que l'appli devine ; ② seulement des indices ; ③ quiz : à toi de reconnaître chaque spectre (ordre mélangé).":
        "① the names and what the app guesses; ② only hints; ③ quiz: you recognise each spectrum (shuffled order).",
    "② Indices (largeur, forme)": "② Hints (width, shape)",
    "③ Quiz (sans indication)": "③ Quiz (no hints)",
    "⚖ Comparer les 2 choisies": "⚖ Compare the 2 selected",
    "⚠ Capture interrompue : le poste SDR s'est arrêté.": "⚠ Capture interrupted: the SDR station stopped.",
    "⚠ Enregistrement trop court.": "⚠ Recording too short.",
    "⚠ Export impossible : {}": "⚠ Export failed: {}",
    "⚠ Image impossible à enregistrer.": "⚠ Image could not be saved.",
    "⚠ Lecture impossible : {}": "⚠ Cannot read: {}",
    "⚠ Provenances différentes ({} / {}) : un simulé n'est pas une mesure.": "⚠ Different origins ({} / {}): a simulation is not a measurement.",
    "⚠ Versions des modèles différentes ({} / {}).": "⚠ Different model versions ({} / {}).",
    "✔ Vérifier": "✔ Check",
    "❓ Que montre ce graphe ?": "❓ What does this graph show?",
    "💾 Exporter (CSV)": "💾 Export (CSV)",
    "💾 Exporter ce graphe (PNG)": "💾 Export this graph (PNG)",
    "💾 Exporté : {}": "💾 Exported: {}",
    "💾 Graphe enregistré : {}": "💾 Graph saved: {}",
    "📁 Dossier": "📁 Folder",
    "📂 IQ enregistré…": "📂 Recorded IQ…",
    "📡 Ajouter le signal de A": "📡 Add the signal of A",
    "📡 Signal de A": "📡 Signal of A",
    "📡 Signal de A ({} MHz) · {}": "📡 Signal of A ({} MHz) · {}",
    "🔍 Agrandir ce graphe (focus)": "🔍 Enlarge this graph (focus)",
    "🔍 Comparaison détaillée": "🔍 Detailed comparison",
    "🔍 Comparaison détaillée des compandeurs": "🔍 Detailed compander comparison",
    "🔬 Figer 4 s et comparer en détail": "🔬 Freeze 4 s and compare in detail",
    "🗂 Sessions du labo": "🗂 Lab sessions",
})
TEMPLATES.update({                                  # 8.2 : Full Lab v2, validité de la mesure à l'escalier
    "Marches irrégulières (R² {} < 0,98) : bruit, squelch ou limiteur de l'émetteur ?":
        "Irregular steps (R² {} < 0.98): noise, squelch or the transmitter's limiter?",
    "Moins de 2 périodes enregistrées ({} s) : résultat moins sûr.": "Fewer than 2 periods recorded ({} s): less reliable result.",
    "Pente invraisemblable ({}) : vérifie que c'est bien l'escalier qui passe.":
        "Implausible slope ({}): check that it really is the staircase coming through.",
})
SAME_TEMPLATES += ["{}_{}.json", "sessions_{}.csv", "labo_{}_{}.png",
                   "color:{}; background:{}; border:1px solid {}; border-radius:6px; padding:2px 8px; font-weight:600;",
                   "QLabel {{ color: {}; background: {}; border: 1px solid {}; border-radius: 6px; padding: 2px 8px; "
                   "font-weight: 600; }}"]
EXACT.update({
    "Signal réel : les réglages Son, Émetteur, C/N et Panne ne s'appliquent pas ici (ils servent à la simulation, ▶ Calculer). Vues RF prises au moment où le son est le plus fort.":
        "Real signal: the Audio, Transmitter, C/N and Fault settings don't apply here (they are for the simulation, ▶ Calculate). RF views taken where the audio is loudest.",
})
EXACT.update({                                      # 8.1 : « 🧪 Simuler » en un clic (accueil, menu du mode, labo)
    "🧪 Simuler": "🧪 Simulate",
    "Simuler": "Simulate",
    "Essayer sans matériel : tinySA et SDR simulés (micros avec du son), surveillance lancée.":
        "Try without hardware: simulated tinySA and SDR (mics with audio), monitoring started.",
    "Tout est marqué SIMULÉ. Recliquer pour revenir au vrai matériel.": "Everything is marked SIMULATED. Click again to go back to real hardware.",
    "Essayer sans matériel": "Try without hardware",
    "🧪 Tout simuler (tinySA + SDR démo, avec du son)": "🧪 Simulate everything (demo tinySA + SDR, with audio)",
    "Un clic : tinySA démo + SDR démo, mode combiné, surveillance lancée. Tout est marqué SIMULÉ.":
        "One click: demo tinySA + demo SDR, combined mode, monitoring started. Everything is marked SIMULATED.",
    "🧪 Simuler (sans matériel)": "🧪 Simulate (no hardware)",
    "Simuler (sans matériel)": "Simulate (no hardware)",
    "Allume le SDR démo (tes micros simulés, avec du son) pour que les panneaux « En direct », « Pannes » et « Signal de A » aient quelque chose à recevoir.":
        "Turns on the demo SDR (your mics simulated, with audio) so the “Live”, “Faults” and “Signal of A” panels have something to receive.",
    "🧪 Simulation : tinySA et SDR simulés, surveillance lancée. Tout est marqué SIMULÉ ; « 🧪 Simuler » encore une fois pour revenir au vrai matériel.":
        "🧪 Simulation: simulated tinySA and SDR, monitoring started. Everything is marked SIMULATED; “🧪 Simulate” again to go back to real hardware.",
    "Simulation coupée : branche ton tinySA / SDR et ▶ Démarrer.": "Simulation off: plug in your tinySA / SDR and ▶ Start.",
})
EXACT["Essayer sans matériel : tinySA et SDR simulés (micros avec du son), surveillance lancée.\nTout est marqué SIMULÉ. Recliquer pour revenir au vrai matériel."] = \
    "Try without hardware: simulated tinySA and SDR (mics with audio), monitoring started.\nEverything is marked SIMULATED. Click again to go back to real hardware."
EXACT.update({                                      # 8.1 : chaîne complète en direct
    "En direct arrêté : les graphes gardent la dernière image.": "Live stopped: the graphs keep the last frame.",
    "Les graphes suivent en continu le signal reçu par le poste SDR sur A (environ 2 fois par seconde). Pas de SDR ? La simulation (SDR démo, avec son générateur) démarre toute seule.":
        "The graphs follow the signal received by the SDR station on A continuously (about twice a second). No SDR? The simulation (demo SDR, with its generator) starts by itself.",
    "⏯ En direct": "⏯ Live",
    "En direct": "Live",
    "en direct": "live",
    "⏳ Démarrage de la simulation (SDR démo)…": "⏳ Starting the simulation (demo SDR)…",
    "⏳ En direct : en attente du poste SDR (▶ dans le Récepteur, A sur un micro)…":
        "⏳ Live: waiting for the SDR station (▶ in the Receiver, A on a mic)…",
})
EXACT["⏯ En direct : A n'était sur aucun signal, calé sur {} MHz."] = "⏯ Live: A wasn't on any signal, tuned to {} MHz."
EXACT.update({                                      # 8.1 : graphes masqués remis d'un clic
    "↺ {} graphe(s) masqué(s) : les remettre": "↺ {} hidden graph(s): bring them back",
    "Remet dans ce panneau les graphes que tu as masqués (clic droit sur un graphe › ✕ Masquer).":
        "Brings back the graphs you hid in this panel (right-click a graph › ✕ Hide).",
    "Graphe masqué : bouton « ↺ … graphe(s) masqué(s) » en haut du panneau pour le remettre.":
        "Graph hidden: “↺ … hidden graph(s)” button at the top of the panel to bring it back.",
})
EXACT.update({                                      # 8.1 : labo, ce qu'on écoute (vidéo de Clément)
    "🎧 Rien n'est reçu": "🎧 Nothing received",
    "aucun poste SDR en marche : « 🧪 Simuler (sans matériel) » en haut du labo, ou ▶ dans le Récepteur.":
        "no SDR station running: “🧪 Simulate (no hardware)” at the top of the lab, or ▶ in the Receiver.",
    "🎧 Tu écoutes": "🎧 You're listening to",
    "aucun micro de la liste": "no mic from the list",
    "Ce que le labo reçoit en direct : le micro sur lequel est réglé le récepteur A du poste SDR, le son qu'il transporte (SDR démo) et le compandeur de l'écoute.":
        "What the lab receives live: the mic receiver A of the SDR station is tuned to, the audio it carries (demo SDR) and the listening compander.",
    "Choisir le micro écouté (règle le récepteur A du poste SDR dessus).": "Choose the mic to listen to (tunes receiver A of the SDR station to it).",
    "SDR démo : choisir le son que ce micro transporte (sinus, balayage, voix, WAV…).":
        "Demo SDR: choose the audio this mic carries (sine, sweep, voice, WAV…).",
    "son par défaut du micro": "the mic's default audio",
    "écoute : {}": "listening: {}",
    "🎵 Son de ce micro…": "🎵 This mic's audio…",
    "Son de ce micro…": "This mic's audio…",
    "📡 vrai SDR": "📡 real SDR",
    "🧪 SDR démo, son : {}": "🧪 demo SDR, audio: {}",
})
SAME_TEMPLATES += [" · A = {} MHz"]
EXACT["🖥 Le dernier démarrage avait planté en rouvrant les autres écrans : tout est dans la fenêtre principale. 🖥 Plusieurs écrans pour les répartir à nouveau."] = \
    "🖥 The last start crashed while reopening the other screens: everything is in the main window. 🖥 Multiple screens to spread it out again."
EXACT["Le démarrage précédent s'est arrêté en rouvrant les fenêtres des autres écrans : elles ne sont pas rouvertes cette fois (tout est dans la fenêtre principale)."] = \
    "The previous start stopped while reopening the windows of the other screens: they are not reopened this time (everything is in the main window)."
EXACT["écrans"] = "screens"
EXACT.update({
    "Démarrage sûr": "Safe start",
    "Le démarrage précédent s'est arrêté avant la fin.\n\nCette fois, l'appli a démarré en mode sûr : disposition de base, pas d'autres écrans ni de fenêtres détachées, mode 📟 tinySA, SDR pas lancé. Ta liste, tes shows et tes réglages sont intacts.\n\nTu peux tout rouvrir à la main (🖥 Plusieurs écrans, mode SDR). Si ça replante, envoie ce fichier :\n{}":
        "The previous start stopped before finishing.\n\nThis time the app started in safe mode: basic layout, no other screens or detached windows, 📟 tinySA mode, SDR not started. Your list, shows and settings are intact.\n\nYou can reopen everything by hand (🖥 Multiple screens, SDR mode). If it crashes again, send this file:\n{}",
    "Le démarrage précédent s'est arrêté avant la fin : démarrage sûr (disposition de base, pas d'autres écrans ni de fenêtres détachées, SDR pas lancé).":
        "The previous start stopped before finishing: safe start (basic layout, no other screens or detached windows, SDR not started).",
    "démarrage": "startup",
})
EXACT.update({                                          # 8.1 : graphes du labo au choix, FFT du son
    "7. Spectre du son (FFT 20 Hz – 20 kHz)": "7. Audio spectrum (FFT 20 Hz – 20 kHz)",
    "Spectre du son (FFT 20 Hz – 20 kHz)": "Audio spectrum (FFT 20 Hz – 20 kHz)",
    "Choisir quels graphes ce panneau montre, dans quel ordre et sur combien de colonnes.":
        "Choose which graphs this panel shows, in what order and on how many columns.",
    "Coche les graphes à afficher et range-les (glisser, ou ↑ ↓) : le 1er en haut à gauche, puis de gauche à droite. Un graphe décoché ne coûte rien (il n'est pas calculé en direct).":
        "Tick the graphs to show and arrange them (drag, or ↑ ↓): the 1st at the top left, then left to right. An unticked graph costs nothing (it is not computed live).",
    "Colonnes": "Columns",
    "Glisse une ligne pour changer la place du graphe ; décoche pour le cacher.":
        "Drag a row to move the graph; untick it to hide it.",
    "Le graphe choisi passe une place plus loin (plus bas / plus à droite).":
        "The selected graph moves one place later (lower / further right).",
    "Le graphe choisi passe une place plus tôt (plus haut / plus à gauche).":
        "The selected graph moves one place earlier (higher / further left).",
    "Le niveau ressenti : c'est un spectre instantané, pas une mesure de sonie.":
        "Perceived loudness: this is an instantaneous spectrum, not a loudness measurement.",
    "Le spectre du son (FFT), avant l'émetteur et après le récepteur, de 20 Hz à 20 kHz en dBFS.":
        "The audio spectrum (FFT), before the transmitter and after the receiver, from 20 Hz to 20 kHz in dBFS.",
    "Le spectre du son reçu et de la sortie de chaque modèle (FFT), de 20 Hz à 20 kHz en dBFS.":
        "The spectrum of the received audio and of each model's output (FFT), from 20 Hz to 20 kHz in dBFS.",
    "Les fréquences présentes (un sinus 1 kHz = une raie à 1 kHz), les aigus retirés par un modèle, le souffle.":
        "The frequencies present (a 1 kHz sine = a line at 1 kHz), highs removed by a model, hiss.",
    "Les fréquences présentes (un sinus = une raie), les aigus coupés par la désaccentuation, le souffle, les harmoniques.":
        "The frequencies present (a sine = a line), highs cut by de-emphasis, hiss, harmonics.",
    "Nombre de graphes côte à côte.": "Number of graphs side by side.",
    "Tous les graphes, dans l'ordre et le nombre de colonnes d'origine.":
        "All graphs, in the original order and number of columns.",
    "↑ Monter": "↑ Up",
    "↓ Descendre": "↓ Down",
    "↺ Disposition d'origine": "↺ Original layout",
    "📊 Choisir les graphes et leur place…": "📊 Choose the graphs and where they go…",
    "📊 Graphes du panneau : lesquels et où": "📊 Panel graphs: which and where",
    "📊 Graphes…": "📊 Graphs…",
})
EXACT.update({                                          # 8.1 : barre Surveillance / SDR / Combiné / Labo
    "Combiné": "Combined",
    "Labo": "Lab",
    "Options": "Options",
    "Le labo SDR seul (chaîne, compandeurs, en direct…). Un clic sur un autre bouton le range en entier.":
        "The SDR lab alone (chain, companders, live…). A click on another button puts it all away.",
    "Le poste SDR (bêta) : écouter, spectre en direct, mes micros. Range le labo.":
        "The SDR station (beta): listen, live spectrum, my mics. Puts the lab away.",
    "Surveillance avec le tinySA : spectre, mes fréquences, alarmes. Range le SDR et le labo (toutes leurs fenêtres).":
        "Monitoring with the tinySA: spectrum, my frequencies, alarms. Puts the SDR and the lab away (all their windows).",
    "tinySA et SDR côte à côte (bêta). Range le labo.": "tinySA and SDR side by side (beta). Puts the lab away.",
})
EXACT.update({k: k for k in ("border-top-left-radius: 6px; border-bottom-left-radius: 6px; ",
                             "border-top-right-radius: 6px; border-bottom-right-radius: 6px; ")})
EXACT["Mode actuel : {}"] = "Current mode: {}"
EXACT.update({                                          # 8.1 : IEM / FM stéréo dans le générateur et le labo
    "Droite inversée (G = −D) : tout dans la voie G − D": "Right inverted (L = −R): everything in the L − R channel",
    "Droite seulement": "Right only",
    "Gauche et droite (stéréo du fichier, sinon le même son des deux côtés)":
        "Left and right (the file's stereo, otherwise the same sound on both sides)",
    "Gauche puis droite (1 s chacun) : tester la séparation": "Left then right (1 s each): test the separation",
    "Gauche seulement": "Left only",
    "IEM / FM stéréo (avec son, pilote 19 kHz)": "IEM / stereo FM (with audio, 19 kHz pilot)",
    "IEM / FM stéréo (pilote 19 kHz)": "IEM / stereo FM (19 kHz pilot)",
    "La qualité de la stéréo d'un vrai IEM : en simulation, la séparation dépend surtout du décodeur de l'appli.":
        "The stereo quality of a real IEM: in simulation, the separation mostly depends on the app's decoder.",
    "Le niveau de la voie gauche et de la voie droite du son reçu, quand on écoute en FM stéréo (IEM, radio FM).":
        "The level of the left and right channels of the received audio, when listening in stereo FM (IEM, FM radio).",
    "Seulement pour un signal STÉRÉO (IEM / FM stéréo) : où va le son. Un WAV stéréo garde ses deux voies ; « Gauche puis droite » sert à mesurer la séparation.\nUn micro HF (mono) reçoit toujours G + D.":
        "Only for a STEREO signal (IEM / stereo FM): where the sound goes. A stereo WAV keeps both channels; “Left then right” is used to measure the separation.\nA wireless mic (mono) always gets L + R.",
    "Si le son est envoyé d'un seul côté : l'écart entre les deux courbes = la séparation des voies du décodeur.":
        "If the sound is sent to one side only: the gap between the two curves = the decoder's channel separation.",
    "Stéréo (pilote 19 kHz vu) : gauche {} · droite {} · écart {}": "Stereo (19 kHz pilot seen): left {} · right {} · gap {}",
    "Stéréo : pas de pilote 19 kHz -> son MONO (G = D). Signal mono, ou trop faible pour la stéréo.":
        "Stereo: no 19 kHz pilot -> MONO audio (L = R). Mono signal, or too weak for stereo.",
    "Stéréo : pas de son stéréo reçu (écoute en mono). Pour un IEM / FM stéréo : réglage d'écoute « Ear monitor analogique stéréo ».":
        "Stereo: no stereo audio received (listening in mono). For an IEM / stereo FM: listening setting “Analogue stereo in-ear monitor”.",
    "Stéréo reçue : gauche et droite": "Received stereo: left and right",
    "Voies (stéréo) :": "Channels (stereo):",
    "son d'un seul côté : séparation ≈ {} dB": "sound on one side only: separation ≈ {} dB",
    "Écouté en FM stéréo (préréglage « Ear monitor analogique stéréo ») : niveau de la voie gauche et de la droite sur la dernière demi-seconde. Si le son n'est que d'un côté (générateur : « Gauche seulement » ou « Gauche puis droite »), l'écart entre les deux = la SÉPARATION des voies.":
        "Listened to in stereo FM (“Analogue stereo in-ear monitor” preset): level of the left and right channels over the last half second. If the sound is on one side only (generator: “Left only” or “Left then right”), the gap between the two = the channel SEPARATION.",
    "gauche": "left",
    "droite": "right",
})
SAME_TEMPLATES += ["<b>{} dB</b>", "<b>{} dBFS</b>"]
EXACT.update({
    "Ce que ce micro émet dans les démos (tinySA et SDR) : micro FM (mono), IEM / FM stéréo, numérique, coupures, brouilleur, rien. Les voies gauche / droite n'existent qu'en « IEM / FM stéréo ».":
        "What this mic transmits in the demos (tinySA and SDR): FM mic (mono), IEM / stereo FM, digital, dropouts, jammer, nothing. Left / right channels only exist in “IEM / stereo FM”.",
    "Les voies gauche / droite n'existent qu'en stéréo : ce micro passe en « IEM / FM stéréo » (écouté tout seul en stéréo).":
        "Left / right channels only exist in stereo: this mic switches to “IEM / stereo FM” (listened to in stereo automatically).",
})
EXACT.update({                                          # 8.2.1 : validité des résultats du labo, bouton « ⋯ »
    "Ce graphe : l'agrandir, l'exporter, savoir ce qu'il montre, choisir les graphes du panneau… (aussi : clic droit, double-clic = agrandir).":
        "This graph: enlarge it, export it, see what it shows, choose the panel's graphs… (also: right-click, double-click = enlarge).",
    "Les critères de validité ne sont pas remplis : ne pas utiliser ce résultat.":
        "The validity criteria are not met: do not use this result.",
    "Mesure complète dans son cadre : signal connu (simulation) ou critères de validité remplis.":
        "Complete measurement within its scope: known signal (simulation) or validity criteria met.",
    "Mesure faite sur trop peu de son, ou sur un signal abîmé : à refaire avant d'en tirer une conclusion.":
        "Measured on too little audio, or on a damaged signal: redo it before drawing any conclusion.",
    "Moins de 0,3 s de signal.": "Less than 0.3 s of signal.",
    "Moins de 2 s de son reçu.": "Less than 2 s of received audio.",
    "Presque pas de son démodulé.": "Almost no demodulated audio.",
    "Presque pas de son reçu.": "Almost no received audio.",
    "Saturation du récepteur.": "Receiver overload.",
    "Signal réel : le son d'origine est inconnu. On voit ce qui arrive, pas l'écart à l'original (ni « erreur », ni « retard » mesurables).":
        "Real signal: the original audio is unknown. We see what arrives, not the gap to the original (no measurable “error” or “delay”).",
    "⚠ Au moins une des deux sessions est « {} » : l'écart peut venir de là.":
        "⚠ At least one of the two sessions is “{}”: the gap may come from that.",
    "⚠ incomplet": "⚠ incomplete",
    "⚠ sans référence": "⚠ no reference",
    "✔ complet": "✔ complete",
    "✕ non valable": "✕ not valid",
    "🔍 Revoir tous les graphes": "🔍 Show all graphs again",
})
SAME_TEMPLATES += ["QLabel {{ color: {}; border: 1px solid {}; border-radius: 6px; padding: 2px 6px; }}"]
EXACT.update({                                          # 8.2.1 : fiches « ❓ C'est quoi ? » des panneaux, bulles
    '🧪 ① Chaîne complète':
        '🧪 ① Full chain',
    "Le trajet complet d'un micro HF, de la voix au haut-parleur : compresseur de l'émetteur, modulation FM, passage dans l'air (bruit, panne), démodulation, expanseur du récepteur. Chaque graphe montre une étape du trajet (les numéros des titres suivent l'ordre du trajet).":
        "The full path of a wireless mic, from the voice to the speaker: the transmitter's compressor, FM modulation, the trip through the air (noise, fault), demodulation, the receiver's expander. Each graph shows one step of the path (the numbers in the titles follow the order of the path).",
    "Comprendre ce que chaque étape fait au son, et voir ce qui change quand l'émetteur et le récepteur n'ont pas le même compandeur, quand le signal est faible ou quand une panne arrive.":
        "Understand what each step does to the sound, and see what changes when the transmitter and receiver don't use the same compander, when the signal is weak or when a fault occurs.",
    "Les compandeurs des marques sont des MODÈLES approchés (pas leurs vrais circuits). Sur un vrai signal, le son d'origine est inconnu : pas d'« erreur » ni de « retard » mesurables (badge « ⚠ sans référence »).":
        'Brand companders are approximate MODELS (not their real circuits). On a real signal the original sound is unknown: no measurable “error” or “delay” (“⚠ no reference” badge).',
    "Simulation : choisis un son, la modulation, l'émetteur (compresseur du pack), le récepteur (expanseur), le C/N (force du signal face au bruit) et une panne, puis ▶ Calculer.":
        "Simulation: choose a sound, the modulation, the transmitter (the pack's compressor), the receiver (expander), the C/N (signal strength versus noise) and a fault, then ▶ Compute.",
    '🔊 Entrée / 🔊 Sortie : écoute le son avant et après toute la chaîne.':
        '🔊 Input / 🔊 Output: listen to the sound before and after the whole chain.',
    'Vrai signal : « 📡 Signal de A » prend 1 s du micro écouté par le poste SDR (récepteur A) ; « ⏯ En direct » suit ce micro en continu ; « 📂 IQ enregistré… » rejoue un enregistrement.':
        'Real signal: “📡 Signal of A” takes 1 s of the mic listened to by the SDR station (receiver A); “⏯ Live” follows that mic continuously; “📂 Recorded IQ…” replays a recording.',
    "Lis les graphes dans l'ordre du trajet : 3 et 4 = la radio (I/Q, constellation), 5 = son spectre, 6 = la démodulation, 1, 2 et 7 = le son. « ⋯ » sur un graphe : l'agrandir, savoir ce qu'il montre, l'exporter.":
        'Read the graphs in the order of the path: 3 and 4 = the radio (I/Q, constellation), 5 = its spectrum, 6 = demodulation, 1, 2 and 7 = the sound. “⋯” on a graph: enlarge it, see what it shows, export it.',
    '🧪 ② Compandeurs':
        '🧪 ② Companders',
    "Un banc d'essai : plusieurs expanseurs de récepteur reçoivent EXACTEMENT les mêmes signaux de test (escalier de niveaux, saut de niveau, bruit rose, ton son) et sont mesurés de la même façon.":
        'A test bench: several receiver expanders get EXACTLY the same test signals (level staircase, level step, pink noise, your sound) and are measured the same way.',
    "Voir, en chiffres et en courbes, comment chaque compandeur traite la dynamique (pente, pompage, temps de montée et de descente) et la couleur du son (EQ, phase), et ce qui se passe quand l'émetteur et le récepteur ne vont pas ensemble.":
        "See, in figures and curves, how each compander handles dynamics (slope, pumping, attack and release times) and the colour of the sound (EQ, phase), and what happens when transmitter and receiver don't match.",
    "Toujours 🧪 simulé : ce sont des modèles approchés d'après la documentation des marques, jamais validés sur le vrai matériel (voir la fiche de chaque modèle).":
        "Always 🧪 simulated: these are approximate models based on the brands' documentation, never validated on the real hardware (see each model's sheet).",
    'Coche les modèles à comparer (récepteurs).':
        'Tick the models to compare (receivers).',
    "Choisis l'émetteur (le compresseur du pack), le son et la désaccentuation, puis ▶ Comparer.":
        "Choose the transmitter (the pack's compressor), the sound and the de-emphasis, then ▶ Compare.",
    "Le tableau : pente 2,00 = un 2:1 qui marche ; erreur = écart au son d'origine (plus c'est bas, mieux c'est) ; pompage = le niveau qui respire ; montée / descente = vitesse de réaction ; retard.":
        'The table: slope 2.00 = a working 2:1; error = gap to the original sound (lower is better); pumping = the level breathing; attack / release = reaction speed; delay.',
    '« Comparaison détaillée » en grand, « Écouter le modèle choisi », « Rapport comparatif » (page HTML à garder ou envoyer). Chaque comparaison est gardée dans 🗂 Sessions du labo.':
        '“Detailed comparison” full size, “Listen to the chosen model”, “Comparison report” (HTML page to keep or send). Each comparison is kept in 🗂 Lab sessions.',
    '🧪 ③ En direct (son reçu)':
        '🧪 ③ Live (received sound)',
    "Le vrai son reçu par le poste SDR (récepteur A), pris AVANT l'expanseur, et passé en même temps dans chaque modèle de compandeur coché : niveaux, EQ, phase, spectre du son et stéréo, en direct.":
        'The real sound received by the SDR station (receiver A), taken BEFORE the expander, and fed at the same time into each ticked compander model: levels, EQ, phase, audio spectrum and stereo, live.',
    "Choisir (à l'oreille et à la mesure) le réglage d'écoute qui rend le mieux un micro, mesurer le vrai taux de compression d'un émetteur, voir la séparation gauche / droite d'un IEM stéréo.":
        "Choose (by ear and by measurement) the listening setting that renders a mic best, measure a transmitter's real compression ratio, see the left / right separation of a stereo IEM.",
    "Le son d'origine est inconnu : on voit ce que chaque modèle FAIT du son reçu, pas lequel est « juste ». Avec le SDR démo, tout est 🧪 simulé.":
        'The original sound is unknown: you see what each model DOES to the received sound, not which one is “right”. With the demo SDR, everything is 🧪 simulated.',
    'Il faut un poste SDR en marche, A calé sur un micro FM (bandeau « 🎧 Tu écoutes ») ; sans matériel : « 🧪 Simuler (sans matériel) ».':
        "You need an SDR station running, A tuned to an FM mic (“🎧 You're listening” bar); no hardware: “🧪 Simulate (no hardware)”.",
    'Coche les modèles à essayer : chacun a sa courbe (même couleur partout) et sa ligne dans le tableau.':
        'Tick the models to try: each has its curve (same colour everywhere) and its row in the table.',
    '« Écouter avec le modèle choisi » : le récepteur A passe sur ce modèle, tu entends la différence.':
        '“Listen with the chosen model”: receiver A switches to that model, you hear the difference.',
    '« Figer 4 s et comparer en détail » : les 4 dernières secondes passent dans chaque modèle, en grand.':
        '“Freeze 4 s and compare in detail”: the last 4 seconds go through each model, full size.',
    "Mesurer un vrai émetteur : 🎵 Générateur audio › « Signal de test : escalier de niveaux » dans l'entrée du pack (câble), écoute-le en A, attends 20 s, « Mesurer maintenant ».":
        "Measure a real transmitter: 🎵 Audio generator › “Test signal: level staircase” into the pack's input (cable), listen to it on A, wait 20 s, “Measure now”.",
    '🧪 ④ Modulations':
        '🧪 ④ Modulations',
    'Le même son émis de six façons (FM large de micro, FM étroite de talkie, porteuse pure, AM, numérique, TNT) et à quoi chacune ressemble sur un spectre.':
        'The same sound transmitted six ways (wide FM of a mic, narrow FM of a walkie-talkie, pure carrier, AM, digital, DTV) and what each looks like on a spectrum.',
    "Apprendre à reconnaître un signal sur un analyseur (largeur, forme du dessus, porteuse) et voir ce que devine « C'est quoi ce signal ? ».":
        'Learn to recognise a signal on an analyser (width, shape of the top, carrier) and see what “What is this signal?” guesses.',
    "Des signaux simplifiés : deux appareils d'une même famille se ressemblent beaucoup sur un spectre.":
        'Simplified signals: two devices of the same family look very much alike on a spectrum.',
    'Découverte : les noms sont affichés, regarde la forme de chacun.':
        'Discovery: the names are shown, look at the shape of each one.',
    "Indices : les noms sont cachés, un indice t'aide.":
        'Hints: the names are hidden, a hint helps you.',
    'Quiz : choisis ta réponse sous chaque graphe, puis vérifie ton score.':
        'Quiz: choose your answer under each graph, then check your score.',
    '« Ajouter le signal de A » : le vrai micro écouté par le poste SDR, à côté, pour comparer.':
        '“Add the signal of A”: the real mic listened to by the SDR station, alongside, to compare.',
    '🧪 ⑤ Pannes simulées':
        '🧪 ⑤ Simulated faults',
    "Des pannes jouées dans le 🧪 SDR démo, en direct (coupure, brouilleur, saturation, dérive, pilote perdu…), et des scénarios guidés qui règlent tout d'un clic.":
        'Faults played in the 🧪 demo SDR, live (dropout, jammer, overload, drift, lost pilot…), and guided scenarios that set everything up in one click.',
    "S'entraîner à reconnaître une panne et voir comment l'appli la signale (alarmes, diagnostic, écoute) sans toucher au vrai matériel.":
        'Practise recognising a fault and see how the app reports it (alarms, diagnostics, listening) without touching the real hardware.',
    'Seulement dans le SDR démo : jamais sur un vrai signal ni sur le vrai matériel.':
        'Only in the demo SDR: never on a real signal or on the real hardware.',
    'Allume la simulation (« 🧪 Simuler (sans matériel) ») et cale A sur un micro.':
        'Turn the simulation on (“🧪 Simulate (no hardware)”) and tune A to a mic.',
    'Choisis une panne et sa durée, ou un scénario guidé, puis lance-le.':
        'Choose a fault and its duration, or a guided scenario, then start it.',
    "Regarde le Récepteur, le spectre, les alarmes et le diagnostic : ce que tu y vois, c'est ce que tu verrais pendant un vrai show.":
        'Look at the Receiver, the spectrum, the alarms and the diagnostics: what you see there is what you would see during a real show.',
    '« ■ Arrêter la panne » : tout revient à la normale.':
        '“■ Stop the fault”: everything goes back to normal.',
    '📡 SDR · Récepteur':
        '📡 SDR · Receiver',
    "Le poste d'écoute du SDR : la fréquence écoutée (A, et B en option), le vu-mètre RF (force du signal reçu), le réglage d'écoute (modulation, compandeur, désaccentuation), le volume et le squelch.":
        "The SDR's listening station: the frequency listened to (A, and B as an option), the RF meter (strength of the received signal), the listening setting (modulation, compander, de-emphasis), volume and squelch.",
    "Écouter un micro, vérifier qu'il est propre (déviation, pilote, son) et réagir vite : favoris au pavé numérique, patrouille entre les micros, calage tout seul sur une alarme, ⏪ remonter le temps.":
        'Listen to a mic, check it is clean (deviation, pilot, sound) and react fast: favourites on the numeric keypad, patrol between mics, automatic tuning on an alarm, ⏪ go back in time.',
    "Un micro numérique (ULX-D, Axient D, EW-D…) ne s'écoute pas : son codec est propriétaire et chiffré. Le SDR est en bêta : pas encore essayé avec un vrai SDR.":
        'A digital mic (ULX-D, Axient D, EW-D…) cannot be listened to: its codec is proprietary and encrypted. The SDR is in beta: not yet tried with a real SDR.',
    '▶ pour démarrer (sans matériel : 🧪 SDR démo).':
        '▶ to start (no hardware: 🧪 demo SDR).',
    'Double-clic sur un micro de « Mes fréquences », ou molette sur les chiffres de la fréquence, pour caler A.':
        'Double-click a mic in “My frequencies”, or use the wheel on the frequency digits, to tune A.',
    "« 🎧 Écoute » : le réglage de l'appareil, deviné d'après le micro (modifiable, retenu pour ce micro).":
        "“🎧 Listening”: the device's setting, guessed from the mic (can be changed, remembered for that mic).",
    'B : une 2ᵉ fréquence dans la même fenêtre ; « A à gauche / B à droite » pour les entendre séparées.':
        'B: a 2nd frequency in the same window; “A left / B right” to hear them separately.',
    '📡 SDR · Spectre':
        '📡 SDR · Spectrum',
    "Ce que reçoit le SDR autour de A, en continu (ce n'est PAS le balayage du tinySA : une fenêtre fixe vue sans trou) : tes micros en repères, les canaux TNT, les récepteurs A et B.":
        "What the SDR receives around A, continuously (this is NOT the tinySA's sweep: a fixed window seen without gaps): your mics as markers, DTV channels, receivers A and B.",
    'Voir un signal arriver en direct, sa largeur, un voisin qui gêne, un brouilleur bref que le tinySA raterait.':
        'See a signal arrive live, its width, a neighbour that gets in the way, a short burst the tinySA would miss.',
    'La fenêtre est limitée à la largeur du SDR (2 à 10 MHz selon le modèle). Niveaux en dBFS, en dBm seulement après calibration avec le tinySA.':
        "The window is limited to the SDR's bandwidth (2 to 10 MHz depending on the model). Levels in dBFS, in dBm only after calibrating with the tinySA.",
    'Clic = écouter là (A), clic droit = B.':
        'Click = listen there (A), right-click = B.',
    "＋ / − / ⤢ : zoom ; « Micro préc. / suiv. » : passer d'un micro à l'autre.":
        '＋ / − / ⤢: zoom; “Prev. / Next mic”: go from one mic to another.',
    '« Pics gardés » : le plus fort vu à chaque fréquence ; « Rémanence » : ce qui revient souvent brille.':
        '“Peak hold”: the strongest seen at each frequency; “Persistence”: what comes back often glows.',
    '📡 SDR · Waterfall':
        '📡 SDR · Waterfall',
    'Le spectre dans le temps : chaque ligne est un instant (le plus récent en haut), la couleur est la force du signal.':
        'The spectrum over time: each line is a moment (the most recent at the top), the colour is the signal strength.',
    'Voir ce qui va et vient : un brouilleur intermittent, un micro qui coupe, un talkie, un signal qui dérive.':
        'See what comes and goes: an intermittent jammer, a mic dropping out, a walkie-talkie, a drifting signal.',
    "Même fenêtre que le spectre du SDR ; l'historique visible dépend de la hauteur du panneau.":
        "Same window as the SDR spectrum; the visible history depends on the panel's height.",
    'Lis de haut en bas : une trace verticale continue = un émetteur stable ; des pointillés = intermittent.':
        'Read from top to bottom: a continuous vertical trace = a stable transmitter; dots = intermittent.',
    'Clic = écouter cette fréquence (A).':
        'Click = listen to that frequency (A).',
    '📡 SDR · Mes micros':
        '📡 SDR · My mics',
    'Les micros que ce SDR surveille : niveau reçu, état, et qui est écouté (🎧 A, 🎧 B).':
        'The mics this SDR watches: received level, status, and which one is being listened to (🎧 A, 🎧 B).',
    "Savoir d'un coup d'œil lesquels vont bien, et passer de l'un à l'autre.":
        'See at a glance which ones are fine, and switch from one to another.',
    'Seuls les micros dans la fenêtre du SDR sont mesurés ; les autres sont grisés (« hors fenêtre »).':
        "Only mics inside the SDR's window are measured; the others are greyed out (“outside the window”).",
    "Clic sur un micro = l'écouter.":
        'Click a mic = listen to it.',
    '« ＋ Ajouter ma sélection » : ne suivre que les micros choisis dans « Mes fréquences » ; « Tous » pour revenir.':
        '“＋ Add my selection”: follow only the mics selected in “My frequencies”; “All” to go back.',
    'Clic droit : écouter en A ou en B, le mettre sur une touche du pavé numérique ; en démo : son et type de signal (micro, IEM stéréo…).':
        'Right-click: listen on A or B, put it on a numeric keypad key; in demo: sound and signal type (mic, stereo IEM…).',
    '📡 SDR · Diagnostic':
        '📡 SDR · Diagnostics',
    "Ce qui s'est passé sur le poste SDR, horodaté et avec le contexte, l'état du matériel, la santé du PC, et la session enregistrée.":
        "What happened on the SDR station, time-stamped and with its context, the state of the hardware, the PC's health, and the recorded session.",
    'Comprendre un souci après coup (coupure, saturation, flux en retard) et garder une trace du show.':
        'Understand a problem afterwards (dropout, overload, lagging stream) and keep a record of the show.',
    'Les données du SDR démo sont marquées 🧪 simulé : elles ne disent rien du vrai matériel.':
        'Data from the demo SDR are marked 🧪 simulated: they say nothing about the real hardware.',
    "Lis l'en-tête : d'où viennent les données (SDR réel ou 🧪 simulé) et la qualité du flux en ce moment.":
        'Read the header: where the data come from (real SDR or 🧪 simulated) and the quality of the stream right now.',
    "L'historique : chaque événement avec ce qui l'entourait.":
        'The history: each event with what surrounded it.',
    "Exporte la session (CSV, rapport HTML / PDF) pour la garder ou l'envoyer.":
        'Export the session (CSV, HTML / PDF report) to keep or send it.',
    'C’est quoi ?':
        'What is it?',
    'À quoi ça sert ?':
        'What is it for?',
    'Comment faire':
        'How to use it',
    'À savoir':
        'Good to know',
    "C'est quoi ce panneau ? (clic : l'explication complète)":
        'What is this panel? (click: the full explanation)',
    "❓ C'est quoi ce panneau ?":
        '❓ What is this panel?',
    "❓ C'est quoi ?":
        '❓ What is it?',
    '📖 Manuel':
        '📖 Manual',
    'Comment le son est mis sur la radio : FM large (micro HF), FM étroite (talkie)…':
        'How the sound is put on the radio: wide FM (wireless mic), narrow FM (walkie-talkie)…',
    "Un problème à simuler sur le trajet (brouilleur, coupure, saturation, multitrajet…) : son explication s'affiche sous les réglages.":
        'A problem to simulate along the path (jammer, dropout, overload, multipath…): its explanation appears below the settings.',
    'Simule toute la chaîne avec ces réglages (quelques secondes) et remplit les 7 graphes.':
        'Simulates the whole chain with these settings (a few seconds) and fills the 7 graphs.',
    "Écouter le son de départ (avant l'émetteur).":
        'Listen to the original sound (before the transmitter).',
    "Écouter le son d'arrivée (après le récepteur) : compare avec l'entrée.":
        'Listen to the final sound (after the receiver): compare with the input.',
    'Coche les compandeurs à essayer sur le son reçu : chacun a sa couleur dans les graphes et sa ligne dans le tableau.':
        'Tick the companders to try on the received sound: each has its colour in the graphs and its row in the table.',
    'Le générateur : choisis « Signal de test : escalier de niveaux » et envoie-le dans le pack.':
        'The generator: choose “Test signal: level staircase” and send it into the pack.',
    "Mesure la pente de l'escalier reçu : le vrai taux de compression de ton émetteur.":
        "Measures the slope of the received staircase: your transmitter's real compression ratio.",
    'Fabrique le même son dans les six modulations et montre leurs spectres.':
        'Makes the same sound in the six modulations and shows their spectra.',
    'Passe les mêmes signaux de test dans chaque modèle coché et remplit le tableau et les 4 graphes (simulé, quelques secondes).':
        'Runs the same test signals through each ticked model and fills the table and the 4 graphs (simulated, a few seconds).',
    "Joue le son de test à travers l'émetteur choisi puis le modèle choisi dans le tableau : entends la différence.":
        'Plays the test sound through the chosen transmitter then the model selected in the table: hear the difference.',
    'Une page HTML avec les courbes, le tableau, les fiches des modèles et leurs limites : à garder ou à envoyer.':
        "An HTML page with the curves, the table, the models' sheets and their limits: to keep or send.",
    "Les expanseurs de récepteur à comparer : coche ceux qui t'intéressent. « ≈ » = modèle approché d'une marque (pas son vrai circuit).":
        'The receiver expanders to compare: tick the ones you want. “≈” = approximate model of a brand (not its real circuit).',
    'Retire la panne en cours : le SDR démo revient à la normale.':
        'Removes the current fault: the demo SDR goes back to normal.',
    "Combien de temps la panne dure avant de s'arrêter toute seule.":
        'How long the fault lasts before stopping by itself.',
    'Règle la chaîne complète, pose la panne du scénario dans le SDR démo et dit quoi regarder.':
        "Sets up the full chain, puts the scenario's fault in the demo SDR and says what to look at.",
})
SAME_TEMPLATES += ['<h3>{}</h3><p><b>{}</b> {}</p><p><b>{}</b> {}</p><p><b>{}</b></p><ol>{}</ol><p><b>{}</b> {}</p>']
EXACT.update({
    "pas de pilote 19 kHz : son en MONO (G = D)": "no 19 kHz pilot: MONO audio (L = R)",
    "stéréo : pilote 19 kHz reçu, gauche / droite décodés": "stereo: 19 kHz pilot received, left / right decoded",
})

# ---- 8.2.1 : téléphone (scan coord, vues SDR / Labo), export EazyRF
EXACT.update({
    "10 min": "10 min", "2 min": "2 min", "20 min": "20 min", "5 min": "5 min",
    "Aucun de tes micros dans la fenêtre du SDR": "None of your mics in the SDR window",
    "Aucun modèle coché dans le labo": "No model ticked in the lab",
    "Aucun poste SDR en marche : « 🧪 Simuler (sans matériel) » sur le PC, ou ▶ dans le Récepteur.":
        "No SDR station running: « 🧪 Simulate (no hardware) » on the PC, or ▶ in the Receiver.",
    "Comme les exports de chaque logiciel. EazyRF : le format WWB, qu'EazyRF importe (Importer un scan dans EazyRF). WSM, Wisycom Manager, TTI · CSV : Excel…":
        "Like each software's own exports. EazyRF: the WWB format, which EazyRF imports (Import a scan in EazyRF). WSM, Wisycom Manager, TTI · CSV: Excel…",
    "EazyRF (.csv au format WWB, qu'EazyRF importe)": "EazyRF (.csv in WWB format, which EazyRF imports)",
    "EazyRF (.csv, format WWB)": "EazyRF (.csv, WWB format)",
    "EazyRF / Shure WWB : MHz, virgule, point décimal, sans en-tête": "EazyRF / Shure WWB: MHz, comma, decimal point, no header",
    "EazyRF importe les scans au format WWB (« 470.000,-104.5 ») : ce choix règle tout pour lui.":
        "EazyRF imports scans in WWB format (« 470.000,-104.5 »): this choice sets everything up for it.",
    "Le PC règle une RBW fine, balaye le temps choisi puis garde le scan sous ce lieu (les réglages sont remis ensuite).":
        "The PC sets a fine RBW, sweeps for the chosen time then keeps the scan under this place (settings are restored afterwards).",
    "Le labo en direct : niveau, spectre du son et stéréo de chaque modèle (lecture)":
        "The live lab: level, audio spectrum and stereo of each model (read-only)",
    "Le poste SDR est arrêté (▶ dans le Récepteur, ou 🧪 SDR démo).": "The SDR station is stopped (▶ in the Receiver, or 🧪 SDR demo).",
    "Le spectre en direct du SDR autour de A, tes micros ; toucher = écouter là":
        "The SDR's live spectrum around A, your mics; tap = listen there",
    "Lecture seule : les réglages du labo se font sur le PC (panneau « Labo · En direct »).":
        "Read-only: lab settings are made on the PC (« Lab · Live » panel).",
    "Niveau de chaque modèle (dBFS)": "Level of each model (dBFS)",
    "Pour :": "For:",
    "RBW 10 kHz (lent)": "RBW 10 kHz (slow)", "RBW 100 kHz (rapide)": "RBW 100 kHz (fast)",
    "RBW 30 kHz (conseillé)": "RBW 30 kHz (recommended)",
    "Spectre du son (20 Hz – 20 kHz)": "Audio spectrum (20 Hz – 20 kHz)",
    "Stéréo reçue : gauche / droite": "Received stereo: left / right",
    "Toucher le spectre = caler le récepteur A du PC à cet endroit (code PIN). Niveaux en dBFS (ce que reçoit le SDR).":
        "Tap the spectrum = tune the PC's receiver A there (PIN code). Levels in dBFS (what the SDR receives).",
    "— à la main (réglages ci-dessous) —": "— by hand (settings below) —",
    "■ Annuler": "■ Cancel", "🎧 A ici": "🎧 A here",
    "📏 Scan pour la coordination annulé (rien gardé).": "📏 Coordination scan cancelled (nothing kept).",
    "📏 Scan pour la coordination": "📏 Coordination scan",
    "▶ Lancer le scan": "▶ Start the scan",
    "Étiquette (facultatif)": "Label (optional)",
    "Indique le lieu du scan.": "Enter the place of the scan.",
    "Annuler le scan en cours ? Rien n’est gardé.": "Cancel the running scan? Nothing is kept.",
    "🧪 Labo · en direct": "🧪 Lab · live",
    "🧪 SDR démo (simulé)": "🧪 SDR demo (simulated)",
})
SAME_TEMPLATES += ["page web SDR / labo : {}"]
TEMPLATES.update({
    "📏 Scan pour la coordination lancé : {} · RBW {} kHz · {} min.": "📏 Coordination scan started: {} · RBW {} kHz · {} min.",
    "📏 Un scan pour la coordination est déjà en cours ({}).": "📏 A coordination scan is already running ({}).",
    "📱 A calé depuis le téléphone : {} MHz": "📱 A tuned from the phone: {} MHz",
})
EXACT.update({
    "📏 Scan pour la coordination lancé : {} · RBW {} kHz · {} min.": "📏 Coordination scan started: {} · RBW {} kHz · {} min.",
    "📏 Un scan pour la coordination est déjà en cours ({}).": "📏 A coordination scan is already running ({}).",
    "📱 A calé depuis le téléphone : {} MHz": "📱 A tuned from the phone: {} MHz"})
EXACT["📱 Le poste SDR est arrêté : rien à caler."] = "📱 The SDR station is stopped: nothing to tune."
WEB += [
    ('>Toucher le spectre = caler le récepteur A du PC à cet endroit (code PIN). Niveaux en dBFS (ce que reçoit le SDR).<', ">Tap the spectrum = tune the PC's receiver A there (PIN code). Levels in dBFS (what the SDR receives).<"),
    ('<div class="empty">Aucun de tes micros dans la fenêtre du SDR</div>', '<div class="empty">None of your mics in the SDR window</div>'),
    ('>🎧 A ici<', '>🎧 A here<'),
    ('" · 🧪 SDR démo (simulé)"', '" · 🧪 SDR demo (simulated)"'),
    ('alert("Code PIN incorrect.")', 'alert("Wrong PIN code.")'),
    ('alert("Refusé ("+r.status+")")', 'alert("Refused ("+r.status+")")'),
    ('<b>🧪 Labo · en direct</b>', '<b>🧪 Lab · live</b>'),
    ('<b>Niveau de chaque modèle (dBFS)</b>', '<b>Level of each model (dBFS)</b>'),
    ('<b>Spectre du son (20 Hz – 20 kHz)</b>', '<b>Audio spectrum (20 Hz – 20 kHz)</b>'),
    ('<b>Stéréo reçue : gauche / droite</b>', '<b>Received stereo: left / right</b>'),
    ('>Lecture seule : les réglages du labo se font sur le PC (panneau « Labo · En direct »).<', '>Read-only: lab settings are made on the PC (« Lab · Live » panel).<'),
    (' · crête ${', ' · peak ${'),
    (' · écart au son reçu ${', ' · gap to received sound ${'),
    ('<div class="empty">Aucun modèle coché dans le labo</div>', '<div class="empty">No model ticked in the lab</div>'),
]
EXACT.update({
    "📺 TNT": "📺 DTT", "TNT": "DTT",
    "Canaux TNT du lieu : lesquels sont occupés ici (mesurés, ou grisés à la main),\nmarqués sur le spectre ; émetteurs TNT proches (base ANFR, facultatif).":
        "DTT channels at the venue: which ones are busy here (measured, or greyed by hand),\nmarked on the spectrum; nearby DTT transmitters (ANFR database, optional).",
    "📡 SDR": "📡 SDR",
    "Essayer sans matériel": "Try without hardware", "Mon SDR": "My SDR", "Écouter et surveiller": "Listen and monitor",
    "Tester et mesurer": "Test and measure", "Disposition": "Layout",
    "🧪 SDR démo seul (sans matériel, avec du son)": "🧪 SDR demo only (no hardware, with sound)",
    "Pré-affichages SDR": "SDR presets",
    "Une disposition de départ des panneaux SDR ; ensuite, bouge tout comme tu veux.":
        "A starting layout of the SDR panels; then move everything as you like.",
})
EXACT.update({"📡 Panneaux SDR": "📡 SDR panels", "🧪 Panneaux du labo": "🧪 Lab panels"})
EXACT.update({
    "Choisir le son du micro écouté (SDR démo) ou envoyer un signal de test dans un vrai pack.":
        "Choose the sound of the mic being listened to (SDR demo) or send a test signal into a real pack.",
    "En direct = le son que le SDR démodule en ce moment sur le récepteur A (un vrai SDR, ou le SDR démo), recopié dans chaque modèle coché à gauche, sans rien enregistrer.":
        "Live = the sound the SDR is demodulating right now on receiver A (a real SDR, or the SDR demo), copied into each model ticked on the left, without recording anything.",
    "Le générateur audio : un son (sinus, balayage, voix, escalier de niveaux, WAV…) pour un micro du SDR démo, pour l'émission HackRF ou pour un vrai pack (sortie audio du PC -> entrée du pack).":
        "The audio generator: a sound (sine, sweep, voice, level staircase, WAV…) for an SDR demo mic, for HackRF transmission or for a real pack (PC audio output -> pack input).",
    "Pas de poste SDR en marche : allume le SDR démo (tes micros simulés, avec du son).":
        "No SDR station running: turns on the SDR demo (your mics simulated, with sound).",
    "aucun poste SDR en marche. Démarre-le (▶ dans le Récepteur) ou essaie sans matériel.":
        "no SDR station running. Start it (▶ in the Receiver) or try without hardware.",
    "ce que reçoit le SDR sur {} ({} MHz), passé à l'instant dans {} modèle(s) coché(s) à gauche":
        "what the SDR receives on {} ({} MHz), just passed through {} model(s) ticked on the left",
    "le poste SDR tourne mais aucun son n'arrive encore (récepteur A sur un micro FM ? squelch fermé ?).":
        "the SDR station is running but no sound is arriving yet (receiver A on an FM mic? squelch closed?).",
    "§Disposition": "§Layout", "§Essayer sans matériel": "§Try without hardware", "§Mon SDR": "§My SDR",
    "§Tester et mesurer": "§Test and measure", "§Écouter et surveiller": "§Listen and monitor",
    "⏳ EN ATTENTE DU SON": "⏳ WAITING FOR SOUND", "⏸ PAS DE DIRECT": "⏸ NOT LIVE", "● EN DIRECT": "● LIVE",
    "🧪 simulé (SDR démo)": "🧪 simulated (SDR demo)",
})
SAME_TEMPLATES += ["<span style='color:{}; font-size: 15px'>{}</span>",
                   "QFrame#lv_head {{ border: 1px solid {}; border-radius: 8px; background: {}; }}"]
EXACT.update({
    "Aucune (direct)": "None (live)", "Fort (15 points)": "Strong (15 points)", "Léger (3 points)": "Light (3 points)",
    "Moyen (7 points)": "Medium (7 points)", "Sur ~10 images": "Over ~10 frames", "Sur ~30 images": "Over ~30 frames",
    "Sur ~4 images": "Over ~4 frames", "≈ Moyenne d'une image à l'autre": "≈ Frame-to-frame average",
    "〰 Lissage": "〰 Smoothing", "〰 Lissage de la courbe": "〰 Curve smoothing",
    "La courbe bouge en douceur ; un signal bref compte moins. Sans effet sur une courbe qui défile dans le temps.":
        "The curve moves smoothly; a brief signal counts less. No effect on a curve that scrolls in time.",
    "Lissage et moyenne de la courbe, pour l'AFFICHAGE seulement : la détection, les alarmes et les exports gardent la mesure brute.\nLissage = moyenne glissante le long de l'axe (enlève le « poil ») ; moyenne = d'une image à l'autre (la courbe bouge en douceur, un signal bref compte moins).":
        "Curve smoothing and averaging, for DISPLAY only: detection, alarms and exports keep the raw measurement.\nSmoothing = moving average along the axis (removes the « fuzz »); average = from one frame to the next (the curve moves smoothly, a brief signal counts less).",
    "Moyenne glissante le long de l'axe : enlève le « poil », aplatit un peu les pics étroits.":
        "Moving average along the axis: removes the « fuzz », slightly flattens narrow peaks.",
    "Aucun": "None",
})
EXACT.update({
    "Arrête tous les postes SDR (plus de son, plus de mesure SDR). Le tinySA continue de surveiller.":
        "Stops all SDR stations (no more sound, no more SDR measurement). The tinySA keeps monitoring.",
    "Arrête tous les postes SDR : plus de son, plus de direct. Le tinySA continue.":
        "Stops all SDR stations: no more sound, no more live. The tinySA carries on.",
    "Aucun SDR en marche.": "No SDR running.",
    "Coupe le son du SDR partout (les mesures du labo continuent).": "Mutes the SDR sound everywhere (lab measurements carry on).",
    "Couper / remettre le son du SDR (partout : récepteur, labo, tous les postes).":
        "Mute / unmute the SDR sound (everywhere: receiver, lab, all stations).",
    "Couper / remettre le son du SDR, partout (récepteur, labo, tous les postes). Le SDR continue de mesurer.":
        "Mute / unmute the SDR sound, everywhere (receiver, lab, all stations). The SDR keeps measuring.",
    "⏳ Premier calcul en cours avec les réglages proposés… Ensuite, change le son, les compandeurs ou la panne, puis ▶ Calculer.":
        "⏳ First calculation running with the suggested settings… Then change the sound, the companders or the fault, and ▶ Calculate.",
    "■ SDR arrêté ({} poste(s)) : le tinySA continue de surveiller.": "■ SDR stopped ({} station(s)): the tinySA keeps monitoring.",
    "🔇 Couper le son": "🔇 Mute", "🔊 Remettre le son": "🔊 Unmute",
    "🔇 Son du SDR coupé (partout).": "🔇 SDR sound muted (everywhere).", "🔊 Son du SDR remis.": "🔊 SDR sound back on.",
    "■ Arrêter le SDR": "■ Stop the SDR",
})
SAME_TEMPLATES += ["1er calcul de la chaîne : {}", "1er calcul ({}) : {}"]
EXACT.update({
    "Trop fort": "Too strong",
    "Ligne violette : au-dessus, un signal est si fort qu'il peut saturer les récepteurs (ou le tinySA) : alarme « TROP FORT ». Réglable dans ⚙ Réglages › Seuils.":
        "Purple line: above it, a signal is so strong it can overload the receivers (or the tinySA): « TOO STRONG » alarm. Set in ⚙ Settings › Thresholds.",
    "⚙ Régler le seuil « trop fort »…": "⚙ Set the « too strong » threshold…",
    "Ne plus surveiller « trop fort »": "Stop watching « too strong »",
})
TEMPLATES.update({"⚠ Pas de tinySA reconnu (port {}) : branche-le en USB, ou ▶ Démarrer pour essayer ce port.":
                  "⚠ No tinySA recognised (port {}): plug it in over USB, or ▶ Start to try this port."})
EXACT["temps ↓"] = "time ↓"
TEMPLATES.update({"⚠ Pas de tinySA reconnu (port {})": "⚠ No tinySA recognised (port {})"})
EXACT.update({"Colonnes affichées": "Columns shown",
              "Clic droit : choisir les colonnes affichées (Max, Seuil, Occupation, Spectre…).":
                  "Right-click: choose the columns shown (Max, Threshold, Occupancy, Spectrum…)."})
EXACT.update({
    "Ta liste est vide": "Your list is empty",
    "Ajoute les fréquences de tes micros, ears et talkies : l'appli surveille chacune et t'alerte si quelqu'un vient dessus (ou si ton micro s'éteint).":
        "Add the frequencies of your mics, IEMs and walkie-talkies: the app watches each one and alerts you if someone comes onto it (or if your mic goes off).",
    "📥 Importer mon plan": "📥 Import my plan", "⌨ Taper mes fréquences": "⌨ Type my frequencies",
    "📡 Les prendre dans le scan": "📡 Take them from the scan",
    "Le fichier de ton logiciel de coordination : EazyRF, WWB, WSM, Wisycom, DPA, ou un tableau Excel / CSV.":
        "The file from your coordination software: EazyRF, WWB, WSM, Wisycom, DPA, or an Excel / CSV table.",
    "Colle ou tape « HF 1 606.500, HF 2 614.250… » : l'appli reconnaît les noms et les fréquences.":
        "Paste or type « HF 1 606.500, HF 2 614.250… »: the app recognises names and frequencies.",
    "Les signaux que le tinySA voit au-dessus d'un seuil (lance d'abord ▶ Démarrer quelques minutes).":
        "The signals the tinySA sees above a threshold (first run ▶ Start for a few minutes).",
})
EXACT.update({
    "📡 J'ai un SDR : afficher ses outils dans la barre du haut": "📡 I have an SDR: show its tools in the top bar",
    "SDR · Combiné · Labo et le menu « 📡 SDR ▾ » dans la barre du haut. Sans SDR, rien ne manque : le tinySA fait toute la surveillance.":
        "SDR · Combined · Lab and the « 📡 SDR ▾ » menu in the top bar. Without an SDR nothing is missing: the tinySA does all the monitoring.",
    "📡 Outils SDR affichés dans la barre du haut (SDR · Combiné · Labo, menu 📡 SDR ▾).":
        "📡 SDR tools shown in the top bar (SDR · Combined · Lab, 📡 SDR ▾ menu).",
    "📡 Outils SDR cachés de la barre du haut (toujours dans 🔌 Matériel › SDR).":
        "📡 SDR tools hidden from the top bar (still in 🔌 Hardware › SDR).",
})
EXACT["QFrame#empty_hint { background: %s; border: 1px solid %s; border-radius: 10px; }"] = "QFrame#empty_hint { background: %s; border: 1px solid %s; border-radius: 10px; }"
EXACT["Que montre ce graphe ? Ce qu'on peut en déduire, et ce qu'on ne peut PAS en déduire."] = \
    "What does this graph show? What you can deduce from it, and what you can NOT deduce."
# 8.2.1 : fiches des panneaux de base et lexique
EXACT.update({'📈 Spectre': '📈 Spectrum', "Une photo de la radio autour de toi : de gauche à droite les fréquences (en MHz), de bas en haut la force des signaux (en dBm : −100 = très faible, −30 = très fort). Le « tapis » qui frémit en bas, c'est le bruit de fond : il n'y a rien. Une bosse qui sort du tapis, c'est un émetteur. Sous le graphe, les bandeaux disent à quoi sert chaque morceau de fréquence (télévision, micros, téléphones…) et les numéros des canaux TV.": 'A snapshot of the radio around you: from left to right the frequencies (in MHz), from bottom to top the strength of the signals (in dBm: −100 = very weak, −30 = very strong). The « carpet » quivering at the bottom is the noise floor: nothing there. A bump rising out of the carpet is a transmitter. Under the graph, the strips say what each piece of spectrum is used for (television, mics, phones…) and the TV channel numbers.', 'Voir ce qui émet sur ton lieu, avant et pendant le show : tes micros (des pics étroits), la télévision (des plateaux larges de 8 MHz), un brouilleur qui passe, une intermodulation.': 'See what transmits at your venue, before and during the show: your mics (narrow peaks), television (wide 8 MHz plateaus), a passing jammer, an intermodulation.', 'La courbe bleue (Direct) = le dernier balayage. La courbe orange (Pics gardés) = le plus haut niveau vu depuis « Effacer les pics » : elle garde la trace des signaux brefs (talkie, émetteur qui passe).': 'The blue curve (Live) = the last sweep. The orange curve (Peaks kept) = the highest level seen since « Clear peaks »: it keeps a trace of brief signals (walkie-talkie, passing transmitter).', 'Les tirets rouges = le seuil « occupé » : au-dessus, une fréquence de ta liste passe en OCCUPÉ. Les traits de couleur verticaux = tes micros (vert OK, rouge problème…).': 'The red dashes = the « busy » threshold: above it, a frequency of your list goes BUSY. The coloured vertical lines = your mics (green OK, red problem…).', "Survole la courbe : la fréquence, le niveau et le canal TV s'affichent. Molette = zoom, glisser = se déplacer, « Vue » = choisir la bande.": 'Hover over the curve: frequency, level and TV channel are shown. Wheel = zoom, drag = move, « View » = choose the band.', "🎓 Aide à la lecture : des zones de niveau (bruit, micro loin, micro proche, trop fort) et des étiquettes posées sur ce que l'appli reconnaît (TNT, micro ?, tes micros, intermod probable).": '🎓 Reading help: level zones (noise, distant mic, nearby mic, too strong) and labels placed on what the app recognises (DTT, mic?, your mics, probable intermod).', 'La légende en haut à gauche est cliquable : chaque courbe y est expliquée.': 'The legend at the top left is clickable: each curve is explained there.', "Un tinySA n'est pas un récepteur de micro : il mesure de la puissance, il ne dit pas QUI émet. Les niveaux dépendent de l'antenne et de sa place : un même micro peut être à −50 à 2 m et à −85 derrière un mur.": "A tinySA is not a mic receiver: it measures power, it doesn't say WHO transmits. Levels depend on the antenna and where it is: the same mic can be at −50 at 2 m and at −85 behind a wall.", "🌊 Waterfall (chute d'eau)": '🌊 Waterfall', 'Le spectre dans le TEMPS : chaque ligne est un balayage, la plus récente en haut, les plus anciennes descendent. La couleur donne la force : sombre = rien, bleu / vert = faible, jaune / rouge = fort. Un micro allumé fait une ligne verticale continue ; un talkie fait des petits traits ; la télévision fait une large bande toujours là.': 'The spectrum over TIME: each line is a sweep, the newest at the top, older ones move down. Colour gives strength: dark = nothing, blue / green = weak, yellow / red = strong. A mic that is on makes a continuous vertical line; a walkie-talkie makes short dashes; television makes a wide band that is always there.', 'Voir ce que le spectre seul ne montre pas : les signaux qui vont et viennent (talkie, brouilleur par intermittence), un micro qui décroche, une fréquence qui bouge.': "See what the spectrum alone doesn't show: signals that come and go (walkie-talkie, intermittent jammer), a mic that drops out, a frequency that moves.", 'Regarde les colonnes : une colonne colorée continue = un émetteur fixe ; des pointillés = un émetteur intermittent.': 'Look at the columns: a continuous coloured column = a fixed transmitter; dots = an intermittent transmitter.', 'Le waterfall suit la bande affichée dans « Vue » (choisis une bande précise si tu en as plusieurs).': 'The waterfall follows the band shown in « View » (choose a specific band if you have several).', 'Couleurs : ⚙ Couleurs et thèmes (palette du waterfall).': 'Colours: ⚙ Colours and themes (waterfall palette).', 'Il ne remonte que quelques minutes (selon la vitesse de balayage). Pour revoir plus loin : 📊 Analyser › ⏪ Relecture.': 'It only goes back a few minutes (depending on sweep speed). To look further back: 📊 Analyse › ⏪ Replay.', '📋 Mes fréquences': '📋 My frequencies', "La liste de ce que tu surveilles : tes micros, ears, talkies… Une ligne par fréquence, avec son état en direct. Le « Statut » dit ce que tu attends d'elle : « doit émettre » (ton micro, il doit être là) ou « doit rester libre » (une réserve, personne ne doit y être).": 'The list of what you monitor: your mics, IEMs, walkie-talkies… One line per frequency, with its live state. The « Status » says what you expect from it: « must transmit » (your mic, it must be there) or « must stay free » (a reserve, nobody should be on it).', "Savoir d'un coup d'œil si tout va bien : la case Signal est verte quand c'est normal, rouge quand ça ne va pas (quelqu'un sur une réserve = CONFLIT, ton micro disparu = ABSENT).": "Know at a glance whether all is well: the Signal cell is green when things are normal, red when they aren't (someone on a reserve = CONFLICT, your mic gone = ABSENT).", 'Remplis-la : 📥 Importer ton plan (EazyRF, WWB, WSM…), ⌨ taper les fréquences, ou 📡 les prendre dans le scan.': 'Fill it: 📥 Import your plan (EazyRF, WWB, WSM…), ⌨ type the frequencies, or 📡 take them from the scan.', "Colonnes : Signal = ce que mesure l'appli ; Marge = de combien le signal dépasse le bruit (≥ 20 dB très bon). Clic droit sur l'en-tête : afficher d'autres colonnes (Max, Seuil, Occupation, canal TV).": 'Columns: Signal = what the app measures; Margin = how far the signal rises above the noise (≥ 20 dB very good). Right-click the header: show more columns (Max, Threshold, Occupancy, TV channel).', 'Clic droit sur une ligne : chasse au brouilleur, remplacer ce micro, éteint (je sais), seuil propre…': 'Right-click a line: jammer hunt, replace this mic, off (I know), own threshold…', 'Scène › Groupe : classe tes micros (facultatif) pour les retrouver, les filtrer et voir la Régie sur téléphone.': 'Stage › Group: sort your mics (optional) to find them, filter them and see the Control room view on a phone.', "L'état vient d'une mesure de puissance au tinySA : « OK » veut dire « il y a un signal à cette fréquence », pas « le son est bon ». Une fréquence hors des bandes balayées n'est pas surveillée (l'appli le dit).": 'The state comes from a power measurement by the tinySA: « OK » means « there is a signal on this frequency », not « the sound is good ». A frequency outside the swept bands is not monitored (the app says so).', '🔔 Alarmes': '🔔 Alarms', 'Ce qui demande ton attention, le plus grave en haut : CONFLIT (un signal sur une fréquence qui doit rester libre), ABSENT (ton micro ne se voit plus), TROP FORT (un signal qui peut saturer les récepteurs), tinySA perdu. Rouge = à acquitter, orange = acquittée mais toujours là.': 'What needs your attention, most serious first: CONFLICT (a signal on a frequency that must stay free), ABSENT (your mic is no longer seen), TOO STRONG (a signal that may overload the receivers), tinySA lost. Red = to acknowledge, orange = acknowledged but still there.', "Ne rien rater pendant le show, même sans regarder le spectre : un son, et le message sur ton téléphone si tu l'as réglé (📣 Alertes).": 'Miss nothing during the show, even without looking at the spectrum: a sound, and the message on your phone if you set it up (📣 Alerts).', 'Clique une alarme : sous la liste, ce qui est mesuré, ce que ça veut probablement dire, et quoi faire.': 'Click an alarm: under the list, what is measured, what it probably means, and what to do.', 'Clic droit : voir sur le spectre, 🆘 remplacer ce micro, 🔎 chasser le brouilleur, acquitter.': 'Right-click: see it on the spectrum, 🆘 replace this mic, 🔎 hunt the jammer, acknowledge.', "✔ Acquitter coupe le son mais garde l'alarme tant que le problème est là. 🔕 met le son en pause quelques minutes.": '✔ Acknowledge mutes the sound but keeps the alarm while the problem is there. 🔕 pauses the sound for a few minutes.', "Une alarme dit ce que le tinySA mesure, pas ce que le public entend : un micro ABSENT peut juste être éteint (💤 « Éteint (je sais) » pour le dire à l'appli).": 'An alarm says what the tinySA measures, not what the audience hears: an ABSENT mic may just be switched off (💤 « Off (I know) » to tell the app).', '📝 Journal': '📝 Log', "L'historique de tout ce qui s'est passé, ligne par ligne avec l'heure : occupé / libre, alarmes, réglages changés, fréquences remplacées. Il est aussi enregistré dans un fichier chaque jour.": 'The history of everything that happened, line by line with the time: busy / free, alarms, settings changed, frequencies replaced. It is also saved to a file every day.', 'Comprendre après coup : à quelle heure ça a décroché, combien de temps, est-ce que ça revient tous les soirs. Le rapport de show et le résumé de la nuit partent de là.': 'Understand afterwards: at what time it dropped out, for how long, does it come back every evening. The show report and the night summary start from here.', '📝 Quoi noter… : choisis ce que le journal garde (les petites occupations courtes sont regroupées).': '📝 What to log…: choose what the log keeps (short occupations are grouped).', "Clic droit sur une ligne : chasser à cette fréquence, d'où ça peut venir.": 'Right-click a line: hunt at this frequency, where can it come from.', '📊 Analyser : résumé de la nuit, perturbations qui reviennent, rapport.': '📊 Analyse: night summary, recurring disturbances, report.', "Le journal note ce que l'appli a vu : si la surveillance était arrêtée, il n'y a rien à ce moment-là.": 'The log notes what the app saw: if monitoring was stopped, there is nothing at that time.', '🧱 Mur de fréquences': '🧱 Frequency wall', "Une tuile par fréquence, en gros et en couleur, faite pour être lue de loin ou sur un 2ᵉ écran : le nom, l'état et le niveau.": 'One tile per frequency, big and in colour, made to be read from afar or on a 2nd screen: the name, the state and the level.', "Garder un œil sur tout le plan depuis la régie, ou le donner à quelqu'un qui n'utilise pas l'appli.": "Keep an eye on the whole plan from the control room, or hand it to someone who doesn't use the app.", '🗗 Détacher / ⛶ Plein écran / 🖥 Autre écran : le mettre où tu veux.': '🗗 Detach / ⛶ Full screen / 🖥 Other screen: put it where you want.', 'Taille des tuiles : auto (remplit), petite, moyenne, grande.': 'Tile size: auto (fills), small, medium, large.', 'Clic droit sur une tuile : 💤 éteint (je sais), remplacer, cacher du mur.': 'Right-click a tile: 💤 off (I know), replace, hide from the wall.', "Il montre la même chose que « Mes fréquences », en plus gros : pas d'autre mesure.": 'It shows the same as « My frequencies », bigger: no other measurement.', "Waterfall (chute d'eau)": 'Waterfall', 'Le spectre dans le temps : une ligne par balayage, la plus récente en haut, couleur = force. Un micro allumé fait une colonne continue, un talkie des petits traits, la télévision une large bande.': 'The spectrum over time: one line per sweep, the newest at the top, colour = strength. A mic that is on makes a continuous column, a walkie-talkie short dashes, television a wide band.', 'I / Q': 'I / Q', "Les deux « moitiés » d'un signal radio que reçoit un SDR : I (en phase) et Q (en quadrature, décalée d'un quart de tour). Ensemble, elles décrivent l'onde complètement (sa force ET sa position dans le cycle), ce qui permet de la démoduler. Sur un graphe : deux courbes qui ondulent.": 'The two « halves » of a radio signal received by an SDR: I (in phase) and Q (in quadrature, a quarter turn later). Together they describe the wave completely (its strength AND its position in the cycle), which makes it possible to demodulate it. On a graph: two wavy curves.', 'Constellation': 'Constellation', 'Le dessin de I contre Q, point par point. Une FM propre fait un CERCLE (la force ne change pas, seule la position tourne) ; un cercle flou ou épais = du bruit ; un nuage = signal trop faible ou brouillé. Pour un signal numérique, des « nuages de points » séparés.': "I plotted against Q, point by point. A clean FM makes a CIRCLE (the strength doesn't change, only the position turns); a blurred or thick circle = noise; a cloud = signal too weak or jammed. For a digital signal, separate « clouds of points ».", 'Marge (au-dessus du bruit)': 'Margin (above the noise)', 'De combien de dB un signal dépasse le bruit de fond autour de lui. ≥ 20 dB très bon, ≥ 10 correct, 6 à 10 juste, moins : noyé dans le bruit (le récepteur risque de décrocher).': 'How many dB a signal rises above the noise floor around it. ≥ 20 dB very good, ≥ 10 correct, 6 to 10 tight, less: drowned in the noise (the receiver may drop out).', 'Saturation': 'Overload (saturation)', "Un signal si fort qu'un appareil (récepteur, tinySA, SDR) ne suit plus : il fabrique de faux signaux (intermod) et les mesures deviennent fausses. Remède : atténuer (atténuateur, éloigner l'antenne).": 'A signal so strong that a device (receiver, tinySA, SDR) can no longer cope: it creates false signals (intermod) and measurements become wrong. Remedy: attenuate (attenuator, move the antenna away).', 'Compandeur': 'Compander', "Le duo compresseur (dans l'émetteur) / expanseur (dans le récepteur) des micros analogiques : il réduit le souffle. Chaque marque a le sien ; émetteur et récepteur doivent avoir le même, sinon le son « pompe ».": 'The compressor (in the transmitter) / expander (in the receiver) pair of analogue mics: it reduces hiss. Each brand has its own; transmitter and receiver must use the same one, otherwise the sound « pumps ».', 'Pilote (tonalité pilote)': 'Pilot (pilot tone)', "Un son inaudible (au-dessus de 20 kHz) que l'émetteur ajoute pour que le récepteur sache que c'est bien SON émetteur (et pas un brouilleur) : sans pilote, le récepteur coupe le son. En FM stéréo, le pilote 19 kHz annonce la stéréo.": 'An inaudible tone (above 20 kHz) that the transmitter adds so the receiver knows it really is ITS transmitter (and not a jammer): without the pilot, the receiver mutes. In stereo FM, the 19 kHz pilot announces stereo.', 'Désaccentuation': 'De-emphasis', "Le récepteur baisse les aigus que l'émetteur avait remontés (préaccentuation) : ça réduit le souffle. Les deux doivent avoir la même valeur (50 µs en Europe, 75 µs aux USA).": 'The receiver lowers the treble that the transmitter had boosted (pre-emphasis): it reduces hiss. Both must use the same value (50 µs in Europe, 75 µs in the USA).', 'Plateau (bloc plat)': 'Plateau (flat block)', 'Sur le spectre, une bosse large et plate (plusieurs MHz) : un signal numérique large, le plus souvent la TÉLÉVISION (8 MHz), ou un bloc Spectera / WMAS. Pas un micro.': 'On the spectrum, a wide flat bump (several MHz): a wide digital signal, most often TELEVISION (8 MHz), or a Spectera / WMAS block. Not a mic.'})
EXACT.update({
    "Aide à la lecture du spectre : zones de niveau (bruit de fond mesuré ici, micro loin,\nmicro proche, trop fort) et étiquettes sur ce que l'appli reconnaît (TNT, micro ?, tes\nmicros, intermod probable : clic dessus = l'explication). Ordres de grandeur, pas des seuils.":
        "Spectrum reading help: level zones (noise floor measured here, distant mic,\nnearby mic, too strong) and labels on what the app recognises (DTT, mic?, your\nmics, probable intermod: click it = the explanation). Orders of magnitude, not thresholds.",
    "Aide à la lecture du spectre : zones de niveau (bruit de fond mesuré ici, micro loin,\nmicro proche, trop fort) et étiquettes sur ce que l'appli reconnaît (TNT, micro ?, tes\nmicros, intermod probable : clic dessus = l'explication). Ordres de grandeur, pas des seuils.\n▾ : choisir ce qui s'affiche (couper les « micro ? », les zones, la TNT…).":
        "Spectrum reading help: level zones (noise floor measured here, distant mic,\nnearby mic, too strong) and labels on what the app recognises (DTT, mic?, your\nmics, probable intermod: click it = the explanation). Orders of magnitude, not thresholds.\n▾: choose what is shown (turn off the « mic? », the zones, DTT…).",
    "IM3 (2 émetteurs)": "IM3 (2 transmitters)", "IM3 (3 émetteurs)": "IM3 (3 transmitters)",
    "Pour vérifier : éteins un des émetteurs en cause ; si ce pic disparaît en même temps, c'est bien une intermod. Sinon, c'est un vrai émetteur qui tombe par hasard à cette fréquence.":
        "To check: switch off one of the transmitters involved; if this peak disappears at the same time, it really is an intermod. Otherwise it is a real transmitter that happens to fall on this frequency.",
    "Une coïncidence de fréquence n'est pas une preuve : c'est une piste à vérifier.":
        "A frequency coincidence is not proof: it is a lead to check.",
    "bruit de fond (mesuré ici)": "noise floor (measured here)", "micro ?": "mic?",
    "micro loin ou faible": "distant or weak mic", "micro proche": "nearby mic",
    "trop fort : risque de saturation": "too strong: overload risk",
    "⚡ Intermodulation probable": "⚡ Probable intermodulation", "⚡ intermod ?": "⚡ intermod?",
    "🎓 Aide à la lecture": "🎓 Reading help",
})
TEMPLATES.update({
    "Calcul : {}": "Calculation: {}",
    "Niveau du pic : {} dBm (plus faible que ses « parents », comme une vraie intermod).":
        "Peak level: {} dBm (weaker than its « parents », like a real intermod).",
    "Émetteurs en cause (les pics forts) : {} MHz": "Transmitters involved (the strong peaks): {} MHz",
    "⚡ Intermodulation PROBABLE à {} MHz ({})": "⚡ PROBABLE intermodulation at {} MHz ({})",
    "📺 TNT canal {}": "📺 DTT channel {}", "▭ bloc large {} MHz": "▭ wide block {} MHz",
})
SAME_TEMPLATES += ["{} + {} − {} = {} MHz", "2 × {} − {} = {} MHz"]
EXACT["aide à la lecture"] = "reading help"
for _k in ("Calcul : {}", "Niveau du pic : {} dBm (plus faible que ses « parents », comme une vraie intermod).",
           "Émetteurs en cause (les pics forts) : {} MHz", "⚡ Intermodulation PROBABLE à {} MHz ({})"):
    EXACT[_k] = TEMPLATES.pop(_k)
EXACT["🔎 Chercher"] = "🔎 Search"
EXACT["Micros sans signal"] = "Mics without signal"
TEMPLATES["{} micro(s) qui doivent émettre ne se voient pas ({}). Allume-les, vérifie l'antenne du tinySA, ou dis à l'appli qu'ils sont éteints exprès (clic droit › 💤 Éteint (je sais))."] = \
    "{} mic(s) that must transmit can't be seen ({}). Switch them on, check the tinySA antenna, or tell the app they are off on purpose (right-click › 💤 Off (I know))."
TEMPLATES["{} · {} avec signal · {} faible(s) · {} sans signal"] = "{} · {} with signal · {} weak · {} no signal"
EXACT.update({"sans signal": "no signal",
    "La petite barre au-dessus du spectre : à partir de quel niveau une fréquence est « occupée » ou « faible », et au bout de combien de temps un micro sans signal devient « ABSENT ».":
    "The small bar above the spectrum: from which level a frequency is “occupied” or “weak”, and after how long a mic with no signal becomes “ABSENT”."})
EXACT["Rien au-dessus du bruit à cette fréquence : pas de marge à mesurer."] = \
    "Nothing above the noise at this frequency: no margin to measure."
EXACT.update({
    "🔎 Trouver mon Pi": "🔎 Find my Pi", "Trouver mon Pi": "Find my Pi",
    "Cherche le relais sur ce réseau : d'abord tinysa-sac.local, puis chaque machine du\nréseau local sur le port 5025 (quelques secondes). Ce qui répond comme un tinySA est\najouté à la liste. Le Pi doit être allumé, sur le même Wi-Fi que ce PC, relais installé.":
        "Looks for the relay on this network: first tinysa-sac.local, then every machine on the\nlocal network on port 5025 (a few seconds). Whatever answers like a tinySA is\nadded to the list. The Pi must be on, on the same Wi-Fi as this PC, relay installed.",
    "🔎 Recherche du Pi sur le réseau ({} adresses)…": "🔎 Looking for the Pi on the network ({} addresses)…",
    "⚠ Recherche impossible : {}": "⚠ Search failed: {}", "Pi trouvé · {}": "Pi found · {}",
    "✔ {} relais tinySA trouvé(s) : {}. Choisis-le puis « Utiliser pour le 1er tinySA ».":
        "✔ {} tinySA relay(s) found: {}. Select it, then « Use for the 1st tinySA ».",
    "Des machines répondent sur le port 5025 ({}) mais pas comme un tinySA : le relais tourne-t-il, le tinySA est-il branché au Pi ?":
        "Machines answer on port 5025 ({}) but not like a tinySA: is the relay running, is the tinySA plugged into the Pi?",
    "Aucun Pi trouvé. Vérifie : le Pi est allumé (1 à 2 min au démarrage), sur le MÊME Wi-Fi que ce PC, le relais installé (install_pi.sh). Sinon, son adresse IP est dans la page de ta box / routeur : « ＋ Ajouter ».":
        "No Pi found. Check: the Pi is on (1 to 2 min to boot), on the SAME Wi-Fi as this PC, the relay installed (install_pi.sh). Otherwise its IP address is in your router's page: « ＋ Add ».",
})
EXACT.update({
    "▸ Options avancées (profils, rayées, scan, planning…)": "▸ Advanced options (profiles, struck-out, scan, planning…)",
    "▾ Options avancées (profils, rayées, scan, planning…)": "▾ Advanced options (profiles, struck-out, scan, planning…)",
    "Les réglages d'import déjà choisis pour toi : profils d'appareil, fréquences rayées, interférences, scan du document, planning d'après les horaires.":
        "Import settings already chosen for you: device profiles, struck-out frequencies, interference, the document's scan, planning from the times.",
})
EXACT.update({"🎤 Émetteur (le pack)": "🎤 Transmitter (the pack)", "📶 Dans l'air": "📶 Over the air",
              "📻 Récepteur": "📻 Receiver", "Compresseur": "Compressor", "Signal / bruit (C/N)": "Signal / noise (C/N)",
              "Expanseur": "Expander"})
# 8.2.1 : tutos SDR / labo, assistant
EXACT.update({"1. C'est quoi un SDR ?": '1. What is an SDR?', "Une radio branchée en USB (HackRF, SDRplay, RTL-SDR…) qui reçoit d'un coup quelques MHz, sans trou, et sait démoduler : tu ENTENDS un micro analogique. Le tinySA, lui, balaye large mais n'a pas de son.": 'A radio plugged in over USB (HackRF, SDRplay, RTL-SDR…) that receives a few MHz at once, with no gaps, and can demodulate: you HEAR an analogue mic. The tinySA sweeps wide but has no sound.', 'Le tinySA dit « il y a un signal ici » ; le SDR te fait écouter CE signal : ton micro, un talkie, un brouilleur.': 'The tinySA says « there is a signal here »; the SDR lets you listen to THAT signal: your mic, a walkie-talkie, a jammer.', "Les boutons Surveillance · SDR · Combiné · Labo en haut changent tout l'écran d'un clic. Sans SDR, ils sont cachés (🔌 Matériel › SDR › « J'ai un SDR »).": 'The Monitoring · SDR · Combined · Lab buttons at the top change the whole screen in one click. Without an SDR they are hidden (🔌 Hardware › SDR › « I have an SDR »).', "2. L'essayer sans matériel": '2. Try it without hardware', 'Le SDR démo fabrique les signaux de tes micros, avec du son (voix, musique, ton générateur).': 'The SDR demo makes up the signals of your mics, with sound (voice, music, your generator).', "Pour apprendre avant d'acheter ou avant le jour J.": 'To learn before buying or before the big day.', '« 📡 SDR ▾ » › 🧪 Tout simuler : tinySA démo + SDR démo, tout est marqué SIMULÉ.': '« 📡 SDR ▾ » › 🧪 Simulate everything: tinySA demo + SDR demo, everything is marked SIMULATED.', '3. Le Récepteur : écouter': '3. The Receiver: listening', "Le grand chiffre = la fréquence écoutée (récepteur A). Le cadran = sa force. Dessous : l'écoute (appareil, compandeur).": 'The big number = the frequency being listened to (receiver A). The dial = its strength. Below: listening settings (device, compander).', 'Choisir le bon appareil rend le son juste (le compandeur de la marque).': "Picking the right device makes the sound right (the brand's compander).", "Double-clic sur un micro de « Mes fréquences » : le SDR s'y cale. Molette sur un chiffre = le changer. Touches 1…9 du pavé = tes favoris.": 'Double-click a mic in « My frequencies »: the SDR tunes to it. Wheel on a digit = change it. Keypad keys 1…9 = your favourites.', '4. Couper le son, arrêter le SDR': '4. Mute the sound, stop the SDR', "Deux boutons en haut dès qu'un SDR tourne : 🔊 / 🔇 coupe le son PARTOUT, ■ arrête tous les postes SDR.": 'Two buttons at the top as soon as an SDR is running: 🔊 / 🔇 mutes the sound EVERYWHERE, ■ stops all SDR stations.', "Un son qui sort d'un coup, ça fait sursauter : on doit pouvoir couper vite, d'où qu'on soit.": 'Sound coming out all of a sudden is startling: you must be able to mute quickly, from anywhere.', '🔇 garde ton volume pour plus tard ; ■ laisse le tinySA surveiller.': '🔇 keeps your volume for later; ■ lets the tinySA keep monitoring.', '5. Brancher ton vrai SDR': '5. Plug in your real SDR', "L'assistant fait tout dans l'ordre : choisir le modèle, le trouver, régler le gain, écouter un micro, caler ses niveaux sur le tinySA.": 'The wizard does everything in order: choose the model, find it, set the gain, listen to a mic, align its levels with the tinySA.', 'Un gain mal réglé = un son saturé ou noyé dans le souffle.': 'A badly set gain = overloaded sound or sound drowned in hiss.', '« 📡 SDR ▾ » › 🔌 Premier branchement SDR.': '« 📡 SDR ▾ » › 🔌 First SDR connection.', '1. Le labo : à quoi ça sert': "1. The lab: what it's for", "Un banc d'essai : le même son passe dans un micro HF simulé (ou ton vrai SDR), et des graphes montrent chaque étape.": 'A test bench: the same sound goes through a simulated wireless mic (or your real SDR), and graphs show each step.', "Comprendre pourquoi un micro « pompe », souffle ou coupe, et quel compandeur choisir à l'écoute.": 'Understand why a mic « pumps », hisses or drops out, and which compander to choose by ear.', "Le bouton « Labo » en haut : l'écran ne montre plus que le labo ; « Surveillance » pour revenir.": 'The « Lab » button at the top: the screen shows only the lab; « Monitoring » to go back.', '2. ① Chaîne complète': '2. ① Full chain', "Le trajet d'un micro : 🎤 Émetteur (son, compresseur, FM) → 📶 dans l'air (bruit, panne) → 📻 Récepteur (expanseur). Les 7 graphes suivent cet ordre.": "A mic's path: 🎤 Transmitter (sound, compressor, FM) → 📶 over the air (noise, fault) → 📻 Receiver (expander). The 7 graphs follow this order.", "Voir ce qui change si l'émetteur et le récepteur n'ont pas le même compandeur, ou si le signal est faible.": "See what changes if the transmitter and receiver don't use the same compander, or if the signal is weak.", "Change un réglage, ▶ Calculer, puis 🔊 Entrée / 🔊 Sortie pour comparer à l'oreille. ❓ sur un graphe = ce qu'il montre.": 'Change a setting, ▶ Calculate, then 🔊 Input / 🔊 Output to compare by ear. ❓ on a graph = what it shows.', '3. ② Compandeurs': '3. ② Companders', 'Plusieurs compandeurs comparés sur le même son : transfert, transitoires, couleur (EQ), phase.': 'Several companders compared on the same sound: transfer, transients, colour (EQ), phase.', "Choisir le réglage d'écoute le plus proche de ton matériel.": 'Choose the listening setting closest to your gear.', 'Coche les modèles, ▶ Comparer ; « Rapport comparatif » écrit tout dans un fichier.': 'Tick the models, ▶ Compare; « Comparison report » writes everything to a file.', '4. ③ En direct': '4. ③ Live', "Le son que reçoit le SDR en ce moment, passé dans chaque modèle coché. Le bandeau du haut dit s'il arrive (● EN DIRECT), s'il attend, ou s'il n'y a pas de SDR.": 'The sound the SDR is receiving right now, passed through each ticked model. The banner at the top says whether it is arriving (● LIVE), waiting, or whether there is no SDR.', "Comparer à l'oreille et sur les courbes, sur un VRAI micro.": 'Compare by ear and on the curves, on a REAL mic.', '🎵 Générateur audio dans le bandeau : un son de test pour le micro ; 🔇 coupe le son.': '🎵 Audio generator in the banner: a test sound for the mic; 🔇 mutes the sound.', '5. ④ Modulations et ⑤ Pannes': '5. ④ Modulations and ⑤ Faults', '④ : à quoi ressemblent micro FM, talkie, porteuse, AM, numérique, TNT sur un spectre. ⑤ : des pannes simulées (brouilleur, coupure, saturation…) dans le SDR démo.': '④: what an FM mic, walkie-talkie, carrier, AM, digital and DTT look like on a spectrum. ⑤: simulated faults (jammer, dropout, overload…) in the SDR demo.', 'Reconnaître un signal sur le spectre, et voir une panne avant de la vivre.': 'Recognise a signal on the spectrum, and see a fault before living through it.', '④ se calcule tout seul ; ⑤ : choisis une panne, observe le direct.': '④ calculates by itself; ⑤: choose a fault, watch the live view.', '🧪 Tout simuler': '🧪 Simulate everything', '🔌 Premier branchement SDR': '🔌 First SDR connection', '🧪 Ouvrir le labo': '🧪 Open the lab', '🎵 Générateur audio': '🎵 Audio generator', '2. Brancher le tinySA': '2. Plug in the tinySA', '3. Mes micros': '3. My mics', '4. Scanner le lieu': '4. Scan the venue', '5. Les canaux TNT': '5. DTT channels', '6. Prêt pour le show': '6. Ready for the show', "Ajoute les signaux vus dans le scan (après l'étape 4).": 'Adds the signals seen in the scan (after step 4).', 'Code postal (75007) ou GPS (48.8584, 2.2945) — facultatif': 'Postcode (75007) or GPS (48.8584, 2.2945) — optional', 'Code postal du lieu :': 'Venue postcode:', "Des signaux simulés, pour découvrir l'appli sans matériel (marqué démo partout).": 'Simulated signals, to discover the app without hardware (marked demo everywhere).', 'Donne un nom au show, choisis le pays et tape le code postal du lieu (tout est dans la même fenêtre).': 'Name the show, choose the country and type the venue postcode (all in the same window).', "Sans tinySA, rien n'est mesuré. Il se branche en USB sur ce PC, ou sur un Raspberry Pi (le PC le joint alors par le réseau).": 'Without a tinySA nothing is measured. It plugs into this PC over USB, or into a Raspberry Pi (the PC then reaches it over the network).', 'USB : branche-le, allume-le, puis choisis-le dans la carte ① en haut (marqué « ✔ tinySA »). Raspberry Pi : « 🔎 Trouver mon Pi ». Pas de tinySA : essaie en démo.': 'USB: plug it in, switch it on, then choose it in card ① at the top (marked « ✔ tinySA »). Raspberry Pi: « 🔎 Find my Pi ». No tinySA: try the demo.', '📡 Le SDR : écouter tes micros': '📡 The SDR: listen to your mics', '🧪 Le labo : comprendre un micro HF': '🧪 The lab: understand a wireless mic', "Ce qu'un SDR ajoute au tinySA (entendre un micro, le voir sans trou), l'essayer sans matériel, brancher le sien, écouter, couper le son ou l'arrêter.": 'What an SDR adds to the tinySA (hear a mic, see it without gaps), try it without hardware, plug yours in, listen, mute or stop it.', "Le trajet d'un micro sans fil (compresseur, FM, air, expanseur), comparer les compandeurs, mesurer en direct, les modulations et les pannes, sans rien casser.": 'The path of a wireless mic (compressor, FM, air, expander), comparing companders, live measurement, modulations and faults, without breaking anything.', '✏ Nom, lieu, dates et pays du show…': '✏ Show name, venue, dates and country…', 'Le nom, le lieu (code postal), les dates et le pays du show (le pays règle la bande UHF et les canaux TV).': "The show's name, venue (postcode), dates and country (the country sets the UHF band and TV channels).", '🔄 USB : chercher les ports (puis choisis dans la carte ① en haut)': '🔄 USB: look for ports (then choose in card ① at the top)', "Relit les ports USB : le tinySA apparaît marqué « ✔ tinySA » dans la carte ① de l'accueil.": 'Re-reads the USB ports: the tinySA appears marked « ✔ tinySA » in card ① of the home bar.', '🌐 Mon tinySA est sur un Raspberry Pi : 🔎 le trouver…': '🌐 My tinySA is on a Raspberry Pi: 🔎 find it…', 'La fenêtre des adresses réseau, avec « 🔎 Trouver mon Pi » qui le cherche sur le Wi-Fi.': 'The network addresses window, with « 🔎 Find my Pi » which looks for it on the Wi-Fi.', "🧪 Je n'ai pas de tinySA : essayer en démo": '🧪 I have no tinySA: try the demo', 'Pas encore choisi': 'Not chosen yet'})
SAME_TEMPLATES += ['{} MHz   {}{}']
EXACT["Sert à trouver les émetteurs TNT proches (📺 Canaux TNT › Émetteurs proches)."] = "Used to find nearby DTT transmitters (📺 DTT channels › Nearby transmitters)."

# Wisycom (lecture des récepteurs MRK980 / MCR54, 12/2026)
EXACT.update({
    "Wisycom (MRK980, MRK16 / MCR54) · lecture seule": "Wisycom (MRK980, MRK16 / MCR54) · read-only",
    "🔎 Trouver mes Wisycom": "🔎 Find my Wisycom", "Trouver mes Wisycom": "Find my Wisycom",
    "Cherche les récepteurs Wisycom (MRK, MCR) sur le réseau de ce PC, comme Wisycom Manager,\n"
    "et les ajoute. Les ears MTK et les combineurs MAT ne sont pas lus.":
        "Looks for Wisycom receivers (MRK, MCR) on this PC's network, like Wisycom Manager,\n"
        "and adds them. MTK IEM transmitters and MAT combiners are not read.",
    "Recherche des Wisycom sur le réseau…": "Looking for Wisycom devices on the network…",
    "Aucun Wisycom trouvé : même réseau que les racks ? Pare-feu Windows (port UDP 65534) ? Wisycom Manager fermé ?":
        "No Wisycom found: same network as the racks? Windows firewall (UDP port 65534)? Wisycom Manager closed?",
    "pile faible": "low battery",
})
EXACT.update({
    "{} récepteur(s) Wisycom trouvé(s), {} ajouté(s).": "{} Wisycom receiver(s) found, {} added.",
    "Pas lus : {} (ears / combineurs).": "Not read: {} (IEMs / combiners).",
})
TEMPLATES.update({"AF {}": "AF {}"})

# 8.2.5 : ▾ de l'aide à la lecture, pile des récepteurs
EXACT.update({
    "Zones de niveau (bruit, micro loin, proche, trop fort)": "Level zones (noise, distant mic, nearby, too strong)",
    "📺 TNT et blocs larges": "📺 DTT and wide blocks",
    "« micro ? » : signaux qui ne sont pas dans ta liste": "« mic? »: signals that are not in your list",
    "⚡ Intermod probable": "⚡ Probable intermod",
    "🎓 Afficher l'aide à la lecture": "🎓 Show the reading help",
    "Ce qu'elle montre": "What it shows",
    "Nombre de « micro ? » au plus": "Maximum number of « mic? »",
    "Nombre d'intermod au plus": "Maximum number of intermods",
    "toutes": "all",
    "Apparence des étiquettes": "Label appearance",
    "Taille du texte": "Text size",
    "Petit": "Small",
    "Grand": "Large",
    "Fond sombre derrière le texte (plus lisible)": "Dark background behind the text (easier to read)",
    "↺ Revenir aux réglages d'origine": "↺ Back to default settings",
    "🎓 Aide à la lecture : réglages": "🎓 Reading help: settings",
    "Aide à la lecture : réglages": "Reading help: settings",
    "Ce que montre l'aide à la lecture (zones, TNT, « micro ? », intermod) et son apparence\n(taille du texte, opacité, fond). Même menu que le ▾ du bouton « Aide à la lecture ».": "What the reading help shows (zones, DTT, « mic? », intermod) and how it looks\n(text size, opacity, background). Same menu as the ▾ of the « Reading help » button.",
    "aucun": "none", "tous": "all",
})
TEMPLATES.update({"<div style='font-size:15px; font-weight:{}'>{}{}</div>": "<div style='font-size:15px; font-weight:{}'>{}{}</div>",
                  "<div style='font-size:{}px;font-weight:{}'>{}{}</div>": "<div style='font-size:{}px;font-weight:{}'>{}{}</div>"})

# 8.2.6 : test « débutant »
EXACT.update({
    "Niveaux et détection": "Levels and detection",
    "✖ Quitter le mode Show": "✖ Exit Show mode",
    "Aucun micro à afficher : ta liste est vide, ou tout est en pause.":
        "No mic to show: your list is empty, or everything is paused.",
    "Ajoute tes micros dans « Mes fréquences » (Échap pour revenir), puis ▶ Démarrer.":
        "Add your mics in « My frequencies » (Esc to go back), then ▶ Start.",
    "Aucun micro à afficher : ta liste est vide, ou tout est en pause.\nAjoute tes micros dans « Mes fréquences » (Échap pour "
    "revenir), puis ▶ Démarrer.":
        "No mic to show: your list is empty, or everything is paused.\nAdd your mics in « My frequencies » (Esc to go back), "
        "then ▶ Start.",
    "Aucun port ne ressemble à un tinySA. Branche-le en USB et allume-le, ou ▶ Démarrer pour essayer ce port quand même. "
    "Sans tinySA : 🧪 Simuler.":
        "No port looks like a tinySA. Plug it in over USB and switch it on, or ▶ Start to try this port anyway. "
        "Without a tinySA: 🧪 Simulate.",
})
TEMPLATES.update({
    "Essai du port {} : enregistrement de session proposé quand le tinySA sera reconnu.":
        "Trying port {}: session recording will be offered once the tinySA is recognised.",
})
EXACT.update({
    "🧪 Écran étroit : on reste sur la Surveillance (tinySA). Le SDR simulé tourne aussi : clique « SDR » ou « Combiné » en "
    "haut pour le voir.":
        "🧪 Narrow screen: staying on Monitoring (tinySA). The simulated SDR is running too: click « SDR » or « Combined » "
        "at the top to see it.",
})

# 8.2.6 : préampli (LNA) — Auto, bande par bande, test avec / sans, alerte
EXACT.update({
    "Auto (coupé si un signal est trop fort)": "Auto (off when a signal is too strong)",
    "ON (toujours)": "ON (always)",
    "OFF (jamais)": "OFF (never)",
    "Inchangé (réglage du tinySA)": "Unchanged (tinySA's own setting)",
    "Comme le réglage général": "Same as the general setting",
    "LNA": "LNA",
    "LNA ⚠": "LNA ⚠",
    "LNA ON": "LNA ON",
    "LNA OFF": "LNA OFF",
    "en marche": "on",
    "coupé": "off",
    "mixte": "mixed",
    "ON": "ON",
    "OFF": "OFF",
    "inchangé (réglage du tinySA)": "unchanged (tinySA's own setting)",
    "pas encore mesuré": "not measured yet",
    "pas encore essayé": "not tried yet",
    "Préampli (LNA) du tinySA": "tinySA preamp (LNA)",
    "Bande par bande": "Band by band",
    "🔬 Tester le LNA ici (avec / sans)…": "🔬 Test the LNA here (with / without)…",
    "Deux balayages de chaque bande, LNA coupé puis allumé, comparés : utile, sans intérêt ou saturé (faux signaux).":
        "Two sweeps of each band, LNA off then on, compared: useful, pointless or overloaded (false signals).",
    "❓ C'est quoi le LNA ?": "❓ What is the LNA?",
    "Préampli (LNA)": "Preamp (LNA)",
    "LNA en Auto": "LNA on Auto",
    "Couper le LNA": "Turn the LNA off",
    "🔬 Tester le préampli (LNA)": "🔬 Test the preamp (LNA)",
    "Le tinySA balaye chaque bande deux fois : SANS puis AVEC le LNA. Un vrai signal garde le même "
    "niveau ; seul le bruit de fond doit baisser. Des pics qui n'existent qu'avec le LNA, ou un bruit qui monte, "
    "veulent dire qu'il SATURE (émetteur trop proche).":
        "The tinySA sweeps each band twice: WITHOUT then WITH the LNA. A real signal keeps the same "
        "level; only the noise floor should drop. Peaks that only exist with the LNA, or a rising noise floor, mean "
        "it is OVERLOADING (transmitter too close).",
    "LNA · test": "LNA · test",
    "Bande :": "Band:",
    "Quelle bande tester (toutes : un peu plus long).": "Which band to test (all: a bit longer).",
    "🔬 Lancer le test": "🔬 Run the test",
    "Deux balayages par bande (sans / avec LNA). La surveillance continue ensuite.":
        "Two sweeps per band (without / with LNA). Monitoring carries on afterwards.",
    "Bande": "Band",
    "Verdict": "Verdict",
    "Bruit sans → avec": "Noise without → with",
    "Faux signaux": "False signals",
    "Conseil": "Advice",
    "Choisis une ligne pour voir les deux balayages.": "Pick a row to see both sweeps.",
    "sans LNA": "without LNA",
    "faux signal (créé par le LNA)": "false signal (created by the LNA)",
    "avec LNA": "with LNA",
    "Appliquer le conseil": "Apply the advice",
    "Règle le LNA de la bande choisie comme conseillé.": "Sets the LNA of the chosen band as advised.",
    "Explication du préampli et des réglages Auto / bande par bande.":
        "Explanation of the preamp and of the Auto / band-by-band settings.",
    "Fermer": "Close",
    "Fermer cette fenêtre.": "Close this window.",
    "Toutes les bandes balayées": "All swept bands",
    "Quitte d'abord le 🔍 Zoom live : le test balaye les bandes entières.":
        "Leave 🔍 Live zoom first: the test sweeps whole bands.",
    "La surveillance démarre (le test passe par le tinySA)…": "Monitoring is starting (the test uses the tinySA)…",
    "Aucun tinySA ne balaye : ▶ Démarrer la surveillance d'abord.": "No tinySA is sweeping: ▶ Start monitoring first.",
    "🔬 Test en cours : deux balayages par bande (sans, puis avec le LNA)…":
        "🔬 Test running: two sweeps per band (without, then with the LNA)…",
    "Test impossible": "Test impossible",
    "test interrompu (réglage changé ou arrêt)": "test interrupted (setting changed or stop)",
    "✔ LNA utile ici": "✔ LNA useful here",
    "○ LNA sans intérêt ici": "○ LNA pointless here",
    "? À revérifier": "? Check again",
    "✕ Le LNA sature ici": "✕ The LNA overloads here",
    "Coupe le LNA sur cette bande (ou passe-le en Auto).": "Turn the LNA off on this band (or set it to Auto).",
    "Garde le LNA (en Auto : il se coupe tout seul si un émetteur s'approche).":
        "Keep the LNA (on Auto: it turns itself off if a transmitter comes close).",
    "Tu peux le couper : il n'apporte rien ici et il rend le tinySA plus fragile.":
        "You can turn it off: it brings nothing here and makes the tinySA more fragile.",
    "Refais le test (un signal a peut-être bougé entre les deux balayages).":
        "Run the test again (a signal may have changed between the two sweeps).",
    "Pas assez de points pour comparer.": "Not enough points to compare.",
    "Un ou deux écarts avec / sans LNA : peut-être un signal qui va et vient. Refais le test.":
        "One or two differences with / without LNA: maybe a signal coming and going. Run the test again.",
    "essai du LNA (comparaison avec le balayage sans LNA)": "trying the LNA (comparing with the sweep without LNA)",
    "LNA en marche (pas de saturation vue)": "LNA on (no overload seen)",
    "LNA coupé : ": "LNA off: ",
    "Le préampli (LNA) sature": "The preamp (LNA) is overloading",
    "Préampli (LNA) toujours en marche": "Preamp (LNA) always on",
    "En Auto, il se couperait tout seul près d'un émetteur fort. 🔬 Le test avec / sans LNA dit s'il aide ici.":
        "On Auto, it would turn itself off near a strong transmitter. 🔬 The with / without LNA test tells you whether "
        "it helps here.",
    "Coupe le préampli (LNA) si il est en marche (ou mets-le en Auto, bouton LNA du spectre), ajoute de "
    "l'atténuation, ou éloigne l'antenne de l'émetteur le plus fort (souvent un émetteur ears / un rack de "
    "récepteurs).":
        "Turn the preamp (LNA) off if it is on (or set it to Auto, LNA button of the spectrum), add attenuation, or "
        "move the antenna away from the strongest transmitter (often an IEM transmitter / a receiver rack).",
    "Préampli (LNA) du tinySA Ultra : rend visibles les signaux faibles, mais sature près\n"
    "d'un émetteur fort (faux signaux, bruit qui monte). Auto : coupé dès qu'un signal\n"
    "est trop fort, réessayé ensuite. Réglable bande par bande (bouton LNA du spectre).":
        "tinySA Ultra preamp (LNA): makes weak signals visible, but overloads near\n"
        "a strong transmitter (false signals, rising noise). Auto: off as soon as a signal\n"
        "is too strong, tried again later. Settable band by band (LNA button of the spectrum).",
    "Préampli (LNA) du tinySA : Auto / ON / OFF, bande par bande, et 🔬 test avec / sans LNA.\n"
    "Près d'un émetteur fort, le LNA fait saturer le tinySA : faux signaux, bruit qui monte.":
        "tinySA preamp (LNA): Auto / ON / OFF, band by band, and 🔬 with / without LNA test.\n"
        "Near a strong transmitter, the LNA overloads the tinySA: false signals, rising noise.",
    "Le LNA est un petit amplificateur à l'entrée du tinySA. Il fait baisser le bruit de fond (≈ 10 dB) : les "
    "signaux faibles (un micro loin, une réserve qui se fait polluer doucement) deviennent visibles.\n\n"
    "Revers : près d'un émetteur fort (ears, émetteur à quelques mètres, rack d'antennes), l'étage suivant du "
    "tinySA SATURE. Il fabrique alors lui-même de faux signaux (intermod interne) et son bruit de fond remonte : "
    "les mesures sont fausses.\n\n"
    "• Auto : le LNA est coupé dès qu'un signal dépasse environ −40 dBm, puis réessayé quand c'est calme, en "
    "comparant avec / sans (il n'est gardé que si rien ne sature).\n"
    "• Bande par bande : par exemple coupé sur l'UHF où sont tes émetteurs, allumé ailleurs.\n"
    "• 🔬 Tester : compare tout de suite deux balayages, sans puis avec le LNA, et te dit quoi faire.":
        "The LNA is a small amplifier at the tinySA input. It lowers the noise floor (≈ 10 dB): weak signals (a "
        "distant mic, a reserve slowly getting polluted) become visible.\n\n"
        "Downside: near a strong transmitter (IEM, a transmitter a few metres away, an antenna rack), the next stage "
        "of the tinySA OVERLOADS. It then makes false signals itself (internal intermod) and its noise floor rises: "
        "the measurements are wrong.\n\n"
        "• Auto: the LNA is turned off as soon as a signal exceeds about −40 dBm, then tried again when it is calm, "
        "comparing with / without (it is kept only if nothing overloads).\n"
        "• Band by band: for example off on the UHF band where your transmitters are, on elsewhere.\n"
        "• 🔬 Test: compares two sweeps right away, without then with the LNA, and tells you what to do.",
})
TEMPLATES.update({
    "Préampli (LNA) : {}": "Preamp (LNA): {}",
    "LNA sur « {} » : {}": "LNA on « {} »: {}",
    "LNA en Auto : {}": "LNA on Auto: {}",
    "{} · ⚠ signal à {} : le LNA sature": "{} · ⚠ signal at {}: the LNA overloads",
    "LNA Auto · {}": "LNA Auto · {}",
    "LNA · {}": "LNA · {}",
    "LNA de « {} » : {}": "LNA of « {} »: {}",
    "⚠ Le préampli (LNA) sature sur « {} » : signal à {} vers {} MHz. Le tinySA fabrique alors de faux signaux et son "
    "bruit monte.": "⚠ The preamp (LNA) is overloading on « {} »: signal at {} near {} MHz. The tinySA then makes false "
                    "signals and its noise rises.",
    "Test impossible : {}": "Test impossible: {}",
    "Test terminé : {} bande(s), {} où le LNA sature.": "Test done: {} band(s), {} where the LNA overloads.",
    "Appliquer : LNA {} sur cette bande": "Apply: LNA {} on this band",
    "🔬 Test du LNA : {}…": "🔬 LNA test: {}…",
    "{} → {} dBm": "{} → {} dBm",
    "{} ({} dBm à {} MHz)": "{} ({} dBm at {} MHz)",
    "Signal très fort avec le LNA : {} dBm (le tinySA sature vers {} dBm avec le LNA).":
        "Very strong signal with the LNA: {} dBm (the tinySA overloads around {} dBm with the LNA).",
    "{} faux signaux n'apparaissent qu'avec le LNA (intermod fabriquée par le tinySA).":
        "{} false signals only appear with the LNA (intermod made by the tinySA).",
    "Le bruit de fond MONTE avec le LNA ({} → {} dBm) : il devrait descendre.":
        "The noise floor RISES with the LNA ({} → {} dBm): it should drop.",
    "{} vrai(s) signal(aux) fort(s) changent de niveau avec le LNA (compression).":
        "{} real strong signal(s) change level with the LNA (compression).",
    "Bruit de fond {} dB plus bas avec le LNA, rien de faux : les signaux faibles se voient mieux.":
        "Noise floor {} dB lower with the LNA, nothing false: weak signals show better.",
    "Le bruit de fond ne baisse que de {} dB : le LNA n'apporte presque rien ici (le bruit vient de l'extérieur, pas "
    "du tinySA).": "The noise floor only drops by {} dB: the LNA brings almost nothing here (the noise comes from "
                   "outside, not from the tinySA).",
    "LNA coupé : signal à {} dBm à {} MHz (trop fort avec le LNA)":
        "LNA off: signal at {} dBm at {} MHz (too strong with the LNA)",
    "LNA coupé : signal à {} dBm à {} MHz (réessayé quand tout reste sous {} dBm)":
        "LNA off: signal at {} dBm at {} MHz (tried again when everything stays below {} dBm)",
    "LNA coupé : nouvel essai dans {} s": "LNA off: next try in {} s",
    "LNA en marche : bruit {} dB plus bas, rien de faux": "LNA on: noise {} dB lower, nothing false",
    "LNA en marche et signal trop fort : {}. Le tinySA fabrique de faux signaux et son bruit monte. Passe le LNA en "
    "Auto (il se coupe tout seul) ou coupe-le sur cette bande.":
        "LNA on and signal too strong: {}. The tinySA makes false signals and its noise rises. Set the LNA to Auto "
        "(it turns itself off) or turn it off on this band.",
})

for _k in ("Préampli (LNA) : {}", "LNA sur « {} » : {}", "LNA en Auto : {}", "{} · ⚠ signal à {} : le LNA sature",
           "LNA Auto · {}", "LNA · {}", "LNA de « {} » : {}", "Test impossible : {}",
           "Test terminé : {} bande(s), {} où le LNA sature.", "Appliquer : LNA {} sur cette bande",
           "⚠ Le préampli (LNA) sature sur « {} » : signal à {} vers {} MHz. Le tinySA fabrique alors de faux signaux et "
           "son bruit monte."):
    EXACT[_k] = TEMPLATES[_k]
EXACT.update({
    "Préampli (LNA)": "Preamp (LNA)",
    "Petit amplificateur à l'entrée du tinySA : le bruit de fond baisse (≈ 10 dB), les signaux faibles se voient. "
    "Près d'un émetteur fort, le tinySA sature avec lui (faux signaux, bruit qui monte). En Auto, l'appli le "
    "coupe toute seule ; bouton LNA du spectre, avec un 🔬 test avec / sans.":
        "Small amplifier at the tinySA input: the noise floor drops (≈ 10 dB), weak signals show. Near a strong "
        "transmitter, the tinySA overloads with it (false signals, rising noise). On Auto, the app turns it off by "
        "itself; LNA button of the spectrum, with a 🔬 with / without test.",
})

# 8.2.9 : fiabilisation (audit de la 8.2.8)
EXACT.update({
    "Pile : plusieurs canaux de récepteur sont sur cette fréquence et aucun ne porte le nom de ce micro "
    "(renomme le canal dans le récepteur ou le micro ici).":
        "Battery: several receiver channels are on this frequency and none has this mic's name "
        "(rename the channel in the receiver, or the mic here).",
    "Pile : le récepteur ne répond plus depuis plus de 10 s (réseau, alimentation ?) ; ancienne valeur cachée.":
        "Battery: the receiver has not answered for more than 10 s (network, power?); old value hidden.",
    "Pile : le récepteur répond mais ne donne pas de pile (micro éteint ou hors de portée).":
        "Battery: the receiver answers but gives no battery (mic off or out of range).",
    "■ Annuler le test": "■ Cancel the test",
    "presque fini…": "almost done…",
    "Test annulé. La surveillance continue.": "Test cancelled. Monitoring goes on.",
    "Recherche Wisycom": "Wisycom search",
})
_T829 = {
    "réglage gardé sur : {}": "setting kept on: {}",
    "⚠ Pas de réponse de : {} (débranché, ou balayage bloqué ?). Résultats des autres ci-dessous.":
        "⚠ No answer from: {} (unplugged, or sweep stuck?). Results of the others below.",
    "encore ≈ {} s": "about {} s left",
    "Recherche impossible : {} (carte réseau ? pare-feu Windows ?)": "Search impossible: {} (network card? Windows firewall?)",
}
EXACT.update(_T829)
TEMPLATES.update(_T829)

# 8.2.9 : choix de la carte réseau (page web / récepteurs)
EXACT.update({
    "« Toutes » = automatique. Le nom de la carte est retenu : si son adresse change, elle est retrouvée.":
        "“All” = automatic. The card's name is remembered: if its address changes, it is found again.",
    "Cartes réseau (Ethernet, Wi-Fi…)": "Network cards (Ethernet, Wi-Fi…)",
    "Interface réseau :": "Network interface:",
    "La carte réseau des récepteurs Wisycom / Shure / Sennheiser (par exemple l'Ethernet des racks) ; la recherche Wisycom part dessus.":
        "The network card of the Wisycom / Shure / Sennheiser receivers (for example the racks' Ethernet); the Wisycom search goes out on it.",
    "La carte réseau sur laquelle la page web est servie (par exemple le Wi-Fi des téléphones).":
        "The network card the web page is served on (for example the phones' Wi-Fi).",
    "Page web (téléphones) :": "Web page (phones):",
    "Récepteurs en réseau :": "Network receivers:",
    "Sur quelle carte réseau la page web est servie : par exemple le Wi-Fi pour les téléphones,\npendant que les récepteurs restent sur l'Ethernet. « Toutes » = toutes les cartes du PC.\nLe nom de la carte est retenu : si son adresse change, elle est retrouvée.":
        "Which network card the web page is served on: for example the Wi-Fi for the phones,\nwhile the receivers stay on the Ethernet. “All” = all the PC's cards.\nThe card's name is remembered: if its address changes, it is found again.",
    "Sur quelle carte réseau parler aux récepteurs et chercher les Wisycom : par exemple\nl'Ethernet des racks, pendant que la page web est sur le Wi-Fi. « Toutes » = automatique\n(la recherche Wisycom part alors sur chaque carte du PC).":
        "Which network card to talk to the receivers on and to search for Wisycom: for example\nthe racks' Ethernet, while the web page is on the Wi-Fi. “All” = automatic\n(the Wisycom search then goes out on each card of the PC).",
    "Toutes les interfaces (automatique)": "All interfaces (automatic)",
})
_T829b = {
    "Page web : interface « {} » absente, Windows choisit.": "Web page: interface “{}” missing, Windows chooses.",
    "Page web sur : {}": "Web page on: {}",
    "Récepteurs en réseau : interface « {} » absente, Windows choisit.": "Network receivers: interface “{}” missing, Windows chooses.",
    "Récepteurs en réseau sur : {}": "Network receivers on: {}",
    "Récepteurs sur : {}": "Receivers on: {}",
    "Réseau {}": "Network {}",
    "{} (absente)": "{} (missing)",
    "⚠ Interface « {} » absente (câble, Wi-Fi ?) : Windows choisit.": "⚠ Interface “{}” missing (cable, Wi-Fi?): Windows chooses.",
    "⚠ interface « {} » absente : page sur toutes les interfaces": "⚠ interface “{}” missing: page on all interfaces",
}
EXACT.update(_T829b)
TEMPLATES.update(_T829b)

# 8.2.10 : relais qui ne se fait plus voler le tinySA, causes de liaison perdue, import, LNA surveillé
EXACT.update({
    "ce PC n'a plus de chemin vers le Pi : Wi-Fi / câble réseau du PC coupé ou changé de réseau":
        "this PC no longer has a path to the Pi: the PC's Wi-Fi / network cable is down or it changed network",
    "le Pi répond mais le relais ne tourne pas (encore) : il démarre, ou le service est arrêté":
        "the Pi answers but the relay is not running (yet): it is starting, or the service is stopped",
    "le relais a fermé la liaison : un autre appareil a peut-être pris le tinySA (autre PC, autre appli), ou le relais / le Pi a redémarré":
        "the relay closed the link: another device may have taken the tinySA (other PC, other app), or the relay / "
        "the Pi restarted",
    "plus rien ne passe : Wi-Fi du Pi coupé, Pi éteint, ou tinySA figé":
        "nothing gets through any more: the Pi's Wi-Fi is down, the Pi is off, or the tinySA is frozen",
    "tinySA libre": "tinySA free",
    "vérification régulière du LNA (comparaison avec / sans)": "regular LNA check (with / without comparison)",
})
_T8210 = {
    "tinySA utilisé par {}": "tinySA used by {}",
    "utilisé par {}": "used by {}",
    "tinySA pris par un autre appareil ({})": "tinySA taken by another device ({})",
    "⚠ « {} » n'est ni « doit émettre » ni « doit rester libre » : aucune alarme pour ces fréquences, et le journal "
    "note chaque allumage / extinction (OCCUPÉ / Libre). Pour des micros qui servent pendant le show, choisis « {} » "
    "(doit émettre).":
        "⚠ “{}” is neither “must transmit” nor “must stay free”: no alarm for these frequencies, and the log notes "
        "every switch-on / switch-off (BUSY / Free). For mics used during the show, choose “{}” (must transmit).",
    "LNA coupé pour vérifier : le bruit de fond est monté de {} dB (émetteur fort, peut-être hors de la bande balayée ?)":
        "LNA off to check: the noise floor rose by {} dB (strong transmitter, maybe outside the scanned band?)",
    "LNA coupé pour vérifier : {} pics de plus qu'à l'essai (micros allumés, ou faux signaux ?)":
        "LNA off to check: {} more peaks than at the test (mics switched on, or false signals?)",
}
EXACT.update(_T8210)
TEMPLATES.update(_T8210)
