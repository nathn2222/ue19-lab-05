UE19 Lab 05 - Application JokeAPI
Application Python simple qui interroge l'API publique JokeAPI pour afficher des blagues aléatoires.

Fonctionnalités
Récupère une blague aléatoire depuis JokeAPI
Filtre automatique des blagues inappropriées (mode sécurisé)
Gestion des erreurs de connexion et timeout
Interface en ligne de commande
Conteneurisée avec Docker

Prérequis
Pour l'exécution locale
Python 3.8 ou supérieur
pip (gestionnaire de paquets Python)

Pour l'exécution avec Docker
Docker installé sur votre machine

Installation
Cloner le repository :
bashgit clone https://github.com/nathn222/ue19-lab-05.git
cd ue19-lab-05
Installer les dépendances :
bashpip install -r requirements.txt

Utilisation
Exécution locale
bashpython app.py

Exécution avec Docker
Construire l'image Docker :
bashdocker build -t joke-app .

Exécuter le conteneur :
bashdocker run --rm joke-app