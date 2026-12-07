<div align="center">

# Réseaux informatiques — Exercices

**Des fondamentaux au projet de synthèse : calculs, analyses, études de cas et travaux pratiques**

*Packet Tracer, Cisco IOS, Linux et Windows · Mis à jour en novembre 2026*

</div>

---

## Outils

| Ressource | Lien |
| --- | --- |
| Cours | [reseaux-informatiques](/language/system/reseaux-informatiques) |
| Corrections | [Corrigés de réseaux informatiques](/language/solutions/reseaux-informatiques) |

---

## Organisation

Les exercices sont rangés par thème dans neuf onglets numérotés de 01 à 09. Chaque thème a son équivalent, avec le même numéro et les mêmes titres, dans la page des [corrections](/language/solutions/reseaux-informatiques). Les corrections ne figurent jamais dans les énoncés. Chaque exercice est numéroté `NN.k` (thème, puis rang), ce qui permet de retrouver immédiatement sa correction.

| Niveau | Public visé | Contenu typique |
| --- | --- | --- |
| Débutant | Première lecture du cours | Vocabulaire, conversions, QCM, lecture de sorties de commandes |
| Intermédiaire | Cours assimilé | Calculs de sous-réseaux, tables de routage, configuration de VLAN et de NAT, analyse de captures |
| Avancé | Préparation à la pratique professionnelle | VLSM complet, études de cas de dépannage, projet de synthèse |

| Type d'activité | Thèmes |
| --- | --- |
| Questions de compréhension et QCM | 01, 05, 07 |
| Calculs IPv4 et subnetting | 03, 04 |
| Analyse de topologies et de protocoles | 01, 02, 05, 06 |
| Études de cas et dépannage | 02, 05, 06, 08 |
| Travaux pratiques Packet Tracer et commandes réelles | 09 (et configurations des thèmes 06 et 07) |

> **Conseil.** Lisez la section du cours indiquée au début de chaque thème, traitez les parties « débutant » sans le cours sous les yeux, puis passez aux calculs et aux analyses. Cherchez chaque exercice avant d'ouvrir la correction.

> **Remarque.** Chaque énoncé est autonome : ses plans d'adressage et ses numéros de VLAN lui sont propres et peuvent différer du fil rouge Atlas Conseil du cours. Les adresses utilisées sont privées ou réservées à la documentation (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`, `2001:db8::/32`) ; les adresses MAC de la forme `00:00:5e:00:53:xx` sont réservées aux exemples.

---

# 01. Fondamentaux et modèles

*Section(s) du cours : Introduction aux réseaux informatiques.*

## Partie A : questions de compréhension (débutant)

> **Objectif.** Vérifier le vocabulaire de base : réseau, protocole, paquet, trame, types de réseaux, modèles d'architecture.

### Exercice 01.1 : vocabulaire

**Consignes.** Répondez en une ou deux phrases.

1. Qu'est-ce qu'un protocole réseau ? Donnez deux exemples.
2. Quelle différence faites-vous entre un **paquet** et une **trame** ?
3. Quelle est la différence entre un LAN et un WAN ? Donnez un exemple de chacun.
4. Pourquoi dit-on que le broadcast est « limité au réseau local » ?
5. Qu'est-ce qu'un domaine de diffusion ?
6. Pourquoi la commutation de paquets est-elle plus adaptée qu'un circuit dédié pour la navigation web ?

### Exercice 01.2 : classer des réseaux selon l'étendue

**Données.** Pour chaque situation, indiquez s'il s'agit d'un PAN, d'un LAN, d'un WLAN, d'un MAN ou d'un WAN.

| Situation | Type |
|---|---|
| Une montre connectée reliée en Bluetooth à un téléphone | |
| Les postes d'un bureau reliés à un switch | |
| Le Wi-Fi d'un hôtel | |
| Le réseau reliant les campus d'une université répartis dans une même ville | |
| La liaison entre le siège à Lyon et l'agence de Montréal | |
| Internet | |

### Exercice 01.3 : client-serveur ou pair à pair

**Consignes.** Pour chaque situation, dites si l'architecture est client-serveur ou pair à pair (P2P) et justifiez en une phrase.

1. Une entreprise de 40 salariés avec annuaire centralisé et serveur de fichiers.
2. Trois ordinateurs d'une maison qui partagent chacun un dossier avec les autres.
3. Un navigateur qui consulte un site web.
4. Un téléchargement de fichier par BitTorrent.

## Partie B : QCM (débutant)

### Exercice 01.4 : QCM sur les modèles et les adresses

**Consignes.** Une seule réponse est correcte par question. Notez vos réponses (par exemple « 1-b »).

**1.** À quelle couche OSI fonctionne un switch classique ?
a) 1  b) 2  c) 3  d) 4

**2.** Quelle unité de données correspond à la couche 4 avec TCP ?
a) Trame  b) Paquet  c) Segment  d) Bit

**3.** Quelle couche OSI est responsable du routage ?
a) Liaison de données  b) Réseau  c) Transport  d) Session

**4.** Combien de couches comporte le modèle TCP/IP (version à 4 couches) ?
a) 3  b) 4  c) 5  d) 7

**5.** Quelle adresse est une adresse MAC valide ?
a) 192.168.1.1  b) 00:1A:2B:3C:4D:5E  c) 2001:db8::1  d) 10.0.0.256

**6.** Quel équipement sépare les domaines de diffusion par défaut ?
a) Hub  b) Switch sans VLAN  c) Routeur  d) Câble croisé

**7.** Le champ TTL est ajouté à quelle couche ?
a) Liaison  b) Réseau  c) Transport  d) Application

**8.** Quelle topologie est la plus répandue dans les réseaux locaux actuels ?
a) Bus  b) Anneau  c) Étoile  d) Maille complète

**9.** Combien de liens faut-il pour un maillage complet de 5 équipements ?
a) 5  b) 8  c) 10  d) 20

**10.** Que devient l'adresse MAC de destination d'une trame quand le paquet traverse un routeur ?
a) Elle reste identique  b) Elle est réécrite à chaque saut  c) Elle est supprimée  d) Elle devient une adresse IP

**11.** Quel mot désigne la variation du délai d'un paquet à l'autre ?
a) Latence  b) Gigue  c) Débit  d) Perte

**12.** Un lien de 100 Mbit/s transfère au maximum, en théorie, combien d'octets par seconde ?
a) 100 Mo  b) 12,5 Mo  c) 800 Mo  d) 1 Mo

## Partie C : topologies (intermédiaire)

### Exercice 01.5 : compter les liens

**Objectif.** Dimensionner le câblage selon la topologie.

**Consignes.**

1. Pour n équipements, donnez le nombre de liens nécessaires dans une topologie en **étoile** (les n équipements sont reliés à un switch central, non compté parmi les n), en **anneau** et en **maillage complet**.
2. Complétez le tableau pour n = 6, 8 et 12.
3. Pour quelle valeur de n le maillage complet demande-t-il plus de 100 liens ?

| n | Étoile | Anneau | Maillage complet |
|---|---|---|---|
| 6 | | | |
| 8 | | | |
| 12 | | | |

### Exercice 01.6 : analyser un schéma

**Données.** Le réseau d'une agence est représenté ci-dessous.

```mermaid
flowchart TB
    R["Routeur"] --- SWC["Switch central"]
    SWC --- SW1["Switch étage 1"]
    SWC --- SW2["Switch étage 2"]
    SW1 --- A1["PC A1"]
    SW1 --- A2["PC A2"]
    SW1 --- A3["Imprimante"]
    SW2 --- B1["PC B1"]
    SW2 --- B2["PC B2"]
    SW2 --- B3["Serveur"]
```

**Consignes.**

1. Quel nom donnez-vous à cette topologie physique ?
2. Quels équipements constituent un point de défaillance unique pour l'ensemble de l'agence ? Pour l'étage 1 seulement ?
3. Tous les switchs sont dans un seul VLAN. Combien de domaines de diffusion le réseau comporte-t-il (en comptant l'interface du routeur) ?
4. Proposez deux modifications qui améliorent la disponibilité sans changer d'architecture.

## Partie D : modèles OSI et TCP/IP, encapsulation (intermédiaire)

### Exercice 01.7 : placer les éléments dans les couches

**Consignes.** Pour chaque élément, indiquez la couche OSI (1 à 7) et la couche TCP/IP correspondante.

| Élément | Couche OSI | Couche TCP/IP |
|---|---|---|
| HTTP | | |
| Adresse MAC | | |
| Câble Cat6A | | |
| Port 443 | | |
| Adresse IP | | |
| Trame Ethernet | | |
| Routeur | | |
| Segment TCP | | |
| Certificat TLS (présentation) | | |
| ARP | | |
| Datagramme UDP | | |
| Hub | | |

### Exercice 01.8 : calculer la taille à chaque niveau

**Objectif.** Appliquer l'encapsulation et calculer le rendement.

**Données.** Une application envoie un message de **1000 octets**. Les en-têtes sont : TCP 20 octets, IPv4 20 octets, Ethernet 14 octets, plus un FCS de 4 octets. Le préambule et le SFD occupent 8 octets, l'espace inter-trame 12 octets.

**Consignes.**

1. Donnez la taille du segment, du paquet et de la trame (sans préambule).
2. Donnez le nombre d'octets occupés sur le fil, préambule et espace inter-trame compris.
3. Calculez le rendement (données utiles sur octets occupés).
4. Même question pour un message de **1 octet** (attention au minimum Ethernet).

### Exercice 01.9 : trajet d'un paquet à travers deux routeurs

**Données.**

```mermaid
flowchart LR
    PC["PC1<br/>192.168.1.10<br/>MAC ...53:0a"] --- R1L["R1 LAN<br/>192.168.1.1<br/>MAC ...53:01"]
    R1W["R1 WAN<br/>10.0.0.1<br/>MAC ...53:02"] --- R2W["R2 WAN<br/>10.0.0.2<br/>MAC ...53:03"]
    R2L["R2 LAN<br/>172.16.0.1<br/>MAC ...53:04"] --- SRV["Serveur<br/>172.16.0.50<br/>MAC ...53:32"]
    R1L --- R1W
    R2W --- R2L
```

Les adresses MAC complètes sont de la forme `00:00:5e:00:53:xx`. PC1 envoie un paquet au serveur ; le TTL initial est 64 ; il n'y a pas de NAT.

**Consignes.** Complétez le tableau des trois trames successives (PC1 vers R1, R1 vers R2, R2 vers serveur).

| Trame | MAC source | MAC destination | IP source | IP destination | TTL |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

### Exercice 01.10 : performances

**Consignes.**

1. Un fichier de 2 Go (2 x 10^9 octets) est transféré sur un lien Gigabit Ethernet. Avec un rendement de 94,9 %, quelle est la durée du transfert ?
2. Quel est le temps de transmission d'une trame de 1500 octets sur un lien de 10 Mbit/s ?
3. Quel est le produit bande passante x délai d'un lien de 100 Mbit/s avec un RTT de 40 ms ? Exprimez-le en octets.
4. Une visioconférence souffre de saccades mais le débit mesuré est correct. Quelle grandeur suspectez-vous ?

## Partie E : analyse de situations (avancé)

### Exercice 01.11 : situer le problème dans une couche

**Objectif.** Raisonner par couches pour orienter un diagnostic.

**Consignes.** Pour chacun des symptômes, indiquez la couche OSI la plus probable et le premier test que vous réalisez.

1. Le voyant du port du switch est éteint.
2. Le poste a une adresse IP valide mais ne peut pas joindre une machine d'un autre sous-réseau ; la passerelle ne répond pas au `ping`.
3. Le `ping` vers le serveur fonctionne, mais la page web affiche une erreur de certificat.
4. Le `ping` vers le serveur fonctionne, `nc -vz serveur 443` indique « Connection refused ».
5. Le poste est branché dans le mauvais VLAN : il obtient une adresse qui n'est pas celle attendue.

### Exercice 01.12 : mini étude de cas

**Contexte.** Une agence de 12 personnes dispose d'un routeur opérateur, d'un switch non administrable de 16 ports, de 9 postes, 2 imprimantes et d'un NAS. Tout est dans un seul sous-réseau `192.168.1.0/24`. Le directeur souhaite isoler la comptabilité (3 postes) du reste du personnel.

**Consignes.**

1. Quels équipements manquent pour créer un second réseau logique ?
2. Quelle architecture proposez-vous (liste des équipements, VLAN, adressage) ?
3. Dessinez le schéma avec un diagramme Mermaid de type `flowchart`.
4. Quels risques de disponibilité subsistent ?

---

# 02. Ethernet et commutation

*Section(s) du cours : Supports de transmission et couche physique ; Ethernet, adresses MAC et commutation.*

## Partie A : adresses MAC et trames (débutant)

> **Objectif.** Lire une adresse MAC, calculer la taille d'une trame, reconnaître un standard Ethernet.

### Exercice 02.1 : décoder des adresses MAC

**Consignes.** Pour chaque adresse, écrivez le premier octet en binaire, puis indiquez : unicast, multicast ou broadcast ; adresse universelle (fabricant) ou locale.

| Adresse | Octet 1 (binaire) | Type | Portée |
|---|---|---|---|
| `00:1A:2B:3C:4D:5E` | | | |
| `01:00:5E:00:00:05` | | | |
| `3C:22:FB:10:20:30` | | | |
| `02:42:AC:11:00:02` | | | |
| `33:33:00:00:00:01` | | | |
| `FF:FF:FF:FF:FF:FF` | | | |

### Exercice 02.2 : tailles de trames

**Consignes.** Les trames sont mesurées de l'adresse MAC destination au FCS inclus ; le préambule (8 octets) et l'espace inter-trame (12 octets) s'ajoutent sur le fil.

1. Quelle est la taille d'une trame transportant 1500 octets de données ? Quelle est l'occupation sur le fil ?
2. Une trame transporte un paquet de 30 octets. Quelle est sa taille ? Combien d'octets de bourrage ?
3. Quelle est la taille maximale d'une trame avec étiquette 802.1Q ?
4. Calculez le pourcentage d'occupation « utile » pour 1500 octets de données (rapport données sur occupation du fil).

### Exercice 02.3 : standards Ethernet

**Consignes.** Pour chaque désignation, indiquez le débit, le support et la distance maximale.

| Désignation | Débit | Support | Distance maximale |
|---|---|---|---|
| 100BASE-TX | | | |
| 1000BASE-T | | | |
| 10GBASE-SR (OM3) | | | |
| 10GBASE-LR | | | |
| 1000BASE-LX | | | |

### Exercice 02.4 : choisir le support

**Consignes.** Pour chaque liaison, choisissez le support et justifiez.

1. Poste de travail à 60 m du panneau de brassage (câblage permanent de 55 m), débit 1 Gbit/s.
2. Liaison de 150 m entre deux bâtiments, 10 Gbit/s, avec des fourreaux disponibles.
3. Liaison de 8 km entre deux sites, 10 Gbit/s.
4. Deux switchs dans la même baie, distants de 1 m, 10 Gbit/s.

## Partie B : commutation (intermédiaire)

> **Objectif.** Dérouler l'algorithme d'un switch et compter les domaines de collision et de diffusion.

### Exercice 02.5 : domaines de collision et de diffusion

**Consignes.** Pour chaque réseau, donnez le nombre de domaines de collision et de domaines de diffusion. Les liaisons des switchs sont en full-duplex.

| Réseau | Description |
|---|---|
| A | Un switch de 24 ports, tous utilisés par des postes, un seul VLAN |
| B | Un hub de 8 ports, un poste sur chaque port |
| C | Un switch de 12 ports (12 postes), 3 VLAN de 4 postes chacun |
| D | SW1 (10 postes), SW2 (6 postes), un lien SW1-SW2, un lien SW1 vers un routeur ; VLAN 10 et VLAN 20 sur les deux switchs |

### Exercice 02.6 : apprentissage de la table MAC

**Données.** Un switch de 4 ports vient de démarrer, sa table est vide. Les hôtes A, B, C, D sont raccordés respectivement aux ports 1, 2, 3, 4 (un hôte par port). Les trames suivantes arrivent dans cet ordre :

| N° | Port d'arrivée | MAC source | MAC destination |
|---|---|---|---|
| 1 | 1 | A | B |
| 2 | 2 | B | A |
| 3 | 3 | C | FF:FF:FF:FF:FF:FF (broadcast) |
| 4 | 1 | A | C |
| 5 | 4 | D | B |
| 6 | 3 | C | Z (hôte inexistant) |

**Consignes.** Pour chaque trame : indiquez l'entrée apprise, puis les ports de sortie. Donnez la table finale.

### Exercice 02.7 : lire une table MAC

**Données.**

```text
sw1# show mac address-table
Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
  10    0000.5e00.5301    DYNAMIC     Gi0/24
  10    0000.5e00.530a    DYNAMIC     Gi0/1
  10    0000.5e00.5311    DYNAMIC     Gi0/24
  10    0000.5e00.5312    DYNAMIC     Gi0/24
  20    0000.5e00.5320    DYNAMIC     Gi0/2
  20    0000.5e00.5321    DYNAMIC     Gi0/24
Total Mac Addresses for this criterion: 6
```

**Consignes.**

1. Sur quel port est branché l'hôte `0000.5e00.530a` ? Dans quel VLAN ?
2. Quelle est la nature probable du port `Gi0/24`, qui porte quatre adresses ?
3. Écrivez l'adresse `0000.5e00.5320` au format Linux puis Windows.
4. Quelle commande vide la table ? Pourquoi serait-ce utile après un déplacement d'un câble ?

### Exercice 02.8 : ARP en pratique

**Données.** L'hôte A `192.168.1.10/24` (passerelle `192.168.1.1`) a un cache ARP vide. Il envoie successivement un `ping` vers `192.168.1.20` puis vers `10.0.0.5`.

**Consignes.**

1. Quelles requêtes ARP sont émises ? Avec quelles adresses de destination (MAC et IP cherchée) ?
2. Quelles entrées contient le cache ARP de A à la fin ?
3. Pourquoi A ne fait-il jamais d'ARP pour `10.0.0.5` ?
4. Que se passe-t-il si la passerelle est éteinte ?

## Partie C : diagnostic de couche 1 et 2 (avancé)

### Exercice 02.9 : duplex mismatch

**Données.**

```text
sw1# show interfaces GigabitEthernet0/7
GigabitEthernet0/7 is up, line protocol is up
  Half-duplex, 100Mb/s
  ...
     45 late collision, 0 deferred
     1130 input errors, 1120 CRC, 0 frame
```

Le poste branché sur ce port est configuré en 100 Mbit/s full-duplex (forcé). Les utilisateurs se plaignent de lenteurs intermittentes.

**Consignes.**

1. Quelle est la cause la plus probable ? Justifiez à partir des compteurs.
2. Proposez deux corrections.
3. Indiquez la commande permettant de vérifier la vitesse et le duplex sous Linux et sous Windows.

### Exercice 02.10 : tempête de diffusion

**Contexte.** Un technicien branche un câble entre deux prises murales d'une même salle pour « dépanner » un collègue. Ces deux prises aboutissent à deux ports du même switch de couche 2 (STP désactivé). Quelques secondes plus tard, tout le réseau de l'étage s'arrête, les voyants du switch clignotent en continu.

**Consignes.**

1. Expliquez le phénomène. Pourquoi la boucle ne s'arrête-t-elle pas d'elle-même ?
2. Quelle mesure immédiate de remise en service proposez-vous ?
3. Quelles protections préventives recommandez-vous (au moins deux) ?

### Exercice 02.11 : budget PoE

**Données.** Un switch PoE dispose d'un budget global de 370 W. On souhaite y brancher 6 points d'accès Wi-Fi 802.3at (30 W alloués chacun), 8 téléphones IP 802.3af (15,4 W alloués chacun) et une caméra PTZ 802.3bt (60 W alloués).

**Consignes.**

1. Le budget suffit-il ? Détaillez le calcul.
2. On ajoute une seconde caméra PTZ identique. Que se passe-t-il, et quelles solutions proposez-vous ?
3. Quelle commande Cisco affiche le budget et la consommation ?

---

# 03. IPv4 et sous-réseaux

*Section(s) du cours : Adressage IPv4 et subnetting ; Paquet IPv4, ICMP et décision de routage.*

## Partie A : bases du binaire et des masques (débutant)

> **Objectif.** Maîtriser conversions, masques, notation CIDR et classement des adresses avant de passer aux sous-réseaux.

### Exercice 03.1 : conversions binaire et décimal

**Consignes.**

1. Convertissez en binaire sur 8 bits : 10, 172, 192, 224, 248.
2. Convertissez en décimal : `11111111`, `11111100`, `10101000`, `00001010`.
3. Écrivez l'adresse `192.168.1.10` en notation binaire pointée.
4. Convertissez `11000000.10101000.00000001.00001010` en notation décimale pointée.

### Exercice 03.2 : masques, CIDR et masque générique

**Consignes.** Complétez le tableau (le masque générique, ou wildcard, est le complément du masque).

| Masque décimal | CIDR | Masque générique |
|---|---|---|
| `255.255.255.192` | | |
| `255.255.255.248` | | |
| `255.255.240.0` | | |
| `255.255.254.0` | | |
| | /27 | |
| | /30 | |
| | /13 | |

### Exercice 03.3 : taille des réseaux

**Consignes.** Complétez le tableau : nombre d'adresses du bloc, nombre d'hôtes utilisables.

| Préfixe | Adresses | Hôtes utilisables |
|---|---|---|
| /24 | | |
| /25 | | |
| /26 | | |
| /27 | | |
| /28 | | |
| /29 | | |
| /30 | | |
| /31 | | |
| /32 | | |

Expliquez ensuite les cas particuliers de /31 et /32.

### Exercice 03.4 : classer des adresses

**Consignes.** Pour chaque adresse, indiquez : invalide, privée (RFC 1918), publique, loopback, lien local (APIPA), CGNAT, multicast ou broadcast limité.

| Adresse | Catégorie |
|---|---|
| `10.4.5.6` | |
| `172.20.1.1` | |
| `172.32.0.1` | |
| `192.168.300.1` | |
| `169.254.7.8` | |
| `127.0.0.5` | |
| `224.0.0.5` | |
| `100.64.3.2` | |
| `8.8.8.8` | |
| `255.255.255.255` | |

## Partie B : calculs de réseaux et de sous-réseaux (intermédiaire)

### Exercice 03.5 : adresse réseau, broadcast, plage, hôtes

**Consignes.** Pour chaque interface, donnez : masque, adresse réseau, adresse de broadcast, première et dernière adresse utilisable, nombre d'hôtes utilisables. Détaillez la méthode (calcul du « saut »).

| Interface |
|---|
| `192.168.1.77/26` |
| `172.16.45.200/20` |
| `10.200.15.9/13` |
| `203.0.113.130/27` |
| `192.168.7.254/30` |

### Exercice 03.6 : même réseau ou non ?

**Consignes.** Les deux hôtes peuvent-ils communiquer directement (sans routeur) ? Justifiez en donnant l'adresse réseau de chacun.

| Hôte 1 | Hôte 2 |
|---|---|
| `192.168.10.200/25` | `192.168.10.100/25` |
| `10.1.19.5/20` | `10.1.30.200/20` |
| `172.16.4.10/22` | `172.16.7.250/22` |
| `192.168.1.30/27` | `192.168.1.33/27` |

### Exercice 03.7 : découpage en sous-réseaux de taille fixe

**Consignes.**

1. Découpez `192.168.50.0/24` en **8** sous-réseaux égaux. Donnez le masque et la liste des 8 adresses réseau, ainsi que la plage utilisable du 3e sous-réseau.
2. On découpe `172.16.0.0/16` pour obtenir **au moins 20** sous-réseaux. Quel masque choisissez-vous ? Combien de sous-réseaux et d'hôtes par sous-réseau en résulte-t-il ? Donnez les trois premiers sous-réseaux et le dernier.
3. On découpe `10.0.0.0/8` en sous-réseaux `/16`. Combien en obtient-on ?

### Exercice 03.8 : agrégation de routes

**Consignes.**

1. Les réseaux `192.168.0.0/24`, `192.168.1.0/24`, `192.168.2.0/24` et `192.168.3.0/24` peuvent-ils être résumés par une seule route ? Laquelle ?
2. Même question pour `192.168.1.0/24` et `192.168.2.0/24`. Que concluez-vous ?
3. Donnez le résumé minimal des routes `10.8.0.0/16`, `10.9.0.0/16`, `10.10.0.0/16`, `10.11.0.0/16`.

### Exercice 03.9 : détecter les erreurs de configuration

**Consignes.** Chaque configuration pose un problème. Identifiez-le et proposez la correction.

| Cas | Adresse/masque | Passerelle | Symptôme |
|---|---|---|---|
| a | `192.168.1.130/26` | `192.168.1.1` | Pas d'accès hors du réseau |
| b | `192.168.1.64/26` | `192.168.1.65` | Adresse refusée ou comportement instable |
| c | `192.168.1.127/26` | `192.168.1.65` | Adresse refusée par le système |
| d | `10.0.0.50/24` | `10.0.1.1` | Pas d'accès hors du réseau |
| e | `192.168.5.10/25` et un serveur en `192.168.5.140/25` | Aucune | Le poste ne joint pas le serveur, qui est pourtant « dans le 192.168.5.x » |

## Partie C : VLSM et planification (avancé)

### Exercice 03.10 : plan VLSM d'une usine

**Contexte.** Le bloc `172.16.10.0/23` est attribué à un site industriel. Besoins en hôtes (avec les adresses des équipements) :

| Sous-réseau | Hôtes nécessaires |
|---|---|
| Production | 200 |
| Bureaux | 100 |
| Serveurs | 50 |
| Wi-Fi invités | 25 |
| Administration | 12 |
| 3 liaisons point à point entre routeurs | 2 chacune |

**Consignes.**

1. Pour chaque besoin, déterminez le plus petit préfixe suffisant.
2. Vérifiez que le total tient dans le bloc.
3. Allouez les sous-réseaux **du plus grand au plus petit**, sans chevauchement. Pour chacun : adresse réseau, masque, plage utilisable, broadcast.
4. Quelle plage reste libre pour la croissance ?

### Exercice 03.11 : trouver le masque minimal

**Consignes.** Quel est le plus long préfixe (le masque le plus petit en nombre d'adresses) permettant d'héberger : (a) 1000 hôtes ; (b) 4000 hôtes ; (c) 2 hôtes ; (d) 500 hôtes ?

### Exercice 03.12 : dimensionner avec une marge de croissance

**Contexte.** Trois sites utilisent actuellement 40, 90 et 250 hôtes. On prévoit **30 % de croissance** à trois ans. Le bloc disponible est `10.50.0.0/22`.

**Consignes.**

1. Calculez le nombre d'hôtes à prévoir pour chaque site (arrondi à l'entier supérieur).
2. Choisissez le préfixe de chaque site et allouez les sous-réseaux dans le bloc, du plus grand au plus petit.
3. Quelle plage reste libre ?

### Exercice 03.13 : retrouver le sous-réseau d'un hôte

**Contexte.** Le bloc `10.20.0.0/16` est découpé en sous-réseaux `/20`, numérotés à partir de 0.

**Consignes.**

1. Combien de sous-réseaux obtient-on ? Quelle est la taille de chacun ?
2. À quel sous-réseau appartient `10.20.77.9` ? Donnez son numéro, son adresse réseau, sa plage utilisable et son broadcast.

### Exercice 03.14 : masque générique et liste de contrôle d'accès

**Consignes.**

1. Écrivez la ligne d'ACL Cisco qui autorise tout le sous-réseau `192.168.20.64/26` à accéder à un serveur `192.168.30.20` en HTTPS (TCP 443). Calculez le masque générique.
2. Quelle plage d'adresses est couverte par `192.168.20.64 0.0.0.63` ?
3. Quel masque générique faut-il pour `10.0.0.0/8` ?

---

# 04. IPv6

*Section(s) du cours : IPv6 et configuration IP statique ou dynamique.*

## Partie A : notation et types d'adresses (débutant)

> **Objectif.** Lire, abréger et classer des adresses IPv6.

### Exercice 04.1 : abréger et développer

**Consignes.**

1. Abrégez au maximum (zéros de tête supprimés, un seul `::`) :
   - a) `2001:0db8:0000:0000:0000:ff00:0042:8329`
   - b) `2001:db8:0:0:1:0:0:1`
   - c) `fe80:0000:0000:0000:0202:b3ff:fe1e:8329`
   - d) `2001:db8:acad:0001:0000:0000:0000:0005`
2. Écrivez en forme complète (8 groupes de 4 chiffres) : a) `2001:db8::1` ; b) `2001:db8:0:a::5` ; c) `ff02::2`.
3. Pourquoi ne peut-on pas écrire `2001::db8::1` ?

### Exercice 04.2 : classer des adresses

**Consignes.** Pour chaque adresse, indiquez le type : global unicast, unique local (ULA), lien local, multicast, loopback, non spécifiée, ou documentation.

| Adresse | Type |
|---|---|
| `::1` | |
| `::` | |
| `fe80::1` | |
| `fd12:3456:789a:1::1` | |
| `ff02::1` | |
| `2a01:e0a:1::5` | |
| `2001:db8:10::1` | |
| `ff02::1:ff10:2030` | |

## Partie B : plan d'adressage et auto-configuration (intermédiaire)

### Exercice 04.3 : plan d'adressage

**Contexte.** Atlas Conseil reçoit de son fournisseur le préfixe `2001:db8:1a00::/56`. Les VLAN sont 10, 20, 30, 40, 50, 60 et 99. On convient d'écrire le numéro de VLAN, tel quel, dans le quatrième groupe (VLAN 10 : `2001:db8:1a00:10::/64`).

**Consignes.**

1. Combien de sous-réseaux `/64` le préfixe `/56` contient-il ?
2. Donnez le préfixe de chacun des sept VLAN.
3. Le préfixe `2001:db8:1a00:100::/64` appartient-il au bloc `/56` ? Justifiez.
4. Combien d'adresses contient un sous-réseau `/64` ? Pourquoi ne cherche-t-on pas à « économiser » les adresses dans un `/64` ?
5. Quelle est la longueur de préfixe d'une liaison point à point entre deux routeurs, selon la bonne pratique usuelle (indiquer deux possibilités) ?

### Exercice 04.4 : construire une adresse EUI-64

**Données.** Une carte réseau a pour adresse MAC `3C:22:FB:10:20:30`. Elle est dans le VLAN 10 (préfixe `2001:db8:1a00:10::/64`).

**Consignes.**

1. Calculez l'identifiant d'interface EUI-64 (indiquez le traitement du bit U/L).
2. Donnez l'adresse lien local et l'adresse globale correspondantes.
3. Donnez l'adresse de nœud sollicité (multicast) associée.
4. Pourquoi les systèmes modernes évitent-ils en général l'EUI-64 pour les adresses globales ?

### Exercice 04.5 : drapeaux d'un Router Advertisement

**Consignes.** Pour chaque combinaison de drapeaux annoncée par le routeur, indiquez comment l'hôte obtient son adresse et son DNS.

| Cas | Drapeau A (préfixe) | Drapeau M | Drapeau O |
|---|---|---|---|
| 1 | 1 | 0 | 0 |
| 2 | 1 | 0 | 1 |
| 3 | 0 | 1 | 0 |

### Exercice 04.6 : de ARP à NDP

**Consignes.** Complétez le tableau de correspondance entre IPv4 et IPv6.

| Fonction | IPv4 | IPv6 |
|---|---|---|
| Retrouver la MAC d'un voisin | | |
| Réponse à cette question | | |
| Découvrir un routeur | | |
| Détecter un doublon d'adresse | | |
| Message envoyé à tous les hôtes du lien | | |
| Message envoyé à tous les routeurs du lien | | |

## Partie C : diagnostic (avancé)

### Exercice 04.7 : lire des sorties

**Données.**

```text
$ ip -6 addr show dev eth0
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500
    inet6 2001:db8:1a00:10:3e22:fbff:fe10:2030/64 scope global dynamic mngtmpaddr
    inet6 2001:db8:1a00:10:a1b2:c3d4:e5f6:1122/64 scope global temporary dynamic
    inet6 fe80::3e22:fbff:fe10:2030/64 scope link

$ ip -6 route show
2001:db8:1a00:10::/64 dev eth0 proto ra metric 100
fe80::/64 dev eth0 proto kernel metric 256
default via fe80::1 dev eth0 proto ra metric 100
```

**Consignes.**

1. Quelle est l'origine de chacune des trois adresses ?
2. Pourquoi la passerelle par défaut est-elle une adresse de type `fe80::` ?
3. Écrivez la commande `ping` qui teste la passerelle.
4. Quelle adresse est utilisée pour les connexions sortantes, et pourquoi existe-t-elle ?

### Exercice 04.8 : étude de cas : le site lent en double pile

**Contexte.** Depuis l'activation d'IPv6 dans le VLAN 10, certains sites web mettent plusieurs secondes à s'ouvrir, tandis que `ping 8.8.8.8` répond normalement. Un poste affiche une adresse globale IPv6 et une route par défaut IPv6 ; le test `ping -6 2001:4860:4860::8888` échoue (délai dépassé) alors que `ping -6 fe80::1%eth0` fonctionne.

**Consignes.**

1. Expliquez pourquoi la navigation est lente (les navigateurs essaient IPv6 puis basculent sur IPv4).
2. Dans quelle zone du réseau recherchez-vous la panne ? Proposez au moins trois causes possibles.
3. Quel mauvais réflexe consiste à filtrer tout ICMPv6 au pare-feu, et pourquoi est-ce dangereux ?
4. Proposez une démarche de diagnostic en cinq étapes.

### Exercice 04.9 : IPv6 sans NAT, donc sans protection ?

**Consignes.** Un stagiaire affirme : « En IPv6 il n'y a pas de NAT, donc plus besoin de pare-feu, ou alors tout est exposé. »

1. Discutez cette affirmation.
2. Quelle politique de pare-feu recommandez-vous pour le trafic entrant ? Quels messages ICMPv6 doivent rester autorisés ?

---

# 05. Protocoles et services

*Section(s) du cours : Protocoles, adresses et noms ; Couche transport et protocoles applicatifs en détail.*

## Partie A : TCP, UDP et ports (débutant)

> **Objectif.** Distinguer TCP et UDP, connaître les ports usuels et comprendre l'ouverture d'une connexion.

### Exercice 05.1 : protocoles et ports

**Consignes.** Complétez le tableau : port(s) par défaut, protocole de transport (TCP, UDP ou les deux) et rôle.

| Protocole | Port(s) | Transport | Rôle |
|---|---|---|---|
| HTTP | | | |
| HTTPS | | | |
| SSH | | | |
| DNS | | | |
| DHCP (serveur / client) | | | |
| SMTP (soumission) | | | |
| IMAPS | | | |
| NTP | | | |
| SMB | | | |
| RDP | | | |

### Exercice 05.2 : TCP ou UDP ?

**Consignes.** Pour chaque usage, choisissez TCP ou UDP et justifiez : (a) téléchargement d'un fichier de 2 Go ; (b) requête DNS d'un poste ; (c) appel de voix sur IP (flux audio) ; (d) session SSH ; (e) envoi d'un courriel ; (f) synchronisation de l'heure.

### Exercice 05.3 : numéros de séquence et d'acquittement

**Données.** Un client choisit le numéro de séquence initial 7000, le serveur 12 000. Après la poignée de main, le client envoie 300 octets, le serveur répond 1200 octets, puis le client ferme la connexion et le serveur ferme à son tour.

**Consignes.** Complétez le tableau de tous les segments (drapeaux, numéro de séquence, numéro d'acquittement, nombre d'octets de données).

| N° | Sens | Drapeaux | Seq | Ack | Données (octets) |
|---|---|---|---|---|---|
| 1 | Client vers serveur | SYN | | | 0 |
| 2 | Serveur vers client | | | | 0 |
| 3 | Client vers serveur | | | | 0 |
| 4 | Client vers serveur | | | | 300 |
| 5 | Serveur vers client | | | | 0 |
| 6 | Serveur vers client | | | | 1200 |
| 7 | Client vers serveur | | | | 0 |
| 8 | Client vers serveur | | | | 0 |
| 9 | Serveur vers client | | | | 0 |
| 10 | Serveur vers client | | | | 0 |
| 11 | Client vers serveur | | | | 0 |

## Partie B : analyse de captures et de protocoles (intermédiaire)

### Exercice 05.4 : lire une capture

**Données.** Capture `tcpdump -n` réalisée sur le poste `192.168.10.54` (VLAN 10, passerelle `192.168.10.1`, MAC de la passerelle `00:00:5e:00:53:01`). Le serveur DNS est `192.168.30.10` et le serveur web `192.168.30.21`. Le poste ouvre `http://srv-web.entreprise.local/`.

```text
 1  ARP, Request who-has 192.168.10.1 tell 192.168.10.54, length 28
 2  ARP, Reply 192.168.10.1 is-at 00:00:5e:00:53:01, length 28
 3  IP 192.168.10.54.49822 > 192.168.30.10.53: UDP, length 40   (A? srv-web.entreprise.local)
 4  IP 192.168.30.10.53 > 192.168.10.54.49822: UDP, length 56   (A 192.168.30.21)
 5  IP 192.168.10.54.50212 > 192.168.30.21.80: Flags [S], seq 2000, length 0
 6  IP 192.168.30.21.80 > 192.168.10.54.50212: Flags [S.], seq 9000, ack 2001, length 0
 7  IP 192.168.10.54.50212 > 192.168.30.21.80: Flags [.], ack 9001, length 0
 8  IP 192.168.10.54.50212 > 192.168.30.21.80: Flags [P.], seq 2001:2101, ack 9001, length 100
 9  IP 192.168.30.21.80 > 192.168.10.54.50212: Flags [.], ack 2101, length 0
10  IP 192.168.30.21.80 > 192.168.10.54.50212: Flags [P.], seq 9001:10401, ack 2101, length 1400
11  IP 192.168.10.54.50212 > 192.168.30.21.80: Flags [.], ack 10401, length 0
12  IP 192.168.10.54.50212 > 192.168.30.21.80: Flags [F.], seq 2101, ack 10401, length 0
13  IP 192.168.30.21.80 > 192.168.10.54.50212: Flags [F.], seq 10401, ack 2102, length 0
14  IP 192.168.10.54.50212 > 192.168.30.21.80: Flags [.], ack 10402, length 0
```

**Consignes.**

1. Pourquoi la première trame est-elle une requête ARP pour `192.168.10.1` et non pour le serveur DNS ?
2. Quels sont les numéros de port source et destination de la requête DNS ? Quelle est la nature de chacun ?
3. Repérez les trois paquets de la poignée de main TCP.
4. Quelle est la taille de la requête HTTP et celle de la réponse ? Retrouvez-les par deux méthodes (champ `length` et numéros de séquence).
5. Expliquez la valeur `ack 2101` du paquet 9 et la valeur `ack 10402` du paquet 14.
6. Qui ferme la connexion en premier ? Est-ce une fermeture normale ?
7. Combien de paquets échangés au total ? Combien concernent la résolution de nom ?

### Exercice 05.5 : DNS : enregistrements et résolution

**Données.** Extrait de zone `entreprise.local` :

```text
$ORIGIN entreprise.local.
@        IN  NS     ns1
@        IN  MX     10 mail
ns1      IN  A      192.168.30.10
srv-web  IN  A      192.168.30.21
www      IN  CNAME  srv-web
mail     IN  A      192.168.30.25
srv-fic  IN  A      192.168.30.20
```

**Consignes.**

1. Quelle adresse IP obtient-on en résolvant `www.entreprise.local` ? Décrivez la résolution étape par étape.
2. Quel est le serveur de messagerie du domaine, et quelle est sa priorité ?
3. Écrivez l'enregistrement PTR qui permet de retrouver le nom de `192.168.30.21`.
4. Sur quel type d'enregistrement publie-t-on la politique SPF d'un domaine ?
5. Le TTL de `srv-web` est 3600 s. On change l'adresse à 10 h 00. À 10 h 20, certains postes utilisent encore l'ancienne adresse. Pourquoi ? Que faire avant une prochaine migration ?
6. Quelle différence existe-t-il entre une requête récursive et une requête itérative ?

### Exercice 05.6 : DHCP : échanges et bail

**Données.** Pour le VLAN 10, le serveur distribue la plage `192.168.10.100` à `192.168.10.200` avec un bail de 8 heures.

**Consignes.**

1. Décrivez les quatre messages de l'échange DORA avec, pour chacun, adresses IP source et destination, ports et type de diffusion (broadcast ou unicast).
2. À quel moment le client tente-t-il de renouveler son bail (T1), et de le rebinder (T2) ?
3. Combien de clients simultanés cette plage peut-elle servir ?
4. 120 appareils se connectent chaque jour, dont une centaine en même temps le matin. Qu'observera-t-on et comment dimensionner la plage et le bail ?
5. Le serveur est dans le VLAN 30. Que faut-il configurer pour que les clients du VLAN 10 l'atteignent, et pourquoi ?

## Partie C : HTTP, TLS, SSH, ICMP (intermédiaire à avancé)

### Exercice 05.7 : HTTP et TLS

**Consignes.**

1. Associez chaque code de statut à sa signification : 200, 301, 401, 403, 404, 500, 503 ; (a) introuvable ; (b) succès ; (c) redirection définitive ; (d) service indisponible ; (e) authentification requise ; (f) accès interdit ; (g) erreur interne du serveur.
2. Remettez dans l'ordre les étapes d'un accès HTTPS : (a) ServerHello et certificat ; (b) requête `GET` chiffrée ; (c) résolution DNS ; (d) poignée de main TCP ; (e) vérification du certificat par le navigateur ; (f) ClientHello.
3. Un navigateur affiche « Connexion non sécurisée : certificat expiré ». Cette panne est-elle d'ordre réseau ? Quelle commande permet de vérifier la date de validité ?
4. Quelle différence existe-t-il entre HTTP/1.1, HTTP/2 et HTTP/3 pour le transport ?

### Exercice 05.8 : ICMP, ping et traceroute

**Données.** Réponses à un `ping` : depuis un serveur Linux `ttl=62` ; depuis un serveur Windows `ttl=126`. Sortie d'un `traceroute` :

```text
 1  192.168.10.1     0.8 ms
 2  10.0.0.2         1.4 ms
 3  * * *
 4  172.16.0.50      3.2 ms
```

**Consignes.**

1. Combien de routeurs sont traversés dans chacun des deux `ping` ? Quelles hypothèses faites-vous sur les TTL de départ ?
2. Que signifie la ligne `* * *` ? Le trafic est-il bloqué ?
3. Quel message ICMP exploite `traceroute` ? Quelle est la différence de sondes entre Linux et Windows ?
4. Un `ping` vers un serveur échoue (délai dépassé) alors que `curl https://serveur` fonctionne. Expliquez.

### Exercice 05.9 : SSH

**Consignes.**

1. Donnez les commandes pour créer une clé Ed25519, la déposer sur `192.168.30.20` pour l'utilisateur `alice` et se connecter.
2. Un utilisateur obtient : « WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED ». Quelles sont les deux explications possibles et que doit-il faire ?
3. Le serveur web `srv-web` n'est joignable que depuis le bastion `192.168.99.10` sur le port 80. Écrivez la commande SSH qui permet d'ouvrir `http://localhost:8080` sur le poste et d'atteindre `srv-web:80`.
4. Pourquoi l'authentification par clé est-elle préférable à un mot de passe ?

## Partie D : étude de cas (avancé)

### Exercice 05.10 : diagnostic de service web

**Contexte.** Les utilisateurs ne peuvent plus accéder à `https://intranet.entreprise.local`. Quatre techniciens exécutent des tests depuis quatre postes différents :

| Poste | Test | Résultat |
|---|---|---|
| 1 | `ping intranet.entreprise.local` | « Ce nom est introuvable » |
| 2 | `ping 192.168.30.21` ; `nc -vz 192.168.30.21 443` | Réponse au ping ; « Connection refused » |
| 3 | `ping 192.168.30.21` ; `nc -vz 192.168.30.21 443` | Réponse au ping ; connexion réussie ; `curl` : « SSL certificate problem: certificate has expired » |
| 4 | `ping 192.168.30.21` ; `nc -vz 192.168.30.21 443` | « Délai dépassé » pour les deux |

**Consignes.** Pour chaque poste, identifiez la couche et la cause probable, puis indiquez la vérification suivante. Quel est, selon vous, le poste dont le test est le plus trompeur et pourquoi ?

---

# 06. VLAN, routage et NAT

*Section(s) du cours : VLAN, trunks et routage inter-VLAN ; Routage, NAT et listes de contrôle d'accès.*

## Partie A : VLAN et routage inter-VLAN (débutant à intermédiaire)

> **Objectif.** Comprendre les VLAN, écrire la configuration d'un switch et d'un routeur pour le routage inter-VLAN.

### Exercice 06.1 : questions sur les VLAN

**Consignes.**

1. Qu'est-ce qu'un VLAN et quel problème résout-il ?
2. Quelle est la différence entre un port **access** et un port **trunk** ?
3. Quel champ de la trame transporte le numéro de VLAN, quelle est sa taille et quelle est la plage des numéros utilisables ?
4. Un poste du VLAN 10 peut-il joindre un poste du VLAN 20 sans routeur ? Pourquoi ?
5. Qu'est-ce que le VLAN natif d'un trunk ? Pourquoi recommande-t-on de ne pas le laisser à la valeur 1 ?

### Exercice 06.2 : configurer le switch

**Données.** Le switch `sw1` de 24 ports sert trois VLAN :

| VLAN | Nom | Ports d'accès |
|---|---|---|
| 10 | Postes | Gi0/1 à Gi0/12 |
| 20 | Compta | Gi0/13 à Gi0/18 |
| 30 | Serveurs | Gi0/19 à Gi0/22 |

Le port Gi0/24 est relié au routeur par un trunk 802.1Q. Les ports Gi0/23 sont inutilisés.

**Consignes.** Écrivez la configuration Cisco IOS : création et nommage des VLAN, affectation des ports, trunk limité aux VLAN utiles avec un VLAN natif 999, extinction du port inutilisé.

### Exercice 06.3 : configurer le routeur « on a stick »

**Données.** Les passerelles sont les premières adresses utilisables de chaque réseau : VLAN 10 `192.168.10.0/24`, VLAN 20 `192.168.20.0/24`, VLAN 30 `192.168.30.0/24`. Le serveur DHCP est `192.168.30.10`. L'interface physique du routeur est `GigabitEthernet0/0`.

**Consignes.**

1. Écrivez la configuration des sous-interfaces, avec relais DHCP pour les VLAN 10 et 20.
2. Pourquoi parle-t-on de « router on a stick » ? Quel est son inconvénient ?
3. Quelle autre solution existe-t-elle pour router entre VLAN ?

## Partie B : tables de routage (intermédiaire)

### Exercice 06.4 : plus long préfixe

**Données.** Table de routage d'un routeur :

| Préfixe | Prochain saut ou interface |
|---|---|
| `0.0.0.0/0` | 203.0.113.1 |
| `10.0.0.0/8` | 10.255.0.2 |
| `10.1.0.0/16` | 10.255.0.3 |
| `10.1.2.0/24` | 10.255.0.4 |
| `10.1.2.128/25` | 10.255.0.5 |
| `192.168.10.0/24` | Directement connecté (Gi0/0) |

**Consignes.** Pour chaque destination, indiquez les routes qui correspondent et celle choisie.

| Destination | Routes qui correspondent | Route choisie |
|---|---|---|
| `10.1.2.200` | | |
| `10.1.2.50` | | |
| `10.1.2.127` | | |
| `10.1.9.9` | | |
| `10.9.9.9` | | |
| `192.168.10.77` | | |
| `172.16.0.1` | | |

### Exercice 06.5 : routes statiques

**Données.**

```mermaid
flowchart LR
    LA["LAN A<br/>192.168.1.0/24"] --- R1["R1<br/>Gi0/0 : 192.168.1.1"]
    R1 ---|"10.0.12.0/30<br/>R1 .1 / R2 .2"| R2["R2"]
    R2 --- LB["LAN B<br/>192.168.2.0/24<br/>R2 Gi0/0 : 192.168.2.1"]
    R2 ---|"10.0.23.0/30<br/>R2 .1 / R3 .2"| R3["R3"]
    R3 --- LC["LAN C<br/>192.168.3.0/24<br/>R3 Gi0/0 : 192.168.3.1"]
```

**Consignes.**

1. Pour chaque routeur, listez les réseaux qu'il ne connaît pas directement.
2. Écrivez les routes statiques Cisco IOS nécessaires pour que tous les réseaux se joignent.
3. Après la configuration, le poste du LAN A joint le LAN B mais pas le LAN C. Les routes de R1 et de R2 sont correctes. Quelle est la cause la plus probable ? Quelle commande confirme le diagnostic ?
4. Comment réduire le nombre de routes sur R1 et R3 en transformant les LAN distants en route par défaut ?

## Partie C : NAT et filtrage (intermédiaire à avancé)

### Exercice 06.6 : PAT et redirection de port

**Données.** Le routeur `rb-gw` a pour interface publique `203.0.113.2`. Trois connexions sortantes sont établies :

| Poste | Connexion |
|---|---|
| `192.168.10.54` | port source 51034 vers `93.184.216.34:443` |
| `192.168.10.55` | port source 51034 vers `93.184.216.34:443` |
| `192.168.10.54` | port source 51040 vers `198.51.100.7:80` |

Les ports publics attribués par le routeur sont 40001, 40002 et 40003 dans l'ordre du tableau.

**Consignes.**

1. Complétez la table de traduction (adresse locale interne, adresse globale interne, destination).
2. Une réponse arrive du serveur `93.184.216.34` vers `203.0.113.2:40002`. À quel poste le routeur la transmet-il, et avec quelles adresses ?
3. Pourquoi deux postes peuvent-ils utiliser le même port source 51034 sans conflit ?
4. On veut publier le serveur web `192.168.30.21` (HTTPS) sur l'adresse publique. Écrivez la règle de redirection pour Cisco IOS et pour Linux (`iptables`).
5. Quel est l'ordre de grandeur du nombre de connexions simultanées vers une même destination (adresse et port) qu'une seule adresse publique permet au maximum ?
6. Pourquoi le CGNAT empêche-t-il de publier un service ?

### Exercice 06.7 : liste de contrôle d'accès

**Contexte.** Le routeur relie les VLAN 10 (postes, `192.168.10.0/24`), 20 (comptabilité, `192.168.20.0/24`) et 30 (serveurs, `192.168.30.0/24`) et Internet. Politique voulue pour le VLAN 10 : accès au serveur web `192.168.30.21` en TCP 80 et 443 ; requêtes DNS vers `192.168.30.10` ; aucun autre accès aux VLAN 20 et 30 ; accès libre à Internet.

**Consignes.**

1. Écrivez l'ACL étendue nommée `VLAN10-IN`, à appliquer en entrée sur la sous-interface du VLAN 10.
2. Évaluez les paquets suivants (permis ou refusé, et par quelle ligne) :

| Paquet | Source | Destination | Protocole et port |
|---|---|---|---|
| a | 192.168.10.54 | 192.168.30.21 | TCP 443 |
| b | 192.168.10.54 | 192.168.30.21 | TCP 22 |
| c | 192.168.10.54 | 192.168.30.10 | UDP 53 |
| d | 192.168.10.54 | 192.168.30.20 | TCP 445 |
| e | 192.168.10.54 | 8.8.8.8 | TCP 443 |
| f | 192.168.10.54 | 192.168.20.5 | ICMP |

3. Quel est le rôle du `deny` implicite de fin d'ACL ? Pourquoi l'ordre des lignes est-il décisif ?

## Partie D : étude de cas (avancé)

### Exercice 06.8 : les postes du VLAN 20 sont isolés

**Contexte.** Depuis l'ajout du VLAN 20, les postes de ce VLAN n'obtiennent pas d'adresse IP (adresses `169.254.x.y`) et ne joignent rien. Les VLAN 10 et 30 fonctionnent. Sorties relevées :

```text
sw1# show interfaces trunk
Port        Mode         Encapsulation  Status        Native vlan
Gi0/24      on           802.1q         trunking      999

Port        Vlans allowed on trunk
Gi0/24      10,30

sw1# show vlan brief
VLAN Name       Status    Ports
10   Postes     active    Gi0/1, Gi0/2
20   Compta     active    Gi0/13, Gi0/14
30   Serveurs   active    Gi0/19, Gi0/20

rb-gw# show running-config interface GigabitEthernet0/0.20
interface GigabitEthernet0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
```

**Consignes.**

1. Identifiez toutes les anomalies. Il y en a deux.
2. Écrivez les commandes qui corrigent chacune.
3. Après correction, indiquez les tests (au moins quatre, dans l'ordre) qui valident le bon fonctionnement.

---

# 07. Wi-Fi, sécurité et administration

*Section(s) du cours : DHCP relais, Spanning Tree, agrégation de liens et Wi-Fi ; Sécurité réseau en entreprise ; Outils professionnels de diagnostic et de supervision.*

## Partie A : Wi-Fi (débutant à intermédiaire)

> **Objectif.** Choisir un standard, planifier les canaux, sécuriser un réseau sans fil et interpréter des mesures de signal.

### Exercice 07.1 : standards Wi-Fi

**Consignes.** Complétez le tableau (bandes de fréquences utilisées, nom commercial).

| Norme IEEE | Nom commercial | Bandes |
|---|---|---|
| 802.11n | | |
| 802.11ac | | |
| 802.11ax | | |
| 802.11be | | |

Expliquez ensuite pourquoi la bande 5 GHz offre en général un meilleur débit mais une moins bonne portée que la bande 2,4 GHz.

### Exercice 07.2 : plan de canaux

**Données.** Trois points d'accès A, B et C sont installés dans trois salles voisines, alignées dans cet ordre. Les canaux 2,4 GHz sont de 20 MHz de large ; les canaux 1, 6 et 11 ne se recouvrent pas.

**Consignes.**

1. Affectez un canal à chaque point d'accès en justifiant votre choix. Pourquoi ne pas mettre A, B et C sur le canal 6 ?
2. Un quatrième point d'accès D est ajouté à côté de A. Quel problème apparaît ?
3. Quel recouvrement de cellule recommande-t-on pour que l'itinérance (roaming) se passe bien ?
4. Pourquoi faut-il désactiver sur les points d'accès les débits de base les plus bas (1, 2, 5,5 Mbit/s) ?

### Exercice 07.3 : choisir la sécurité Wi-Fi

**Consignes.** Pour chaque situation, choisissez le mode de sécurité (WPA3-Personal, WPA2-Personal, WPA2/WPA3-Enterprise avec 802.1X, réseau ouvert avec portail captif...) et le réseau (VLAN) associé.

1. Une maison.
2. Une PME de 20 salariés avec un annuaire.
3. Des visiteurs dans l'accueil d'Atlas Conseil.
4. Des capteurs connectés qui ne gèrent que WPA2-Personal.

### Exercice 07.4 : interpréter des mesures

**Données.**

| Emplacement | Signal (RSSI) | Bruit | Observation |
|---|---|---|---|
| Salle 1 | -62 dBm | -92 dBm | Navigation fluide |
| Salle 2 | -78 dBm | -90 dBm | Visioconférence saccadée |

**Consignes.**

1. Calculez le rapport signal sur bruit (SNR) dans chaque salle.
2. Les repères usuels : au moins 25 dB pour un usage de données correct, au moins 20 dB pour la voix avec un signal supérieur à -67 dBm. Évaluez les deux salles.
3. Proposez trois actions pour la salle 2.

## Partie B : sécurité (intermédiaire)

### Exercice 07.5 : menaces et contre-mesures

**Consignes.** Associez chaque attaque à la contre-mesure la plus adaptée.

| Attaque | | Contre-mesure |
|---|---|---|
| 1. ARP spoofing | | A. Désactiver les mots de passe SSH, clés uniquement, `fail2ban` |
| 2. Serveur DHCP pirate | | B. Dynamic ARP Inspection |
| 3. Inondation de la table MAC (MAC flooding) | | C. Protocole chiffré (SSH, HTTPS), refus de Telnet et HTTP |
| 4. Saut de VLAN (VLAN hopping) | | D. DHCP snooping (ports de confiance) |
| 5. Force brute sur SSH | | E. Sécurité de port (nombre maximal d'adresses MAC) |
| 6. Écoute du trafic en clair | | F. Pas de VLAN natif par défaut, ports d'accès explicites, trunks limités |

### Exercice 07.6 : durcir un switch d'accès

**Consignes.**

1. Écrivez les commandes Cisco IOS qui : activent la sécurité de port sur `Gi0/1` à `Gi0/12` (2 adresses MAC maximum, apprentissage automatique, violation en mode `restrict`) ; activent PortFast et BPDU guard ; éteignent les ports inutilisés `Gi0/13` à `Gi0/22`.
2. Écrivez les commandes qui interdisent Telnet au profit de SSH version 2 sur les lignes VTY (avec un utilisateur local).
3. Quels sont les trois modes de violation de la sécurité de port ? Comparez-les.

### Exercice 07.7 : politique de pare-feu avec une DMZ

**Données.**

```mermaid
flowchart LR
    NET["Internet (WAN)"] --- FW["Pare-feu"]
    FW --- DMZ["DMZ : serveur web 172.16.50.10"]
    FW --- LAN["LAN : postes et serveurs internes"]
```

**Consignes.** Remplissez la matrice de flux (autorisé ou refusé) et justifiez chaque cas ; ajoutez les ports ou protocoles quand c'est autorisé.

| Source vers destination | Politique | Justification |
|---|---|---|
| WAN vers DMZ (site web public) | | |
| WAN vers LAN | | |
| LAN vers DMZ (consultation et administration) | | |
| DMZ vers LAN | | |
| LAN vers WAN (navigation) | | |
| DMZ vers WAN (mises à jour) | | |

### Exercice 07.8 : VPN

**Consignes.**

1. Quelle est la différence entre un VPN **site à site** et un VPN d'**accès distant** ? Donnez un cas d'usage pour chacun.
2. Comparez IPsec, OpenVPN et WireGuard selon le niveau de fonctionnement, le transport et la complexité de configuration.
3. Un VPN chiffre-t-il la communication de bout en bout, de l'utilisateur jusqu'au site visité ? Justifiez.

## Partie C : administration réseau (avancé)

### Exercice 07.9 : NTP, syslog et SNMP

**Consignes.**

1. Pourquoi la synchronisation de l'heure (NTP) est-elle indispensable pour la sécurité et le dépannage ? Citez trois conséquences d'une horloge dérivante.
2. Complétez le tableau des niveaux de gravité syslog.

| Niveau | Nom |
|---|---|
| 0 | |
| 1 | |
| 2 | |
| 3 | |
| 4 | |
| 5 | |
| 6 | |
| 7 | |

3. Comparez SNMP v2c et v3 (authentification, chiffrement). Quelle version recommandez-vous ?
4. Quelles informations surveillez-vous sur un switch (au moins cinq indicateurs) ?

### Exercice 07.10 : disponibilité

**Consignes.** On compte une année de 365 jours.

1. Calculez la durée d'indisponibilité maximale annuelle pour une disponibilité de 99,5 %, 99,9 % et 99,99 %.
2. Un lien Internet unique à 99,5 % de disponibilité est doublé par un second lien indépendant de même disponibilité. Quelle est la disponibilité de l'ensemble (les pannes étant indépendantes) ?
3. Citez trois dispositifs qui améliorent la disponibilité d'un réseau d'agence.

---

# 08. Diagnostic et études de cas

*Section(s) du cours : Méthodologie professionnelle de dépannage ; Commandes réseau sous Windows ; Commandes réseau sous Linux.*

## Partie A : méthode et commandes (débutant)

> **Objectif.** Maîtriser les commandes essentielles de diagnostic et la méthode de dépannage par couches.

### Exercice 08.1 : choisir la bonne commande

**Consignes.** Pour chaque besoin, donnez la commande Windows et la commande Linux.

| Besoin | Windows | Linux |
|---|---|---|
| Afficher la configuration IP complète | | |
| Tester la joignabilité d'une machine | | |
| Voir le chemin suivi par les paquets | | |
| Afficher le cache ARP | | |
| Afficher la table de routage | | |
| Résoudre un nom en adresse | | |
| Lister les ports en écoute | | |
| Tester si un port TCP est ouvert sur un serveur | | |
| Vider le cache DNS du poste | | |
| Renouveler le bail DHCP | | |

### Exercice 08.2 : la démarche de diagnostic

**Consignes.**

1. Remettez dans l'ordre logique les étapes d'un diagnostic « du bas vers le haut » : (a) vérifier la passerelle (`ping` de la passerelle) ; (b) vérifier le lien physique ; (c) vérifier l'adresse IP, le masque et la passerelle ; (d) tester le service applicatif ; (e) tester la résolution de noms ; (f) tester une adresse IP distante (`ping 8.8.8.8`).
2. Citez quatre bonnes pratiques d'un dépannage méthodique (par exemple : une modification à la fois).
3. Quelle différence faites-vous entre « diagnostic du haut vers le bas » et « du bas vers le haut » ? Dans quel cas privilégier chacun ?

### Exercice 08.3 : interpréter des sorties

**Consignes.** Pour chaque sortie, donnez le diagnostic et la cause probable.

```text
a)  C:\> ipconfig
    Adresse IPv4. . . . . . . . . . . : 169.254.37.12
    Masque de sous-réseau . . . . . . : 255.255.0.0
    Passerelle par défaut . . . . . . :

b)  $ ping 192.168.30.21
    From 192.168.10.54 icmp_seq=1 Destination Host Unreachable

c)  $ ping 192.168.30.21
    Request timed out.

d)  $ ping srv-web.entreprise.local
    ping: srv-web.entreprise.local: Name or service not known

e)  $ ping 8.8.8.8
    From 192.168.10.1 icmp_seq=1 Destination Net Unreachable
```

## Partie B : exercices de diagnostic (intermédiaire)

### Exercice 08.4 : trouver l'erreur de configuration

**Données.** Cinq postes d'un même réseau sont configurés comme suit. La passerelle est `192.168.10.1` et le réseau `192.168.10.0/24`.

| Poste | Adresse | Masque | Passerelle | DNS |
|---|---|---|---|---|
| P1 | 192.168.10.20 | 255.255.255.0 | 192.168.10.1 | 192.168.30.10 |
| P2 | 192.168.10.21 | 255.255.255.0 | 192.168.10.10 | 192.168.30.10 |
| P3 | 192.168.10.22 | 255.255.255.128 | 192.168.10.1 | 192.168.30.10 |
| P4 | 192.168.10.20 | 255.255.255.0 | 192.168.10.1 | 192.168.30.10 |
| P5 | 192.168.1.23 | 255.255.255.0 | 192.168.10.1 | 192.168.30.10 |

**Consignes.** Pour chaque poste, indiquez l'anomalie et son symptôme.

### Exercice 08.5 : lire une table ARP et une table de routage

**Données.**

```text
$ ip neigh show
192.168.10.1 dev eth0 lladdr 00:00:5e:00:53:01 REACHABLE
192.168.10.77 dev eth0 FAILED

$ ip route show
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.54
169.254.0.0/16 dev eth0 scope link metric 1000
```

**Consignes.**

1. Que signifie l'entrée `FAILED` pour `192.168.10.77` ?
2. Pourquoi le poste ne peut-il pas joindre Internet ? Quelle route manque-t-il ?
3. Écrivez la commande qui l'ajoute provisoirement, puis expliquez comment la rendre permanente (principe).
4. À quoi correspond la route `169.254.0.0/16` ?

### Exercice 08.6 : résolution de noms

**Données.** Résultats de plusieurs commandes sur un poste :

```text
$ nslookup srv-web.entreprise.local
Server:   192.168.30.10
Address:  192.168.30.10#53
** server can't find srv-web.entreprise.local: NXDOMAIN

$ nslookup srv-web.entreprise.local 192.168.30.11
Name:     srv-web.entreprise.local
Address:  192.168.30.21

$ ping 192.168.30.21
Reply from 192.168.30.21: bytes=32 time=1ms TTL=63
```

**Consignes.**

1. Quelle conclusion tirez-vous sur chacun des trois serveurs et sur le poste ?
2. Proposez trois pistes d'investigation sur le serveur DNS principal.
3. Quelle solution de contournement provisoire peut-on appliquer sur le poste ? Pourquoi n'est-elle pas durable ?

## Partie C : études de cas (avancé)

### Exercice 08.7 : étude de cas : le réseau du cabinet Lambert

**Contexte.** Le cabinet Lambert a 15 postes, 2 imprimantes et un NAS. Un matin, plus personne ne peut accéder à Internet ni au NAS. Les voyants du switch sont actifs. Un technicien note :

- sur son poste : `ipconfig` indique `192.168.1.57/24`, passerelle `192.168.1.254` ;
- `ping 192.168.1.254` : « Délai d'attente de la demande dépassé » ;
- `arp -a` : aucune entrée pour `192.168.1.254` (statut incomplet) ;
- `ping 192.168.1.60` (le NAS) : « Délai d'attente dépassé » ;
- `ping 192.168.1.58` (le poste voisin) : réponse normale.

La veille, un électricien est intervenu dans le local technique.

**Consignes.**

1. Quelles hypothèses retenez-vous ? Classez-les par couche.
2. Quelles vérifications physiques effectuez-vous en premier ?
3. Le switch utilisé pour relier le routeur et le NAS est un second petit switch, branché sur le principal. Quel élément mérite alors un contrôle particulier ?
4. Rédigez une fiche d'incident (symptôme, portée, cause, correction, prévention).

### Exercice 08.8 : étude de cas : lenteurs intermittentes

**Contexte.** Depuis le déménagement de la comptabilité, les accès au serveur de fichiers `srv-fic` (VLAN 30) sont très lents l'après-midi, mais normaux le matin. Relevés :

```text
sw1# show interfaces GigabitEthernet0/24 | include errors|rate|duplex
  Full-duplex, 1000Mb/s
  5 minute input rate 931000000 bits/sec, 91000 packets/sec
  5 minute output rate 934000000 bits/sec, 92000 packets/sec
     0 input errors, 0 CRC
     8412 output drops
```

Le lien Gi0/24 est le trunk de 1 Gbit/s vers le routeur (routage inter-VLAN en « router on a stick »).

**Consignes.**

1. Quel est le taux d'utilisation du lien dans chaque sens ? Que traduisent les `output drops` ?
2. Expliquez pourquoi le routage inter-VLAN sur un seul lien aggrave la situation.
3. Proposez trois solutions techniques (de la moins coûteuse à la plus structurante).
4. Quelles mesures complémentaires faut-il prendre pour confirmer le diagnostic ?

### Exercice 08.9 : étude de cas : le serveur injoignable depuis un seul VLAN

**Contexte.** Le serveur web `192.168.30.21` est joignable depuis le VLAN 10 et le VLAN 20, mais pas depuis le VLAN 50 (invités). Depuis un poste du VLAN 50 : `ping 192.168.50.1` répond, `ping 192.168.30.21` ne répond pas, `traceroute 192.168.30.21` s'arrête après le premier saut.

**Consignes.**

1. Quelles sont les causes possibles (au moins trois) ?
2. Quelles commandes sur le routeur permettent de départager ? Donnez-en quatre.
3. Quelle cause est la plus probable dans une organisation qui isole volontairement les invités ? Quelle conclusion en tirez-vous pour la fiche d'incident ?

---

# 09. Travaux pratiques

*Section(s) du cours : Toutes les sections du cours.*

## Présentation des travaux pratiques

> **Objectif.** Mettre en pratique les notions du cours avec Cisco Packet Tracer (travaux 09.1 et 09.2) et avec des commandes réelles sous Linux et Windows (travaux 09.3 à 09.5), puis réaliser un projet de synthèse (09.6).

**Prérequis.** Avoir étudié les sections du cours sur les VLAN, le routage, le NAT, les commandes de diagnostic et l'environnement de laboratoire. Packet Tracer (version 8 ou ultérieure) est nécessaire pour les deux premiers travaux ; une machine Linux (Ubuntu, virtuelle ou physique) et une machine Windows sont utilisées ensuite. Réalisez les manipulations uniquement sur votre réseau de laboratoire ou sur des machines dont vous avez la responsabilité.

| Travail | Niveau | Outil | Durée indicative |
|---|---|---|---|
| 09.1 VLAN, routage inter-VLAN et DHCP | Intermédiaire | Packet Tracer | 1 h 30 |
| 09.2 Routage par défaut, PAT et redirection de port | Intermédiaire | Packet Tracer | 1 h 30 |
| 09.3 Diagnostic sous Linux | Débutant à intermédiaire | Terminal Linux | 1 h |
| 09.4 Diagnostic sous Windows | Débutant à intermédiaire | PowerShell, invite de commandes | 1 h |
| 09.5 Capture et analyse avec Wireshark | Intermédiaire à avancé | Wireshark | 1 h 30 |
| 09.6 Projet de synthèse : réseau d'une PME | Avancé | Packet Tracer | 3 h |

## Travail 09.1 : VLAN, routage inter-VLAN et DHCP (Packet Tracer)

### Objectifs

Créer deux VLAN, configurer un trunk, router entre les VLAN avec un routeur « on a stick » et distribuer les adresses par DHCP, puis restreindre un flux par une ACL.

### Topologie et données

```mermaid
flowchart TB
    R1["R1 (routeur 2911)<br/>Gi0/0"] ---|"trunk 802.1Q"| SW1["SW1 (switch 2960)<br/>Gi0/1"]
    SW1 ---|"Fa0/1 (VLAN 10)"| PC1["PC1"]
    SW1 ---|"Fa0/2 (VLAN 10)"| PC2["PC2"]
    SW1 ---|"Fa0/3 (VLAN 20)"| PC3["PC3"]
    SW1 ---|"Fa0/4 (VLAN 20)"| PC4["PC4"]
```

| VLAN | Nom | Réseau | Passerelle | Ports | Plage DHCP |
|---|---|---|---|---|---|
| 10 | Postes | `192.168.10.0/24` | `192.168.10.1` | Fa0/1, Fa0/2 | de `.10` à `.254` (adresses `.1` à `.9` exclues) |
| 20 | Compta | `192.168.20.0/24` | `192.168.20.1` | Fa0/3, Fa0/4 | de `.10` à `.254` (adresses `.1` à `.9` exclues) |

Le trunk utilise le VLAN natif 999. Le serveur DNS annoncé est `8.8.8.8`.

### Consignes

1. Construisez la topologie dans Packet Tracer avec les équipements indiqués (câbles droits) et placez les quatre PC en configuration DHCP.
2. Sur SW1 : créez les VLAN 10, 20 et 999, nommez-les, affectez les ports d'accès, configurez le trunk Gi0/1 (VLAN autorisés 10 et 20, natif 999).
3. Avant de configurer le routeur, vérifiez que PC1 et PC2 ne reçoivent pas d'adresse. Expliquez pourquoi.
4. Sur R1 : activez l'interface physique, créez les sous-interfaces `Gi0/0.10` et `Gi0/0.20`, et configurez le service DHCP avec deux pools et les exclusions.
5. Vérifiez : adresses obtenues par les PC, `ping` entre PC du même VLAN, puis entre VLAN.
6. Relevez les sorties de `show vlan brief`, `show interfaces trunk`, `show ip route`, `show ip dhcp binding`.
7. **Extension.** Écrivez et appliquez une ACL qui interdit au VLAN 20 d'initier des connexions vers le VLAN 10 mais laisse le reste du trafic passer. Vérifiez qu'un `ping` de PC3 vers PC1 échoue et qu'un `ping` de PC3 vers `192.168.20.1` fonctionne.

### Critères de réussite

| Test | Résultat attendu |
|---|---|
| PC1 et PC2 : adresse obtenue | Adresses de `192.168.10.0/24` à partir de `.10` |
| PC3 et PC4 : adresse obtenue | Adresses de `192.168.20.0/24` à partir de `.10` |
| `ping` PC1 vers PC2 | Réussi |
| `ping` PC1 vers PC3 (avant l'ACL) | Réussi, avec un TTL réduit d'une unité |
| `show interfaces trunk` | Gi0/1 en trunking, VLAN autorisés 10 et 20 |

### Questions

1. Pourquoi l'interface physique `Gi0/0` n'a-t-elle pas d'adresse IP ?
2. Quel est le TTL d'une réponse de ping entre deux VLAN ? Qu'en déduisez-vous sur le nombre de routeurs traversés ?
3. À quel endroit (entrée ou sortie, quelle interface) appliquez-vous l'ACL de l'extension, et pourquoi ?

## Travail 09.2 : routage par défaut, PAT et redirection de port (Packet Tracer)

### Objectifs

Configurer une route par défaut, du PAT pour l'accès sortant d'un LAN privé, et une redirection de port pour publier un serveur web interne. Observer la table de traduction.

### Topologie et données

```mermaid
flowchart LR
    LAN["LAN interne 192.168.10.0/24<br/>PC1, Serveur web 192.168.10.20"] --- SW["Switch"]
    SW --- EDGE["EDGE<br/>Gi0/0 : 192.168.10.1<br/>Gi0/1 : 203.0.113.2/30"]
    EDGE --- ISP["ISP<br/>Gi0/0 : 203.0.113.1/30<br/>Gi0/1 : 198.51.100.1/24"]
    ISP --- EXT["PC-Ext 198.51.100.10<br/>Serveur-Ext 198.51.100.20"]
```

| Équipement | Interface | Adresse |
|---|---|---|
| EDGE | Gi0/0 (inside) | `192.168.10.1/24` |
| EDGE | Gi0/1 (outside) | `203.0.113.2/30` |
| ISP | Gi0/0 | `203.0.113.1/30` |
| ISP | Gi0/1 | `198.51.100.1/24` |
| PC1 | Fa0 | `192.168.10.10/24`, passerelle `192.168.10.1` |
| Serveur web interne | Fa0 | `192.168.10.20/24`, passerelle `192.168.10.1` |
| PC-Ext, Serveur-Ext | Fa0 | `198.51.100.10` et `.20`, passerelle `198.51.100.1` |

Le routeur ISP n'a **aucune route** vers `192.168.10.0/24`, comme dans la réalité : les adresses privées ne sont pas routées sur Internet.

### Consignes

1. Construisez la topologie, configurez les adresses IP de toutes les interfaces et des hôtes.
2. Testez `ping 198.51.100.20` depuis PC1 : il échoue. Identifiez la raison (une route est-elle manquante ? laquelle ?).
3. Sur EDGE : ajoutez la route par défaut vers l'ISP. Testez de nouveau : le résultat est-il différent ? Utilisez le mode simulation de Packet Tracer pour repérer où le paquet de réponse est perdu.
4. Configurez le **PAT** sur EDGE pour que le LAN interne partage l'adresse `203.0.113.2`. Testez avec `ping 198.51.100.20` et affichez `show ip nat translations`.
5. Publiez le serveur web interne : configurez une redirection du port TCP 80 de `203.0.113.2` vers `192.168.10.20`. Depuis PC-Ext, ouvrez `http://203.0.113.2` dans le navigateur.
6. Relevez les sorties de `show ip nat translations` et `show ip nat statistics`.

### Critères de réussite

| Test | Résultat attendu |
|---|---|
| `ping 198.51.100.20` depuis PC1 sans NAT | Échec |
| Même test après PAT | Réussi |
| Table de traduction | Entrées ICMP avec la source `203.0.113.2` |
| Navigation depuis PC-Ext vers `http://203.0.113.2` | Page du serveur interne affichée |

### Questions

1. Pourquoi, sans NAT, la requête arrive-t-elle au serveur externe mais pas la réponse ?
2. Quelle adresse source voit le serveur externe quand PC1 le contacte ?
3. Que se passerait-il si deux PC internes utilisaient le même port source ?

## Travail 09.3 : diagnostic sous Linux

### Objectifs

Utiliser les commandes essentielles pour décrire la configuration réseau d'une machine, tester la connectivité, analyser une connexion TCP et capturer une poignée de main.

### Consignes

Exécutez les commandes suivantes dans un terminal et complétez la fiche de relevé. Remplacez `<passerelle>` par votre passerelle réelle.

**Étape 1 : Configuration.**

```bash
ip -br addr
ip route show
resolvectl status | head -20
```

**Étape 2 : Voisins et passerelle.**

```bash
ping -c 4 <passerelle>
ip neigh show
```

**Étape 3 : Chemin et MTU.**

```bash
traceroute -n 8.8.8.8
ping -c 3 -M do -s 1472 8.8.8.8
```

**Étape 4 : DNS.**

```bash
dig www.example.com
dig +short www.example.com @8.8.8.8
dig +trace www.example.com
```

**Étape 5 : Service local et connexion TCP.** Dans un premier terminal :

```bash
python3 -m http.server 8080
```

Dans un second terminal :

```bash
ss -ltn | grep 8080
curl -sI http://127.0.0.1:8080/
sudo tcpdump -ni lo -c 12 'tcp port 8080'
```

(lancez `tcpdump` avant `curl`, ou relancez `curl` pendant la capture.)

### Fiche de relevé

| Élément | Valeur relevée |
|---|---|
| Interface, adresse IP, préfixe | |
| Adresse MAC de l'interface (`ip link`) | |
| Passerelle par défaut | |
| MAC de la passerelle (`ip neigh`) | |
| Serveur DNS utilisé | |
| Nombre de sauts vers `8.8.8.8` | |
| MTU utile mesuré (plus grande taille sans fragmentation, plus 28) | |
| TTL initial de la réponse de la passerelle | |

### Questions

1. Quelle option de `dig` montre les étapes de la délégation, et quelles étapes voyez-vous ?
2. Dans la capture `tcpdump`, identifiez les trois paquets de la poignée de main. Quels drapeaux portent-ils ?
3. Pourquoi `ping -M do -s 1472` teste-t-il un MTU de 1500 ?
4. Que se passe-t-il pour `ss -ltn | grep 8080` une fois le serveur arrêté, et pourquoi ?

## Travail 09.4 : diagnostic sous Windows

### Objectifs

Réaliser les mêmes observations avec les outils Windows et PowerShell, et savoir passer d'une commande classique à son équivalent PowerShell.

### Consignes

Ouvrez PowerShell (ou l'invite de commandes pour les commandes classiques).

**Étape 1 : Configuration.**

```text
ipconfig /all
Get-NetIPConfiguration
```

**Étape 2 : Voisins et routage.**

```text
arp -a
Get-NetNeighbor -AddressFamily IPv4
route print -4
```

**Étape 3 : Connectivité et chemin.**

```text
ping <passerelle>
tracert -d 8.8.8.8
Test-NetConnection 8.8.8.8 -TraceRoute
```

**Étape 4 : DNS et ports.**

```text
nslookup www.example.com
Resolve-DnsName www.example.com -Type A
Test-NetConnection www.example.com -Port 443
ipconfig /flushdns
```

**Étape 5 : Connexions.**

```text
netstat -ano | findstr ESTABLISHED
Get-NetTCPConnection -State Established | Select-Object -First 10
```

### Fiche de relevé

| Élément | Valeur relevée |
|---|---|
| Adresse IPv4, masque et passerelle | |
| Serveur DHCP et durée du bail | |
| Adresse MAC et vitesse de l'interface | |
| Nombre de sauts vers `8.8.8.8` | |
| Résultat de `Test-NetConnection ... -Port 443` (TcpTestSucceeded) | |
| Un processus ayant une connexion établie (PID et port distant) | |

### Questions

1. Que signifie `TcpTestSucceeded : True` et en quoi diffère-t-il d'un simple `ping` ?
2. Retrouvez, dans la table de routage, la route par défaut et sa métrique.
3. Quelle commande PowerShell remplace `arp -a` ? `ipconfig /all` ?
4. À quoi sert `ipconfig /flushdns` ? Dans quel cas l'utiliser ?

## Travail 09.5 : capture et analyse avec Wireshark

### Objectifs

Capturer et reconnaître les protocoles fondamentaux : ARP, DHCP, DNS, TCP, ICMP et HTTP.

### Consignes

1. Lancez Wireshark, choisissez l'interface active et démarrez une capture.
2. Générez du trafic, en cherchant à obtenir chaque protocole de la liste :

| Protocole | Comment le provoquer | Filtre d'affichage |
|---|---|---|
| ARP | Vider le cache (`arp -d *` sous Windows, `sudo ip neigh flush all` sous Linux), puis `ping` de la passerelle | `arp` |
| DHCP | Renouveler le bail (`ipconfig /release` puis `/renew`, ou `sudo dhclient -r; sudo dhclient`) | `dhcp` ou `bootp` |
| DNS | `nslookup www.example.com` | `dns` |
| ICMP | `ping 8.8.8.8` | `icmp` |
| TCP | Ouvrir `http://example.com` | `tcp.flags.syn == 1 && tcp.flags.ack == 0` pour voir les SYN |
| HTTP | Même page, sans HTTPS | `http` |

3. Arrêtez la capture et, pour chaque protocole, relevez un exemple : paquet, adresses, ports, contenu essentiel.
4. Retrouvez le flux d'un même échange TCP avec **Suivre le flux TCP** (menu clic droit) et notez les numéros de séquence initiaux.
5. Enregistrez la capture (`.pcapng`) et rédigez une synthèse d'une page.

### Questions

1. Dans l'échange DHCP, quelles adresses IP source et destination portent le DISCOVER et l'OFFER ?
2. Quelle est l'adresse MAC de destination d'une requête ARP ? Quel est le contenu du champ « cible » ?
3. Combien de temps s'écoule-t-il entre la requête DNS et sa réponse ? Quel port source est utilisé ?
4. En HTTP non chiffré, qu'est-ce qui est visible dans la capture ? Qu'en concluez-vous pour HTTPS ?

> **Attention.** Ne capturez le trafic que sur vos propres réseaux ou avec l'autorisation explicite de leur propriétaire. Une capture peut contenir des mots de passe et des données personnelles : conservez-la en lieu sûr et supprimez-la après l'exercice.

## Travail 09.6 : projet de synthèse : le réseau d'une PME (Packet Tracer)

### Objectifs

Concevoir puis réaliser le réseau d'un petit site : adressage VLSM, VLAN, routage inter-VLAN, DHCP, NAT, ACL, sécurité de base, tests et documentation.

### Cahier des charges

Atlas Conseil ouvre un site. Le bloc `10.20.0.0/24` est alloué. Besoins :

| Service | Hôtes à prévoir | VLAN | Remarques |
|---|---|---|---|
| Postes | 120 | 10 | DHCP, accès Internet |
| Invités | 60 | 20 | DHCP, Internet uniquement, aucun accès aux autres services |
| Serveurs | 30 | 30 | Adresses statiques (DNS, fichiers, web) |
| Administration | 10 | 99 | Accès aux équipements, SSH uniquement |
| Liaison routeur-pare-feu | 2 | - | Liaison point à point |

Le routeur de bordure `EDGE` assure le NAT vers l'adresse `203.0.113.2/30` (fournisseur : `203.0.113.1`). Le serveur web du VLAN 30 doit être accessible depuis Internet sur le port 443.

### Livrables

1. Un **plan d'adressage VLSM** (tableau : nom, VLAN, adresse réseau et masque, plage utilisable, broadcast, passerelle).
2. Un **schéma** du réseau (diagramme Mermaid de type `flowchart`).
3. Le fichier Packet Tracer `.pkt` et les **configurations** (`show running-config` des équipements).
4. Un **plan de tests** (au moins dix tests avec résultat attendu et résultat obtenu).
5. Une **fiche de sécurité** listant les mesures prises (SSH, ports inutilisés, sécurité de port, ACL).

### Consignes

1. Calculez le plan VLSM (allocation du plus grand au plus petit, sans chevauchement).
2. Réalisez la topologie : un routeur de bordure, un switch administrable, au moins deux postes par VLAN, un serveur, un point d'accès ou un PC invité.
3. Configurez dans l'ordre : adressage, VLAN et trunk, sous-interfaces, DHCP (sauf VLAN 30 et 99), PAT et redirection du port 443, ACL, durcissement (SSH, ports inutilisés, `service password-encryption`, bannière).
4. Validez avec le plan de tests : connectivité intra-VLAN, inter-VLAN autorisée, flux interdit refusé, accès Internet des postes, isolation des invités, accès SSH depuis le VLAN 99 seulement, redirection depuis l'extérieur.

### Barème indicatif (20 points)

| Critère | Points |
|---|---|
| Plan d'adressage correct (calculs, absence de chevauchement) | 4 |
| Commutation et routage inter-VLAN fonctionnels | 4 |
| DHCP, NAT et redirection fonctionnels | 4 |
| ACL et sécurité conformes à la politique | 4 |
| Plan de tests et documentation | 4 |
