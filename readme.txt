Explication du fonctionnement de l'outil RGPD & Data Leak Cleaner

Cet outil Python permet de contrôler la sécurité de tes données personnelles et de faciliter l'exercice de tes droits RGPD en cas de fuite de données.

Comment fonctionne le programme :

Lancement et vérification des dépendances :
Au démarrage, le script vérifie automatiquement si toutes les bibliothèques requises sont présentées sur ton système (requests, colorama, pyfiglet). Si une dépendance manque, le script l'installe tout seul.

Recherche de fuites de données :
Tu saisissez l'adresse e-mail que tu souhaites vérifier. Le programme interroge ensuite l'API publique de "XposedOrNot" pour vérifier si cet e-mail apparaît dans des bases de données piratées ou compromises publiées en ligne.

Identification des services et contacts DPO :
Si une ou plusieurs fuites sont détectées, le script croise la liste des sites impactés avec sa base de données interne. Cette base contient les adresses e-mail de contact des DPO (Délégués à la Protection des Données) de plus de 80 services populaires (gaming, réseaux sociaux, streaming, e-commerce, etc.).

Génération d'une demande d'effacement (Art. 17 RGPD) :
Pour chaque service identifié, le programme affiche le contact du DPO ainsi qu'un modèle de mail pré-rédigé conforme à l'article 17 du RGPD (droit à l'oubli). Tu n'as plus qu'à copier-coller le texte et l'envoyer pour demander la suppression définitive de tes informations.