"""202home : ReglagesSkill — le settings.json d'un skill ne se vide jamais en le relisant (voir ovos_workshop/skills/ovos.py)."""
import json
import os
import tempfile
import unittest

from ovos_workshop.skills.ovos import ReglagesSkill


class TestReglagesSkill(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.mkdtemp()
        self.chemin = os.path.join(self.dossier, "settings.json")
        with open(self.chemin, "w") as f:
            json.dump({"timer_sound": "minuterie.mp3", "home_automation_online": False}, f)

    def test_relecture_pendant_une_ecriture(self):
        r = ReglagesSkill(self.chemin, disable_lock=True)
        for contenu in ("", '{"timer_sound": "minu', "[1, 2]"):     # tronqué, à moitié écrit, pas un objet
            with open(self.chemin, "w") as f:
                f.write(contenu)
            r.reload()
            self.assertEqual(r["timer_sound"], "minuterie.mp3", contenu)
        r["home_automation_online"] = True
        r.store()                                                # l'écriture suivante ne perd plus rien
        with open(self.chemin) as f:
            self.assertEqual(json.load(f), {"timer_sound": "minuterie.mp3", "home_automation_online": True})

    def test_relecture_normale(self):
        r = ReglagesSkill(self.chemin, disable_lock=True)
        with open(self.chemin, "w") as f:
            json.dump({"timer_sound": "rappel.mp3"}, f)
        r.reload()
        self.assertEqual(dict(r), {"timer_sound": "rappel.mp3"})  # une clé retirée du fichier disparaît, comme avant


if __name__ == "__main__":
    unittest.main()
