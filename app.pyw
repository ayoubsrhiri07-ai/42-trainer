"""Lance 42 Trainer comme un jeu : ecran de chargement, puis l'appli dans sa propre fenetre
(Chrome ou Edge sans onglets). Fermer la fenetre arrete tout."""
import ctypes
import os
import subprocess
import sys
import threading
import tkinter as tk
import webbrowser
from tkinter import messagebox

BG, TEXT, MUTED, LINE, ACCENT = "#070b12", "#e8eef7", "#8fa1b8", "#1b2433", "#19d3c5"
PROFILE = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "42-trainer", "fenetre")
state = {"pct": 5, "msg": "Démarrage…", "error": None, "closed": False, "manual": False}
page_seen = threading.Event()


def step(pct, msg):
    state.update(pct=pct, msg=msg)


def find_browser():
    roots = [os.environ.get(v) for v in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA")]
    for rel in (r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe"):
        for root in roots:
            if root and os.path.isfile(os.path.join(root, rel)):
                return os.path.join(root, rel)
    return None


def boot():
    try:
        step(15, "Chargement des cours et des exercices…")
        import engine
        import server

        class Handler(server.Handler):
            def do_GET(self):
                super().do_GET()
                if self.path.startswith("/api/state"):
                    page_seen.set()

        step(40, "Démarrage du serveur…")
        httpd, port = server.bind(Handler)
        if not port:
            raise RuntimeError("Aucun port libre pour démarrer le serveur.")
        if httpd:
            threading.Thread(target=httpd.serve_forever, daemon=True).start()
            step(60, "Préparation de gcc et de la moulinette…")
            gcc = engine.tools(server.get_cfg())["gcc"]
            if gcc:
                engine.build_runtime(gcc, engine.child_env(gcc))
        step(85, "Ouverture…")
        url = "http://localhost:%d" % port
        browser = find_browser()
        if not browser:
            webbrowser.open(url)
            state["manual"] = True
            step(100, "Ouvert dans ton navigateur. Ferme cette fenêtre pour arrêter.")
            return
        # Profil a part : sinon Chrome rend la main tout de suite et on ne sait pas quand la fenetre se ferme.
        window = subprocess.Popen([browser, "--app=" + url, "--user-data-dir=" + PROFILE, "--start-maximized",
                                   "--no-first-run", "--no-default-browser-check", "--disable-background-mode"])
        page_seen.wait(8 if httpd else 2)
        step(100, "C'est parti !")
        window.wait()
        if httpd:
            httpd.shutdown()
            server.store.lock.acquire()     # laisse finir une sauvegarde en cours avant de quitter
        state["closed"] = True
    except Exception as e:  # noqa
        state["error"] = "%s : %s" % (type(e).__name__, e)


def main():
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except (AttributeError, OSError):
        pass
    root = tk.Tk()
    root.title("42 Trainer")
    s = root.winfo_fpixels("1i") / 96
    w, h = int(520 * s), int(300 * s)
    root.geometry("%dx%d+%d+%d" % (w, h, (root.winfo_screenwidth() - w) // 2, (root.winfo_screenheight() - h) // 2))
    root.overrideredirect(True)
    root.attributes("-topmost", True)
    c = tk.Canvas(root, width=w, height=h, bg=BG, highlightthickness=1, highlightbackground=LINE)
    c.pack()
    mid, x0, x1, y = w // 2, 60 * s, w - 60 * s, 222 * s
    c.create_rectangle(mid - 46 * s, 46 * s, mid + 46 * s, 122 * s, fill=ACCENT, width=0)
    c.create_text(mid, 84 * s, text="42", fill="#04141a", font=("Consolas", int(-52 * s), "bold"))
    c.create_text(mid, 158 * s, text="Trainer", fill=TEXT, font=("Segoe UI", int(-30 * s), "bold"))
    c.create_rectangle(x0, y, x1, y + 8 * s, fill=LINE, width=0)
    bar = c.create_rectangle(x0, y, x0, y + 8 * s, fill=ACCENT, width=0)
    msg = c.create_text(mid, 254 * s, fill=MUTED, font=("Segoe UI", int(-14 * s)))
    shown = [0.0]

    def tick():
        if state["error"]:
            root.withdraw()
            messagebox.showerror("42 Trainer", "Le trainer n'a pas pu démarrer.\n\n" + state["error"])
            return root.destroy()
        if state["closed"]:
            return root.destroy()
        shown[0] += min(2.5, state["pct"] - shown[0])
        c.coords(bar, x0, y, x0 + (x1 - x0) * shown[0] / 100, y + 8 * s)
        c.itemconfig(msg, text=state["msg"])
        if shown[0] < 100:
            return root.after(16, tick)
        if state["manual"]:
            root.overrideredirect(False)    # rend la croix pour pouvoir arreter
            return None
        root.withdraw()
        return root.after(300, tick)

    threading.Thread(target=boot, daemon=True).start()
    tick()
    root.mainloop()


if __name__ == "__main__":
    main()
