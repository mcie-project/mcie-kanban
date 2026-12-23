# -*- coding: utf-8 -*-
"""mcie-kanban : tests automatiques (python3 tests/test_app.py). Base temporaire, rien n'est modifié sur la machine."""
import http.client
import json
import os
import sys
import tempfile
import threading
import unittest
from pathlib import Path

TMP = tempfile.mkdtemp(prefix="mcie-test-")
os.environ["MCIE_DATA"], os.environ["MCIE_CONF"] = TMP + "/data", TMP + "/app.json"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "mcie-kanban"))
from mcsocle import core, server  # noqa: E402
from mcsocle.chargement import charger  # noqa: E402

MDP = "Un-Bon-Secret-2026"


class Client:
    def __init__(self, login=None, mdp=MDP):
        self.cookie, self.jeton = "", ""
        if login:
            c, r = self("POST", "/api/connexion", dict(login=login, mdp=mdp))
            assert c == 200 and r.get("ok"), (c, r)
            self.moi = self("GET", "/api/moi")[1]
            self.jeton = self.moi["csrf"]

    def __call__(self, m, chemin, corps=None, entetes=None, brut=False):
        cx = http.client.HTTPConnection("127.0.0.1", PORT, timeout=20)
        h = {"Content-Type": "application/json", "Cookie": self.cookie, "X-MCIE-Jeton": self.jeton}
        h.update(entetes or {})
        cx.request(m, chemin, corps if isinstance(corps, (bytes, type(None))) else json.dumps(corps), h)
        r = cx.getresponse()
        d = r.read()
        if r.getheader("Set-Cookie"):
            self.cookie = r.getheader("Set-Cookie").split(";")[0]
        self.entetes = r.headers
        cx.close()
        return r.status, d if brut else json.loads(d or b"null")

    def ok(self, *a, **k):
        c, r = self(*a, **k)
        assert c == 200, (a[:2], c, r)
        return r


def setUpModule():
    global PORT, A, SRV
    charger()
    core.initialiser()
    core.inserer("utilisateur", dict(login="admin", nom="Admin", profil="admin", actif=1, source="local", mdp_hash=core.hacher(MDP), mail="admin@test.example"))
    SRV = server.Serveur(("127.0.0.1", 0), server.Gestion)
    PORT = SRV.server_address[1]
    threading.Thread(target=SRV.serve_forever, daemon=True).start()
    A = Client("admin")
    for l, p in COMPTES:
        A.ok("POST", "/api/o/utilisateur", dict(login=l, nom=l.title(), profil=p, mdp=MDP, mail=l + "@test.example", actif=1))
    globals().update({l: Client(l) for l, _ in COMPTES})
    ID.update({r["login"]: r["id"] for r in core.tous("SELECT id,login FROM utilisateur")})


def tearDownModule():
    SRV.shutdown()


ID = {}


class Commun(unittest.TestCase):
    def test_anonyme(self):
        for u in ("/api/moi", "/api/o/utilisateur", "/api/param", "/api/document/1", "/api/admin/journal", "/api/notifs"):
            self.assertEqual(Client()("GET", u)[0], 401)

    def test_csrf(self):
        x = Client("admin")
        x.jeton = "faux"
        self.assertEqual(x("POST", "/api/notifs", {})[0], 403)

    def test_blocage(self):
        A.ok("POST", "/api/o/utilisateur", dict(login="bloque", nom="B", profil=COMPTES[-1][1], mdp=MDP))
        self.assertEqual([Client()("POST", "/api/connexion", dict(login="bloque", mdp="non"))[0] for _ in range(9)], [401] * 8 + [429])
        server.ECHECS.clear()

    def test_reserve_admin(self):
        u = globals()[COMPTES[-1][0]]
        for a in ("/api/param", "/api/admin/etat", "/api/admin/journal", "/api/admin/jetons", "/api/sauvegarde/x"):
            self.assertEqual(u("GET", a)[0], 403, a)
        self.assertEqual(u("PUT", "/api/o/utilisateur/%d" % ID[COMPTES[-1][0]], dict(profil="admin"))[0], 403)
        self.assertEqual(u("PUT", "/api/param", dict(organisation="x"))[0], 403)

    def test_dernier_admin(self):
        self.assertEqual(A("PUT", "/api/o/utilisateur/%d" % ID["admin"], dict(actif=0))[0], 400)

    def test_secrets(self):
        A.ok("PUT", "/api/param", dict(smtp_mdp="motsecret", smtp_hote="mail.test"))
        self.assertNotIn("motsecret", json.dumps(A.ok("GET", "/api/param")))
        self.assertNotIn("pbkdf2", json.dumps(A.ok("GET", "/api/o/utilisateur/%d" % ID["admin"])))
        A.ok("PUT", "/api/param", dict(smtp_hote="autre.test"))
        self.assertEqual(core.param("smtp_mdp"), "")

    def test_traversee(self):
        for u in ("/../mcsocle/core.py", "/%2e%2e/mcsocle/core.py", "/x/../../etc/passwd"):
            self.assertEqual(A("GET", u, brut=True)[0], 404)

    def test_listes(self):
        for k in A.moi["objets"]:
            for s in ("?q=a+b&tri=nom", "/csv", "?tri=x;--&f_nom='"):
                self.assertEqual(A("GET", "/api/o/%s%s" % (k, s), brut=True)[0], 200, k + s)
            self.assertEqual(A("GET", "/api/choix/" + k)[0], 200, k)
        for u in ("/api/admin/etat", "/api/admin/journal", "/api/admin/courriels", "/api/admin/jetons", "/api/recherche?q=a", "/api/compteurs"):
            self.assertEqual(A("GET", u)[0], 200, u)

    def test_sauvegarde(self):
        g = A.ok("POST", "/api/o/groupe", dict(nom="Avant"))["id"]
        n = core.sauvegarder()
        core.executer("UPDATE groupe SET nom='Après' WHERE id=?", g)
        core.restaurer(core.SAUV / n)
        self.assertEqual(core.val("SELECT nom FROM groupe WHERE id=?", g), "Avant")


COMPTES = [("chef", "chef"), ("membre", "utilisateur"), ("lecteur", "utilisateur"), ("autre", "utilisateur")]


class Kanban(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = chef.ok("POST", "/api/projets", dict(nom="Test"))["id"]
        for l, r in (("membre", "membre"), ("lecteur", "lecteur")):
            chef.ok("POST", "/api/projets/%d/membre" % cls.p, dict(utilisateur_id=ID[l], role=r))
        cls.cols = [c["id"] for c in chef.ok("GET", "/api/projets/%d" % cls.p)["colonnes"]]

    def tache(self, **k):
        return membre.ok("POST", "/api/projets/%d/tache" % self.p, dict(dict(titre="T"), **k))["id"]

    def test_droits(self):
        t = self.tache(titre="motsecret")
        for u in ("/api/projets/%d" % self.p, "/api/projets/%d/tableau" % self.p, "/api/taches/%d" % t, "/api/projets/%d/analyses" % self.p, "/api/projets/%d/activite" % self.p, "/api/taches?projet=%d" % self.p, "/api/taches/csv?projet=%d" % self.p):
            self.assertEqual(autre("GET", u)[0], 404, u)
            self.assertEqual(lecteur("GET", u, brut=True)[0], 200, u)
        self.assertEqual(autre.ok("GET", "/api/taches?q=motsecret"), [])
        self.assertEqual(autre.ok("GET", "/api/recherche?q=motsecret"), [])
        self.assertEqual(lecteur("PUT", "/api/taches/%d" % t, dict(titre="x"))[0], 403)
        self.assertEqual(lecteur("POST", "/api/projets/%d/tache" % self.p, dict(titre="x"))[0], 403)
        self.assertEqual(membre("POST", "/api/projets/%d/colonne" % self.p, dict(nom="x"))[0], 403)
        self.assertEqual(membre("POST", "/api/projets", dict(nom="x"))[0], 403)
        d = membre.ok("POST", "/api/document?objet=tache&id=%d&nom=a.txt" % t, b"abc")["id"]
        self.assertEqual(autre("GET", "/api/document/%d" % d)[0], 404)
        self.assertEqual(lecteur("DELETE", "/api/document/%d" % d)[0], 403)
        self.assertEqual(lecteur("GET", "/api/document/%d" % d, brut=True), (200, b"abc"))

    def test_deplacement_limite_automate(self):
        chef.ok("POST", "/api/projets/%d/colonne" % self.p, dict(id=self.cols[2], nom="En cours", limite=1))
        chef.ok("POST", "/api/projets/%d/automate" % self.p, dict(evenement="colonne", colonne_id=self.cols[2], action="moi"))
        chef.ok("POST", "/api/projets/%d/automate" % self.p, dict(evenement="colonne", colonne_id=self.cols[4], action="fermer"))
        a, b = self.tache(), self.tache()
        membre.ok("POST", "/api/taches/%d/deplacer" % a, dict(colonne_id=self.cols[2]))
        self.assertEqual(membre.ok("GET", "/api/taches/%d" % a)["responsable_id"], ID["membre"])
        self.assertEqual(membre("POST", "/api/taches/%d/deplacer" % b, dict(colonne_id=self.cols[2]))[0], 400)
        membre.ok("POST", "/api/taches/%d/deplacer" % a, dict(colonne_id=self.cols[4]))
        self.assertEqual(membre.ok("GET", "/api/taches/%d" % a)["ouverte"], 0)
        c, d = self.tache(titre="c"), self.tache(titre="d")
        membre.ok("POST", "/api/taches/%d/deplacer" % d, dict(avant=c))
        l = [t["id"] for t in membre.ok("GET", "/api/projets/%d/tableau" % self.p)["taches"]]
        self.assertLess(l.index(d), l.index(c))

    def test_colonne_d_un_autre_projet(self):
        p2 = chef.ok("POST", "/api/projets", dict(nom="Autre"))["id"]
        col = chef.ok("GET", "/api/projets/%d" % p2)["colonnes"][0]["id"]
        self.assertEqual(membre("POST", "/api/taches/%d/deplacer" % self.tache(), dict(colonne_id=col))[0], 400)
        self.assertEqual(chef("POST", "/api/projets/%d/colonne" % self.p, dict(id=col, nom="vol"))[0], 404)
        self.assertEqual(membre("PUT", "/api/taches/%d" % self.tache(), dict(responsable_id=ID["autre"]))[0], 400)

    def test_recherche(self):
        import datetime as dt
        hier = (dt.date.today() - dt.timedelta(1)).isoformat()
        t = self.tache(titre="Réseau à câbler", echeance=hier, couleur="rouge", etiquettes=["wifi"], responsable_id=ID["membre"], priorite=3)
        for q, n in (("responsable:moi echeance:retard", 1), ("reseau couleur:rouge", 1), ("etiquette:wifi priorite:urgente", 1), ("couleur:vert", 0), ("echeance:<" + hier, 0), ("echeance:<=" + hier + " responsable:moi", 1), ("#%d" % t, 1), ('colonne:"idees" responsable:moi couleur:rouge', 1), ("statut:ferme reseau", 0)):
            import urllib.parse
            self.assertEqual(len(membre.ok("GET", "/api/taches?q=" + urllib.parse.quote(q))), n, q)
        self.assertEqual(membre("GET", "/api/taches?q=echeance:zzz")[0], 400)

    def test_sous_taches_chrono_repetition(self):
        t = self.tache(titre="Répétée", echeance="2020-01-01", repetition="semaine")
        u = "/api/taches/%d/" % t
        membre.ok("POST", u + "sous", dict(titre="étape"))
        s = membre.ok("GET", u[:-1])["sous_taches"][0]
        membre.ok("POST", u + "sous", dict(id=s["id"], chrono=1))
        core.executer("UPDATE sous_tache SET chrono=chrono-7200 WHERE id=?", s["id"])
        membre.ok("POST", u + "sous", dict(id=s["id"], chrono=1))
        self.assertAlmostEqual(membre.ok("GET", u[:-1])["passe"], 2, 1)
        membre.ok("POST", u + "fermer")
        n = [x for x in membre.ok("GET", "/api/taches?q=repetee")]
        self.assertEqual((len(n), n[0]["sous"]), (1, 1))
        self.assertGreaterEqual(n[0]["echeance"], core.maintenant()[:10])

    def test_mention_et_commentaire(self):
        t = self.tache()
        membre.ok("POST", "/api/taches/%d/commentaire" % t, dict(texte="@lecteur regarde, @autre aussi"))
        self.assertTrue(any("cité" in n["texte"] for n in lecteur.ok("GET", "/api/notifs")))
        self.assertFalse(any("cité" in n["texte"] for n in autre.ok("GET", "/api/notifs")))
        c = membre.ok("GET", "/api/taches/%d" % t)["fil"][0]["id"]
        chef.ok("POST", "/api/taches/%d/commentaire" % t, dict(id=c, texte="corrigé"))

    def test_public(self):
        chef.ok("PUT", "/api/projets/%d" % self.p, dict(public=1))
        j = chef.ok("GET", "/api/projets/%d" % self.p)["jeton"]
        self.assertNotIn("jeton", membre.ok("GET", "/api/projets/%d" % self.p))
        r = Client().ok("GET", "/api/public/" + j)
        self.assertEqual(r["nom"], "Test")
        self.assertNotIn("responsable", json.dumps(r))
        chef.ok("PUT", "/api/projets/%d" % self.p, dict(public=0))
        self.assertEqual(Client()("GET", "/api/public/" + j)[0], 404)

    def test_import_csv(self):
        r = membre.ok("POST", "/api/projets/%d/import" % self.p, dict(texte="Titre;Colonne;Échéance;Étiquettes\nImportée;Prêt;24/12/2026;a,b\n;;;\n"))
        self.assertEqual(r["crees"], 1)
        t = membre.ok("GET", "/api/taches?q=importee")[0]
        self.assertEqual((t["colonne"], t["echeance"], t["etiquettes"]), ("Prêt", "2026-12-24", ["a", "b"]))

    def test_suppression(self):
        p = chef.ok("POST", "/api/projets", dict(nom="Jetable"))["id"]
        t = chef.ok("POST", "/api/projets/%d/tache" % p, dict(titre="x"))["id"]
        chef.ok("POST", "/api/document?objet=tache&id=%d&nom=a" % t, b"x")
        self.assertEqual(chef("DELETE", "/api/projets/%d" % p)[0], 400)
        chef.ok("PUT", "/api/projets/%d" % p, dict(archive=1))
        self.assertEqual(chef("POST", "/api/projets/%d/tache" % p, dict(titre="x"))[0], 400)
        chef.ok("DELETE", "/api/projets/%d" % p)
        self.assertEqual(core.val("SELECT count(*) FROM tache WHERE projet_id=?", p) + core.val("SELECT count(*) FROM document WHERE objet='tache' AND objet_id=?", t), 0)

    def test_rappel(self):
        from appli import api
        self.tache(titre="Bientôt", echeance=core.maintenant()[:10], responsable_id=ID["membre"])
        api.rappels()
        self.assertEqual(api.rappels(), "0 rappel(s)")
        self.assertTrue(any("Bientôt" in n["texte"] for n in membre.ok("GET", "/api/notifs")))


if __name__ == "__main__":
    unittest.main(verbosity=1)
