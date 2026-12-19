# Sert le site du projet sur l'ordinateur, à une adresse « localhost » fiable : écoute à la fois sur 127.0.0.1 et sur
# ::1 (les deux adresses que le nom localhost peut désigner), jamais sur le réseau, et choisit un port libre sur les deux
# (un serveur resté ouvert sur le même port en IPv6 interceptait sinon le nom localhost et affichait un autre site).
# Usage (depuis la racine du projet) : python3 tools/serveur_local.py [dossier=.] [--port 4610] [--strict]
#   --port N   port souhaité (4610 par défaut) ; s'il est pris, le suivant libre est choisi (jusqu'à N + 200)
#   --strict   échoue au lieu de changer de port (pour une entrée .claude/launch.json qui attend un port fixe)
# Affiche l'adresse à donner à l'utilisateur à la livraison : http://localhost:<port>/
# Lancer en arrière-plan ; Ctrl+C ou fin du processus pour l'arrêter. Aucune dépendance (bibliothèque standard).
import functools, http.server, socket, socketserver, sys, threading

args = [a for a in sys.argv[1:]]
strict = '--strict' in args
port = 4610
if '--port' in args:
    port = int(args[args.index('--port') + 1])
rest = [a for i, a in enumerate(args) if not a.startswith('--') and (i == 0 or args[i - 1] != '--port')]
dossier = rest[0] if rest else '.'


def libre(p):
    for fam, hote in ((socket.AF_INET, '127.0.0.1'), (socket.AF_INET6, '::1')):
        s = socket.socket(fam, socket.SOCK_STREAM)
        try:
            if fam == socket.AF_INET6:
                s.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 1)
            s.bind((hote, p))
        except OSError:
            return False
        finally:
            s.close()
    return True


essai = port
while not libre(essai):
    if strict or essai >= port + 200:
        sys.exit(f"Port {essai} déjà pris (en IPv4 ou en IPv6) : choisir un autre port avec --port.")
    essai += 1
port = essai


class Serveur(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


class Serveur6(Serveur):
    address_family = socket.AF_INET6

    def server_bind(self):
        self.socket.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 1)
        super().server_bind()


class Silencieux(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


Gestion = functools.partial(Silencieux, directory=dossier)
serveurs = [Serveur(('127.0.0.1', port), Gestion)]
try:
    serveurs.append(Serveur6(('::1', port), Gestion))
except OSError:
    pass   # machine sans IPv6 : localhost ne désigne alors que 127.0.0.1
for s in serveurs[1:]:
    threading.Thread(target=s.serve_forever, daemon=True).start()
print(f"Site servi : http://localhost:{port}/", flush=True)
try:
    serveurs[0].serve_forever()
except KeyboardInterrupt:
    pass
