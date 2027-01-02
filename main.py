from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.graphics import Color, Rectangle

Window.size = (390, 844)
Window.clearcolor = (0.025, 0.035, 0.09, 1)
VERT = (0.72, 1, 0.48, 1)
VIOLET = (0.42, 0.22, 0.68, 1)
BLEU = (0.04, 0.09, 0.23, 1)
BLANC = (1, 1, 1, 1)
GRIS = (0.75, 0.78, 0.85, 1)


def ajouter_fond(ecran, couleur=(0.04, 0.06, 0.18, 1)):
    with ecran.canvas.before:
        Color(*couleur)
        ecran.fond = Rectangle(pos=ecran.pos,
                               size=ecran.size)
    ecran.bind(pos=lambda instance, value: setattr(ecran.fond, "pos", value),
               size=lambda instance, value: setattr(ecran.fond, "size", value))


def creer_titre(texte, taille=32):
    return Label(
        text=texte,
        font_size=dp(taille),
        bold=True,
        color=VERT,
        size_hint_y=None,
        height=dp(65)
    )


def creer_texte(texte, taille=18):
    return Label(
        text=texte,
        font_size=dp(taille),
        color=BLANC,
        halign="center",
        valign="middle",
        size_hint_y=None,
        height=dp(55)
    )


def creer_bouton(texte, fonction=None, couleur=VIOLET,
                 largeur=260, hauteur=60):

    bouton = Button(
        text=texte,
        font_size=dp(18),
        bold=True,
        color=BLANC,
        size_hint=(None, None),
        size=(dp(largeur), dp(hauteur)),
        background_normal="",
        background_down="",
        background_color=couleur
    )

    if fonction:
        bouton.bind(on_release=fonction)

    return bouton


def ajouter_logo(ecran):
    with ecran.canvas.before:
        Color(1, 1, 1, 0.25)
        ecran.logo_fond = Rectangle(source="ressources/images/logo.jpeg",
                                    pos=ecran.pos,
                                    size=ecran.size)
    ecran.bind(pos=lambda instance, valeur:
               setattr(ecran.logo_fond, "pos", valeur),
               size=lambda instance, valeur:
               setattr(ecran.logo_fond, "size", valeur))


def creer_barre_retour(ecran, destination):

    barre = BoxLayout(
        orientation="horizontal",
        size_hint_y=None,
        height=dp(55)
    )
    retour = creer_bouton(
        "RETOUR",
        lambda instance: setattr(
            ecran.manager, "current", destination
        ),
        couleur=(0.18, 0.20, 0.32, 1),
        largeur=130,
        hauteur=45
    )
    barre.add_widget(retour)
    return barre


class Accueil(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        ajouter_logo(self)

        page = FloatLayout()
        titre = Label(
            text="PUMP QUEST",
            font_size=dp(48),
            bold=True,
            color=VERT,
            outline_color=(0.55, 0.25, 0.85, 1),
            outline_width=dp(2),
            size_hint=(0.8, 0.2),
            pos_hint={"center_x": 0.5, "center_y": 0.72}
        )
        page.add_widget(titre)
        bouton = creer_bouton(
            "COMMENCER",
            self.ouvrir_identification,
            largeur=230,
            hauteur=70
        )
        bouton.pos_hint = {
            "right": 0.96,
            "y": 0.06
        }
        page.add_widget(bouton)
        self.add_widget(page)

    def ouvrir_identification(self, instance):
        self.manager.current = "identification"


class Identification(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        ajouter_logo(self)

        page = BoxLayout(
            orientation="vertical",
            padding=dp(35),
            spacing=dp(20)
        )
        page.add_widget(
            creer_barre_retour(self, "accueil")
        )
        page.add_widget(creer_titre("IDENTIFICATION"))
        page.add_widget(
            creer_texte("Bienvenue dans PumpQuest !")
        )
        page.add_widget(
            creer_texte("Entre ton nom de joueur :")
        )
        self.champ_nom = TextInput(
            hint_text="Nom du joueur",
            multiline=False,
            font_size=dp(22),
            size_hint=(0.7, None),
            height=dp(60),
            pos_hint={"center_x": 0.5}
        )
        page.add_widget(self.champ_nom)
        self.message = creer_texte("", 16)
        page.add_widget(self.message)

        continuer = creer_bouton(
            "CONTINUER",
            self.valider_nom
        )

        page.add_widget(continuer)
        self.add_widget(page)

    def valider_nom(self, instance):

        nom = self.champ_nom.text.strip()

        if not nom:
            self.message.text = "Veuillez entrer votre nom."
            return

        self.manager.get_screen("menu").nom_joueur = nom
        self.manager.current = "menu"


class MenuPrincipal(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        ajouter_fond(self, (0.03, 0.05, 0.18, 1))

        page = BoxLayout(
            orientation="vertical",
            padding=dp(30),
            spacing=dp(18)
        )

        self.bienvenue = creer_titre("MENU PRINCIPAL")

        page.add_widget(self.bienvenue)

        page.add_widget(
            creer_texte("Bienvenue dans l'univers de PumpQuest !")
        )
        jouer = creer_bouton(
            "JOUER",
            lambda instance: setattr(
                self.manager, "current", "choix_module"
            )
        )
        page.add_widget(jouer)
        profil = creer_bouton(
            "MON PROFIL",
            self.afficher_profil,
            couleur=(0.15, 0.35, 0.55, 1)
        )
        page.add_widget(profil)
        quitter = creer_bouton(
            "QUITTER",
            lambda instance: App.get_running_app().stop(),
            couleur=(0.55, 0.16, 0.24, 1)
        )
        page.add_widget(quitter)
        self.add_widget(page)
        self.nom_joueur = ""

    def on_pre_enter(self, *args):
        self.bienvenue.text = (
            "BIENVENUE " + self.nom_joueur.upper()
        )

    def afficher_profil(self, instance):
        self.bienvenue.text = (
            "Profil du joueur : " + self.nom_joueur
        )


class ChoixModule(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        ajouter_fond(self, (0.08, 0.04, 0.24, 1))

        page = BoxLayout(
            orientation="vertical",
            padding=dp(30),
            spacing=dp(20)
        )

        page.add_widget(
            creer_barre_retour(self, "menu")
        )

        page.add_widget(creer_titre("CHOIX DU MODULE"))

        page.add_widget(
            creer_texte(
                "Choisis le module auquel tu souhaites jouer."
            )
        )

        page.add_widget(
            creer_titre("MODULE 1", 25)
        )

        page.add_widget(
            creer_texte(
                "Construction et validation des automates finis."
            )
        )

        bouton1 = creer_bouton(
            "ACCEDER AU MODULE 1",
            lambda instance: setattr(
                self.manager, "current", "module1"
            )
        )
        page.add_widget(bouton1)
        page.add_widget(creer_titre("MODULE 2", 25))
        page.add_widget(
            creer_texte("Découverte du jeu du lemme de pompage.")
        )

        bouton2 = creer_bouton(
            "ACCEDER AU MODULE 2",
            lambda instance: setattr(self.manager, "current", "module2")
        )
        page.add_widget(bouton2)
        self.add_widget(page)


class Module1(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        ajouter_fond(self, (0.03, 0.07, 0.20, 1))
        page = BoxLayout(
            orientation="vertical",
            padding=dp(25),
            spacing=dp(15)
        )
        page.add_widget(
            creer_barre_retour(self, "choix_module")
        )
        page.add_widget(
            creer_titre("MODULE 1 : CONSTRUCTION D'AFD", 28)
        )
        page.add_widget(
            creer_texte(
                "Bienvenue dans le module de construction d'automates."
            )
        )
        page.add_widget(
            creer_texte("EXERCICE")
        )

        consigne = Label(
            text=(
                "La consigne de l'exercice sélectionné "
                "sera affichée dans cette zone."
            ),
            color=BLANC,
            font_size=dp(17),
            halign="center",
            valign="middle",
            size_hint=(1, 0.2)
        )

        page.add_widget(consigne)
        page.add_widget(
            creer_titre("ZONE DE CONSTRUCTION", 23)
        )
        zone = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            size_hint=(1, 0.35)
        )
        zone.add_widget(
            Label(
                text=(
                    "Espace réservé à la construction "
                    "de l'automate : états et transitions."
                ),
                color=GRIS,
                font_size=dp(18)
            )
        )

        page.add_widget(zone)
        bouton = creer_bouton(
            "VALIDER MON AUTOMATE",
            self.valider_automate
        )
        page.add_widget(bouton)
        self.add_widget(page)

    def valider_automate(self, instance):
        print("Validation de l'automate à connecter au moteur.")


class Module2(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        ajouter_fond(self, (0.13, 0.04, 0.20, 1))
        self.mode = "Local"
        self.joueur = 1

        page = BoxLayout(
            orientation="vertical",
            padding=dp(25),
            spacing=dp(15)
        )

        page.add_widget(
            creer_barre_retour(self, "choix_module")
        )

        page.add_widget(
            creer_titre("MODULE 2 : JEU DU LEMME DE POMPAGE", 27)
        )

        page.add_widget(
            creer_texte("Choisis le mode de jeu :")
        )

        modes = BoxLayout(
            orientation="horizontal",
            spacing=dp(20),
            size_hint_y=None,
            height=dp(65)
        )

        self.bouton_local = creer_bouton(
            "MODE LOCAL",
            lambda instance: self.choisir_mode("Local")
        )
        self.bouton_en_ligne = creer_bouton(
            "MODE EN LIGNE",
            lambda instance: self.choisir_mode("En ligne")
        )

        modes.add_widget(self.bouton_local)
        modes.add_widget(self.bouton_en_ligne)
        page.add_widget(modes)
        page.add_widget(creer_texte("Choisis ton joueur :"))
        joueurs = BoxLayout(
            orientation="horizontal",
            spacing=dp(25),
            size_hint_y=None,
            height=dp(85)
        )

        self.bouton_j1 = creer_bouton(
            "JOUEUR 1",
            lambda instance: self.choisir_joueur(1),
            largeur=250,
            hauteur=70
        )

        self.bouton_j2 = creer_bouton(
            "JOUEUR 2",
            lambda instance: self.choisir_joueur(2),
            largeur=250,
            hauteur=70
        )

        joueurs.add_widget(self.bouton_j1)
        joueurs.add_widget(self.bouton_j2)
        page.add_widget(joueurs)
        self.information = creer_texte(
            "Joueur 1 : Défenseur",
            18
        )
        page.add_widget(self.information)
        lancer = creer_bouton(
            "LANCER LA PARTIE",
            self.lancer_partie,
            largeur=280,
            hauteur=70
        )

        page.add_widget(lancer)
        self.add_widget(page)
        self.actualiser_selection()

    def choisir_mode(self, mode):
        self.mode = mode
        self.actualiser_selection()

    def choisir_joueur(self, numero):
        self.joueur = numero
        self.actualiser_selection()

    def actualiser_selection(self):
        self.bouton_local.background_color = (
            VERT if self.mode == "Local" else VIOLET
        )
        self.bouton_en_ligne.background_color = (
            VERT if self.mode == "En ligne" else VIOLET
        )
        self.bouton_j1.background_color = (
            VERT if self.joueur == 1 else VIOLET
        )
        self.bouton_j2.background_color = (
            VERT if self.joueur == 2 else VIOLET
        )

        if self.joueur == 1:
            self.information.text = ("Joueur 1 sélectionné : Défenseur")
        else:
            self.information.text = ("Joueur 2 sélectionné : Adversaire")

    def lancer_partie(self, instance):
        app = App.get_running_app()
        app.mode_jeu = self.mode
        app.numero_joueur = self.joueur
        self.manager.current = "jeu"


class JeuModule2(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        ajouter_fond(self, (0.02, 0.06, 0.15, 1))
        page = BoxLayout(
            orientation="vertical",
            padding=dp(25),
            spacing=dp(15)
        )

        page.add_widget(
            creer_barre_retour(self, "module2")
        )

        page.add_widget(
            creer_titre("PUMP QUEST - PARTIE EN COURS")
        )

        self.informations = creer_texte(
            "Préparation de la partie..."
        )

        page.add_widget(self.informations)

        page.add_widget(
            creer_titre("ZONE DE JEU", 25)
        )

        page.add_widget(
            Label(
                text=(
                    "La zone de jeu et les éléments "
                    "du lemme de pompage seront affichés ici."
                ),
                color=BLANC,
                font_size=dp(19),
                halign="center"
            )
        )

        quitter = creer_bouton(
            "RETOURNER AU MODULE 2",
            lambda instance: setattr(
                self.manager, "current", "module2"
            )
        )

        page.add_widget(quitter)
        self.add_widget(page)

    def on_pre_enter(self, *args):

        app = App.get_running_app()
        self.informations.text = (
            "Mode : " + app.mode_jeu +
            "     |     Joueur sélectionné : " +
            str(app.numero_joueur)
        )


class PumpQuestApp(App):

    mode_jeu = "Local"
    numero_joueur = 1

    def build(self):
        self.title = "PumpQuest"
        gestionnaire = ScreenManager()
        gestionnaire.add_widget(Accueil(name="accueil"))
        gestionnaire.add_widget(Identification(name="identification"))
        gestionnaire.add_widget(
            MenuPrincipal(name="menu")
        )
        gestionnaire.add_widget(
            ChoixModule(name="choix_module")
        )
        gestionnaire.add_widget(
            Module1(name="module1")
        )
        gestionnaire.add_widget(
            Module2(name="module2")
        )
        gestionnaire.add_widget(
            JeuModule2(name="jeu")
        )
        gestionnaire.current = "accueil"
        return gestionnaire


if __name__ == "__main__":
    PumpQuestApp().run()
