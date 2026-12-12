"""Interface en ligne de commande : python -m reelkit <commande> …"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from .util import ErreurReelkit, ecrire_json, info, lire_json, verifier_ffmpeg

MODELE_STORYBOARD = {
    "source": "",
    "langue": "fr",
    "theme": "impact",
    "nom_sortie": "reel",
    "decoupe": {"supprimer_silences": True},
    "recadrage": {"mode": "auto"},
    "sous_titres": {"activer": True, "mots_cles": []},
    "montage": {},
    "zooms": [],
    "transitions": [],
    "graphiques": [],
    "medias": [],
    "sons": [],
    "etalonnage": {},
}


def _projet(p) -> tuple[Path, dict]:
    projet = Path(p).resolve()
    sb = lire_json(projet / "storyboard.json")
    return projet, sb


PROFIL = Path.home() / ".reelkit" / "profil.json"


def lire_profil() -> dict:
    return lire_json(PROFIL, {}) if PROFIL.exists() else {}


def _theme(projet, sb):
    from .themes import charger_theme, fusion
    prof = {} if sb.get("ignorer_profil") else lire_profil()
    nom = sb.get("theme") or prof.get("theme") or "impact"
    theme = charger_theme(nom, projet)
    if prof.get("reglages_theme"):
        theme = fusion(theme, prof["reglages_theme"])
    return theme


def cmd_nouveau(a):
    projet = Path(a.dossier).resolve()
    projet.mkdir(parents=True, exist_ok=True)
    if (projet / "storyboard.json").exists() and not a.forcer:
        raise ErreurReelkit("storyboard.json existe déjà (ajoutez --forcer pour écraser).")
    sb = dict(MODELE_STORYBOARD, source=str(Path(a.source).resolve()) if a.source else "",
              theme=a.theme, langue=a.langue)
    ecrire_json(projet / "storyboard.json", sb)
    print(f"Projet créé : {projet}")


def cmd_transcrire(a):
    from .montage import transcrire
    projet, sb = _projet(a.dossier)
    src = Path(sb["source"]) if Path(sb["source"]).is_absolute() else projet / sb["source"]
    transcrire(src, projet / "mots.json", a.langue or sb.get("langue"), a.modele)


def cmd_aligner(a):
    from .montage import aligner_texte, importer_srt
    projet, sb = _projet(a.dossier)
    if Path(a.texte).suffix.lower() in (".srt", ".vtt"):
        importer_srt(Path(a.texte), projet / "mots.json")
        return
    src = Path(sb["source"]) if Path(sb["source"]).is_absolute() else projet / sb["source"]
    texte = Path(a.texte).read_text(encoding="utf-8") if Path(a.texte).is_file() else a.texte
    aligner_texte(src, texte, projet / "mots.json")


def cmd_decouper(a):
    from .montage import decouper
    projet, sb = _projet(a.dossier)
    decouper(projet, sb, _theme(projet, sb))
    print((projet / "transcription_montage.txt").read_text(encoding="utf-8"))


def cmd_rendre(a):
    from .render import rendre
    projet, sb = _projet(a.dossier)
    if not (projet / ".cache" / "montage.mov").exists():
        cmd_decouper(a)
    print(rendre(projet, sb, _theme(projet, sb), a.brouillon))


def cmd_qa(a):
    from .qa import controler
    projet = Path(a.dossier).resolve()
    r = controler(projet, a.video)
    print(json.dumps(r, ensure_ascii=False, indent=2))
    if r["statut"] == "ERREUR":
        sys.exit(2)


def cmd_tout(a):
    cmd_decouper(a)
    cmd_rendre(a)
    cmd_qa(argparse.Namespace(dossier=a.dossier, video=None))


def cmd_themes(a):
    from .themes import lister_themes
    for t in lister_themes():
        print(f"- {t['nom']} : {t['description']}")


def cmd_echantillon(a):
    """Petit reel de démonstration d'un thème (pour un catalogue ou une page de vente)."""
    from .util import lancer
    dossier = Path(a.sortie).resolve()
    dossier.mkdir(parents=True, exist_ok=True)
    fond = dossier / "fond.mp4"
    lancer(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
            "gradients=s=1080x1920:c0=0x2b2d42:c1=0x8d99ae:c2=0x3a3f58:n=3:speed=0.02:d=8:r=30",
            "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "libx264",
            "-pix_fmt", "yuv420p", "-c:a", "aac", str(fond)])
    phrase = (a.texte or "Voici le thème que vous pouvez utiliser pour vos reels dès aujourd'hui").split()
    mots, t = [], 0.3
    for m in phrase:
        d = 0.18 + 0.045 * len(m)
        mots.append({"mot": m, "debut": round(t, 2), "fin": round(t + d, 2)})
        t += d + 0.06
    ecrire_json(dossier / "mots.json", {"mots": mots})
    sb = dict(MODELE_STORYBOARD, source=str(fond), theme=a.theme, nom_sortie=f"echantillon_{a.theme}",
              decoupe={"supprimer_silences": False},
              graphiques=[{"type": "accroche", "texte": f"Thème {a.theme}", "debut": 0.2, "fin": 2.6},
                          {"type": "chiffre", "valeur": 87, "suffixe": " %", "legende": "de rétention",
                           "debut": 3.0, "fin": 5.2},
                          {"type": "cta", "texte": "Abonne-toi", "debut": 5.6, "fin": 7.9},
                          {"type": "progression"}],
              transitions=[{"t": 2.9, "type": "flash"}, {"t": 5.5, "type": "zoom"}])
    ecrire_json(dossier / "storyboard.json", sb)
    cmd_tout(argparse.Namespace(dossier=str(dossier), brouillon=False))


def cmd_relecture(a):
    from .relecture import servir
    projet = Path(a.dossier).resolve()
    rendu = lire_json(projet / ".cache" / "rendu.json", {})
    video = Path(a.video or rendu.get("sortie") or projet / "out" / "reel.mp4")
    if not video.exists():
        raise ErreurReelkit(f"Vidéo introuvable : {video} (faites d'abord un rendu)")
    servir(projet, video, a.port, not a.sans_navigateur)


def cmd_notes(a):
    from .relecture import ecrire_notes, lire_notes
    projet = Path(a.dossier).resolve()
    notes = lire_notes(projet)
    if a.fait:
        for n in notes:
            if n["id"] in a.fait:
                n["statut"] = "fait"
        ecrire_notes(projet, notes)
    a_faire = [n for n in notes if n.get("statut") != "fait"]
    print(json.dumps({"a_faire": a_faire, "faites": len(notes) - len(a_faire)}, ensure_ascii=False, indent=2))


def cmd_profil(a):
    prof = lire_profil()
    if a.action == "definir":
        for kv in a.valeurs:
            cle, _, val = kv.partition("=")
            try:
                val = json.loads(val)
            except Exception:
                pass
            cur = prof
            parts = cle.split(".")
            for p in parts[:-1]:
                cur = cur.setdefault(p, {})
            cur[parts[-1]] = val
        ecrire_json(PROFIL, prof)
    elif a.action == "note":
        prof.setdefault("notes_gout", []).append(" ".join(a.valeurs))
        ecrire_json(PROFIL, prof)
    elif a.action == "effacer":
        if PROFIL.exists():
            PROFIL.unlink()
        prof = {}
    print(json.dumps(prof, ensure_ascii=False, indent=2) if prof else "Aucun profil enregistré.")


def cmd_verifier(a):
    verifier_ffmpeg()
    from .util import lancer, index_polices
    r = lancer(["ffmpeg", "-hide_banner", "-filters"])
    assert " ass " in r.stdout, "ffmpeg sans libass : réinstallez ffmpeg (brew install ffmpeg)"
    import cv2, numpy  # noqa
    try:
        import faster_whisper  # noqa
        fw = "ok"
    except ImportError:
        fw = "absent (transcription impossible)"
    print(f"ffmpeg + libass : ok\nOpenCV : {cv2.__version__}\nfaster-whisper : {fw}\n"
          f"Polices : {len(index_polices())} styles")


def main(argv=None):
    p = argparse.ArgumentParser(prog="reelkit", description="ReelKit Lite — fabrique de reels verticaux (FR/EN)")
    sp = p.add_subparsers(dest="cmd", required=True)

    s = sp.add_parser("nouveau", help="crée un projet")
    s.add_argument("dossier"); s.add_argument("--source"); s.add_argument("--theme", default="impact")
    s.add_argument("--langue", default="fr"); s.add_argument("--forcer", action="store_true")
    s.set_defaults(f=cmd_nouveau)

    s = sp.add_parser("transcrire", help="transcrit la vidéo source (mots horodatés)")
    s.add_argument("dossier"); s.add_argument("--modele", default="small"); s.add_argument("--langue")
    s.set_defaults(f=cmd_transcrire)

    s = sp.add_parser("aligner", help="cale un texte (.txt) ou importe des sous-titres (.srt/.vtt) sur la voix")
    s.add_argument("dossier"); s.add_argument("texte", help="fichier .txt ou texte entre guillemets")
    s.set_defaults(f=cmd_aligner)

    s = sp.add_parser("decouper", help="supprime les silences et recadre en 9:16")
    s.add_argument("dossier"); s.set_defaults(f=cmd_decouper)

    s = sp.add_parser("rendre", help="effets + sous-titres + graphiques + mixage")
    s.add_argument("dossier"); s.add_argument("--brouillon", action="store_true"); s.set_defaults(f=cmd_rendre)

    s = sp.add_parser("qa", help="contrôle qualité"); s.add_argument("dossier"); s.add_argument("--video")
    s.set_defaults(f=cmd_qa)

    s = sp.add_parser("tout", help="decouper + rendre + qa"); s.add_argument("dossier")
    s.add_argument("--brouillon", action="store_true"); s.set_defaults(f=cmd_tout)

    s = sp.add_parser("themes", help="liste les thèmes"); s.set_defaults(f=cmd_themes)

    s = sp.add_parser("echantillon", help="reel de démo d'un thème")
    s.add_argument("theme"); s.add_argument("--sortie", default="echantillons/demo"); s.add_argument("--texte")
    s.set_defaults(f=cmd_echantillon)

    s = sp.add_parser("relecture", help="ouvre la page de relecture (notes horodatées)")
    s.add_argument("dossier"); s.add_argument("--video"); s.add_argument("--port", type=int, default=4700)
    s.add_argument("--sans-navigateur", action="store_true"); s.set_defaults(f=cmd_relecture)

    s = sp.add_parser("notes", help="liste les notes de relecture à appliquer")
    s.add_argument("dossier"); s.add_argument("--fait", nargs="*", help="identifiants des notes appliquées")
    s.set_defaults(f=cmd_notes)

    s = sp.add_parser("profil", help="style personnel enregistré (~/.reelkit/profil.json)")
    s.add_argument("action", nargs="?", default="montrer", choices=["montrer", "definir", "note", "effacer"])
    s.add_argument("valeurs", nargs="*", help="cle=valeur (ex. theme=neon, reglages_theme.graphiques.accent=\"#E8743B\")")
    s.set_defaults(f=cmd_profil)

    s = sp.add_parser("verifier", help="vérifie l'installation"); s.set_defaults(f=cmd_verifier)

    a = p.parse_args(argv)
    try:
        verifier_ffmpeg()
        a.f(a)
    except ErreurReelkit as e:
        print(f"ERREUR : {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
