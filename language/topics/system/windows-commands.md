<div align="center">

# Les commandes Windows : cours complet

Manuel de référence et d'apprentissage sur les commandes Windows : CMD, PowerShell, outils système, réseau, disques, sécurité, registre, diagnostic et automatisation.

Les blocs `bat` s'exécutent dans CMD, les blocs `powershell` dans PowerShell. Dans un fichier de script `.bat` ou `.cmd`, les variables de boucle `%i` s'écrivent `%%i`. Les commandes destructives sont signalées : testez-les d'abord sur une machine virtuelle ou un dossier d'essai.

</div>

# Fondamentaux de Windows et de l'interpréteur CMD

Cette catégorie pose les bases : ce que sont les interfaces en ligne de commande sous Windows, comment ouvrir une console et lire une syntaxe, puis les commandes de CMD qui permettent de découvrir et de configurer son environnement de travail.

## Introduction à Windows et aux interfaces en ligne de commande

### Objectifs d'apprentissage

- Distinguer une interface graphique d'une interface en ligne de commande.
- Distinguer CMD, PowerShell, Windows Terminal et les exécutables système.
- Savoir ouvrir chaque interface, avec ou sans privilèges élevés.
- Savoir lire l'aide d'une commande et en déduire la syntaxe.

### Pourquoi la ligne de commande

La ligne de commande permet de réaliser une tâche de façon rapide, répétable et automatisable. Une opération qui demande dix clics se résume à une ligne que l'on peut enregistrer dans un script, planifier ou exécuter à distance sur cent machines.

### Les quatre notions à ne pas confondre

| Notion | Rôle | Exemple |
|---|---|---|
| Terminal (hôte) | Fenêtre qui affiche le texte et reçoit le clavier | Windows Terminal, console classique |
| Interpréteur (shell) | Programme qui lit et exécute les commandes | `cmd.exe`, `powershell.exe`, `pwsh.exe` |
| Commande interne | Fonction intégrée à l'interpréteur | `dir`, `cd`, `echo` (CMD) |
| Commande externe | Programme distinct, fichier `.exe` | `ping.exe`, `ipconfig.exe`, `robocopy.exe` |

Dans PowerShell, les commandes natives sont appelées cmdlets (`Get-ChildItem`), fonctions ou alias. Un même programme externe, comme `ping.exe`, fonctionne dans CMD et dans PowerShell.

### Les familles d'outils en ligne de commande sous Windows

1. CMD : héritier de MS-DOS, texte brut, langage de script `.bat` / `.cmd`.
2. Windows PowerShell 5.1 (`powershell.exe`) : intégré à Windows 10 et 11, basé sur .NET Framework, manipule des objets.
3. PowerShell 7 et suivants (`pwsh.exe`) : multiplateforme, basé sur .NET moderne, à installer séparément (par exemple avec `winget install Microsoft.PowerShell`).
4. Exécutables d'administration : `sfc`, `DISM`, `diskpart`, `netsh`, `reg`, `schtasks`, etc.
5. Consoles MMC et applets : fichiers `.msc` et `.cpl` lancés depuis la ligne de commande (`services.msc`, `diskmgmt.msc`, `appwiz.cpl`).
6. Outils fournis en option : `wsl`, `ssh`, `curl`, `tar` (livrés avec Windows 10 version 1803 et suivantes pour `curl`, `tar` et le client OpenSSH, ce dernier pouvant être une fonctionnalité facultative selon les versions).
7. Outils externes : `choco`, `scoop`, `7z`, `docker`. Ils ne sont pas natifs et exigent une installation.

### Ouvrir une console

- Touche Windows + R, puis `cmd` ou `powershell`, puis Entrée.
- Menu Démarrer : taper `cmd`, clic droit, « Exécuter en tant qu'administrateur ».
- Windows Terminal (`wt`) : onglets pour CMD, PowerShell et distributions WSL.
- Dans l'Explorateur de fichiers : taper `cmd` dans la barre d'adresse ouvre une console dans le dossier courant.

Pour savoir si la console est élevée :

```bat
net session >nul 2>&1 && (echo Console administrateur) || (echo Console standard)
```

```powershell
([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
```

### Lire une syntaxe

Les documentations utilisent des conventions constantes :

| Notation | Signification |
|---|---|
| `[option]` | Élément facultatif |
| `<valeur>` | Valeur à remplacer par la vôtre |
| `a \| b` | Choisir a ou b |
| `...` | L'élément peut être répété |
| `/option` | Commutateur CMD (barre oblique) |
| `-Parametre` | Paramètre PowerShell (tiret) |

Exemple : `dir [<lecteur>:][<chemin>][<fichier>] [/a[:<attributs>]] [/b] [/s]` signifie que `dir` accepte un chemin facultatif et plusieurs commutateurs facultatifs.

### Pièges fréquents

- Confondre `powershell.exe` (version 5.1) et `pwsh.exe` (version 7).
- Croire qu'une commande PowerShell fonctionne dans CMD : `Get-Process` n'existe pas dans CMD.
- Oublier d'élever les privilèges : l'erreur « Accès refusé » est la plus courante.
- Exécuter une commande destructive (`del`, `rd /s`, `format`) sans l'avoir testée sur un dossier d'essai.

## CMD : découverte et environnement

### Objectifs d'apprentissage

- Maîtriser les commandes d'environnement : `cmd`, `help`, `cls`, `exit`, `ver`, `date`, `time`, `echo`, `prompt`, `title`, `color`, `mode`, `doskey`, `chcp`.
- Utiliser les commandes de contrôle : `set`, `setlocal`, `endlocal`, `call`, `start`, `pause`, `rem`, `::`, `choice`, `shutdown`, `logoff`.
- Connaître les particularités syntaxiques de CMD.

### Particularités de CMD à connaître avant tout

- CMD n'est pas sensible à la casse pour les commandes et les noms de fichiers (`DIR` = `dir`).
- Les commutateurs commencent par `/` ; les chemins utilisent `\`.
- Les noms contenant des espaces doivent être entourés de guillemets : `cd "C:\Program Files"`.
- `Tab` complète les noms de fichiers ; la flèche haut rappelle l'historique ; `F7` affiche l'historique en liste ; `Échap` efface la ligne.
- `Ctrl + C` interrompt une commande en cours ; `Ctrl + S` suspend l'affichage, `Ctrl + Q` le reprend.
- Plusieurs commandes sur une ligne : `cmd1 & cmd2` (toujours), `cmd1 && cmd2` (si succès), `cmd1 || cmd2` (si échec).
- Les wildcards `*` et `?` sont gérés par chaque commande, et non par l'interpréteur (différence avec Linux).
- Une ligne de commande est limitée à 8191 caractères dans CMD.
- La commande `help` seule liste les commandes internes ; `/?` détaille une commande précise.

---

### `cmd`

#### Définition

Lance une nouvelle instance de l'interpréteur de commandes Windows, ou exécute une commande puis se termine.

#### Disponibilité

CMD. Native, toutes versions de Windows (Windows 10, 11, Server). Aucun privilège particulier ; droits élevés si la commande exécutée l'exige.

#### Syntaxe complète

```bat
cmd [/c | /k] [/s] [/q] [/d] [/a | /u] [/t:<fg>] [/e:on | /e:off] [/f:on | /f:off] [/v:on | /v:off] [<chaîne>]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/c <chaîne>` | Exécute la commande puis termine l'instance |
| `/k <chaîne>` | Exécute la commande puis laisse la console ouverte |
| `/s` | Modifie le traitement des guillemets après `/c` ou `/k` |
| `/q` | Désactive l'écho des commandes |
| `/d` | Désactive l'exécution des commandes AutoRun du registre |
| `/a` | Sortie des commandes internes en ANSI |
| `/u` | Sortie des commandes internes en Unicode |
| `/t:<fg>` | Définit les couleurs (voir `color`) |
| `/e:on` ou `/e:off` | Active ou désactive les extensions de commande |
| `/f:on` ou `/f:off` | Active ou désactive la complétion des noms de fichiers |
| `/v:on` ou `/v:off` | Active ou désactive l'expansion retardée des variables |

#### Exemples simples

```bat
cmd
cmd /c echo Bonjour
cmd /k echo Console ouverte
```

#### Exemples intermédiaires

```bat
cmd /c "dir C:\Windows /b | find /c /v """
cmd /v:on /c "set X=1 & set X=2 & echo !X!"
cmd /t:0A /k title Console verte
```

#### Exemples avancés

```bat
cmd /d /q /c "for %i in (1 2 3) do @echo Valeur %i"
cmd /u /c dir C:\ > liste_unicode.txt
```

#### Résultats attendus

Une nouvelle invite apparaît pour `cmd` ; avec `/c`, la sortie de la commande s'affiche puis le contrôle revient à la console d'origine. Le niveau d'erreur de la commande exécutée est renvoyé.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| La console se ferme immédiatement | Utilisation de `/c` | Utiliser `/k` |
| Guillemets mal interprétés | Plusieurs guillemets dans la chaîne | Entourer toute la chaîne de guillemets ou utiliser `/s` |

#### Précautions

Chaque `cmd` imbriqué crée un nouvel environnement : les variables modifiées dedans disparaissent à la sortie (`exit`).

#### Commandes associées

`exit`, `start`, `call`, `powershell`.

#### Référence

Documentation Microsoft Learn : « cmd » (Windows Commands).

---

### `help` et `/?`

#### Définition

`help` affiche la liste des commandes internes ou l'aide d'une commande. `/?` placé après une commande affiche son aide détaillée.

#### Disponibilité

CMD. Native. Aucun privilège.

#### Syntaxe complète

```bat
help
help <commande>
<commande> /?
```

#### Paramètres et options

`help` n'accepte qu'un nom de commande facultatif. Il ne couvre que les commandes internes et un sous-ensemble des outils externes (`help` renvoie pour une commande externe un message invitant à utiliser `/?`).

#### Exemples simples

```bat
help
help dir
dir /?
```

#### Exemples intermédiaires

```bat
help | more
help | find /i "copy"
robocopy /? > aide_robocopy.txt
```

#### Exemples avancés

```bat
for /f "tokens=1" %c in ('help ^| findstr /r "^[A-Z]"') do @echo %c
```

#### Résultats attendus

Une liste de commandes avec une description d'une ligne (`help`) ou la syntaxe complète d'une commande (`/?`).

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Cette commande n'est pas prise en charge par l'utilitaire d'aide » | Commande externe | Utiliser `<commande> /?` |
| Texte défilant trop vite | Aide longue | Ajouter `\| more` |

#### Précautions

Aucune.

#### Commandes associées

`Get-Help` (PowerShell), `more`.

#### Référence

Microsoft Learn : « help » (Windows Commands).

---

### `cls`

#### Définition

Efface le contenu de la fenêtre de console.

#### Disponibilité

CMD. Interne. Aucun privilège. Dans PowerShell, `cls` est un alias de `Clear-Host`.

#### Syntaxe complète

```bat
cls
```

#### Paramètres et options

Aucun.

#### Exemples simples

```bat
cls
echo Écran propre
cls & echo Nouveau départ
```

#### Exemples intermédiaires

```bat
@echo off
cls
echo === Menu ===
pause
```

#### Exemples avancés

```bat
for /l %i in (1,1,3) do @(cls & echo Étape %i & timeout /t 1 >nul)
```

#### Résultats attendus

La fenêtre est vidée ; l'historique défilant est généralement conservé dans le tampon.

#### Erreurs fréquentes

Aucune erreur typique ; lors d'une redirection vers un fichier, `cls` peut écrire un caractère de contrôle.

#### Précautions

Dans un script, `cls` efface aussi les messages d'erreur : à placer avec soin.

#### Commandes associées

`Clear-Host`, `echo.`.

#### Référence

Microsoft Learn : « cls ».

---

### `exit`

#### Définition

Quitte l'interpréteur de commandes, ou le script en cours avec `/b`, en renvoyant éventuellement un code de sortie.

#### Disponibilité

CMD (et PowerShell avec `exit`). Interne. Aucun privilège.

#### Syntaxe complète

```bat
exit [/b] [<code>]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/b` | Quitte le script ou la sous-routine courante, sans fermer la console |
| `<code>` | Entier renvoyé comme niveau d'erreur |

#### Exemples simples

```bat
exit
exit 0
exit 3
```

#### Exemples intermédiaires

```bat
rem Contenu de test.cmd
@echo off
echo Avant
exit /b 5
echo Jamais affiché
```

Après l'exécution, `echo %errorlevel%` affiche `5`.

#### Exemples avancés

```bat
@echo off
call :verifier
if errorlevel 1 echo Echec & exit /b 1
echo Succès
exit /b 0

:verifier
if exist "C:\Windows\notepad.exe" (exit /b 0) else (exit /b 1)
```

#### Résultats attendus

Fermeture de la console ou retour au script appelant ; le code est lisible dans `%errorlevel%`.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| La console se ferme dans un script | `exit` utilisé sans `/b` | Utiliser `exit /b` |

#### Précautions

Un `exit` sans `/b` dans un fichier lancé par double-clic ferme la fenêtre avant que vous ne lisiez le résultat.

#### Commandes associées

`goto :eof`, `call`, `errorlevel`.

#### Référence

Microsoft Learn : « exit ».

---

### `ver`

#### Définition

Affiche la version du système d'exploitation (numéro de build).

#### Disponibilité

CMD. Interne. Aucun privilège.

#### Syntaxe complète

```bat
ver
```

#### Paramètres et options

Aucun.

#### Exemples simples

```bat
ver
ver > version.txt
ver | find "10."
```

#### Exemples intermédiaires

```bat
for /f "tokens=4-5 delims=. " %i in ('ver') do @echo Version %i.%j
```

#### Exemples avancés

```bat
for /f "tokens=2 delims=[]" %v in ('ver') do @for /f "tokens=2" %n in ("%v") do @echo Numéro complet : %n
```

#### Résultats attendus

Une ligne de la forme `Microsoft Windows [Version 10.0.xxxxx.xxxx]`. Les builds supérieurs à 22000 correspondent à Windows 11 ; le numéro de version majeure reste 10.0.

#### Erreurs fréquentes

Interpréter `10.0` comme preuve d'un Windows 10 : Windows 11 affiche aussi `10.0`.

#### Précautions

Aucune.

#### Commandes associées

`systeminfo`, `winver`, `Get-ComputerInfo`.

#### Référence

Microsoft Learn : « ver ».

---

### `date` et `time`

#### Définition

`date` affiche ou modifie la date système ; `time` affiche ou modifie l'heure système.

#### Disponibilité

CMD. Internes. Modifier la date ou l'heure exige les droits administrateur.

#### Syntaxe complète

```bat
date [/t | <jj-mm-aaaa>]
time [/t | <hh:mm:ss>]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/t` | Affiche seulement, sans demander de nouvelle valeur |

#### Exemples simples

```bat
date /t
time /t
echo %date% %time%
```

#### Exemples intermédiaires

```bat
echo Sauvegarde du %date% à %time% >> journal.txt
set JOUR=%date:~0,2%
set MOIS=%date:~3,2%
echo Jour %JOUR% mois %MOIS%
```

Le découpage `%date:~0,2%` suppose un format `jj/mm/aaaa` ; il varie selon les paramètres régionaux.

#### Exemples avancés

```powershell
Get-Date -Format "yyyy-MM-dd_HH-mm-ss"
```

La méthode PowerShell est indépendante des paramètres régionaux et à préférer pour nommer un fichier de sauvegarde.

#### Résultats attendus

Date et heure sous la forme régionale de l'utilisateur.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Un privilège obligatoire n'est pas détenu par le client » | Tentative de modification sans droits | Console administrateur |
| Valeurs décalées dans un script | Format régional différent | Utiliser `Get-Date -Format` ou `wmic`/CIM |

#### Précautions

Modifier l'heure système peut désynchroniser Kerberos et les certificats. Sur un poste en domaine ou synchronisé, l'heure est corrigée automatiquement.

#### Commandes associées

`Get-Date`, `w32tm`, `tzutil`.

#### Référence

Microsoft Learn : « date », « time ».

---

### `echo`

#### Définition

Affiche un message, ou active/désactive l'affichage des commandes d'un script.

#### Disponibilité

CMD (et alias `Write-Output` dans PowerShell). Interne. Aucun privilège.

#### Syntaxe complète

```bat
echo [on | off]
echo [<message>]
echo.
@echo off
```

#### Paramètres et options

| Forme | Effet |
|---|---|
| `echo on` / `echo off` | Active ou désactive l'écho des commandes |
| `@` devant une commande | Supprime l'écho de cette seule ligne |
| `echo.` | Affiche une ligne vide |
| `echo %VARIABLE%` | Affiche la valeur d'une variable |

#### Exemples simples

```bat
echo Bonjour le monde
echo.
echo %USERNAME%
```

#### Exemples intermédiaires

```bat
echo Ligne 1 > fichier.txt
echo Ligne 2 >> fichier.txt
type fichier.txt
```

#### Exemples avancés

```bat
echo Message avec ^& esperluette > fichier.txt
echo ^<balise^> >> fichier.txt
echo 100%% terminé
```

Pour afficher un caractère spécial (`& | < > ^`), on le précède de `^` ; dans un script, un `%` littéral s'écrit `%%`.

#### Résultats attendus

Le texte apparaît à l'écran ou dans le fichier cible. `echo` sans argument affiche l'état courant (`ECHO est activé.`).

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Espace final dans le fichier | `echo texte > f.txt` ajoute l'espace avant `>` | Écrire `echo texte> f.txt` |
| « ECHO est désactivé » affiché | Écho d'une variable vide | Utiliser `echo(%VAR%` |

#### Précautions

`echo y | commande` peut répondre automatiquement à une confirmation, ce qui supprime une garde-fou ; à utiliser sur des commandes sûres.

#### Commandes associées

`type`, `Write-Output`, `Write-Host`, `set`.

#### Référence

Microsoft Learn : « echo ».

---

### `prompt`

#### Définition

Modifie l'invite de commandes (le texte affiché avant le curseur).

#### Disponibilité

CMD. Interne. Aucun privilège. Effet limité à la session.

#### Syntaxe complète

```bat
prompt [<texte>]
```

#### Paramètres et options (codes spéciaux)

| Code | Affichage |
|---|---|
| `$P` | Lecteur et chemin courant |
| `$G` | Caractère `>` |
| `$D` | Date |
| `$T` | Heure |
| `$V` | Version de Windows |
| `$N` | Lecteur courant |
| `$_` | Retour à la ligne |
| `$$` | Caractère `$` |
| `$S` | Espace |
| `$E` | Code d'échappement ANSI |
| `$A`, `$B`, `$C`, `$F`, `$H`, `$L`, `$Q` | `&`, `\|`, `(`, `)`, retour arrière, `<`, `=` |

#### Exemples simples

```bat
prompt $P$G
prompt Commande$G$S
prompt $D $T$_$P$G
```

#### Exemples intermédiaires

```bat
prompt [$T] $P$_$$ 
prompt $E[32m$P$E[0m$G
```

#### Exemples avancés

```bat
setx PROMPT "$P$G" 
```

`setx PROMPT` rend l'invite persistante pour les consoles ouvertes ensuite.

#### Résultats attendus

L'invite change immédiatement ; `prompt` sans argument rétablit `$P$G`.

#### Erreurs fréquentes

Une invite trop longue réduit l'espace de saisie ; revenir à `prompt` seul.

#### Précautions

Aucun risque. Les codes ANSI exigent un terminal qui les interprète (Windows Terminal, console moderne).

#### Commandes associées

`title`, `color`, fonction `prompt` de PowerShell.

#### Référence

Microsoft Learn : « prompt ».

---

### `title`

#### Définition

Change le titre de la fenêtre de console.

#### Disponibilité

CMD. Interne. Aucun privilège.

#### Syntaxe complète

```bat
title <chaîne>
```

#### Exemples simples

```bat
title Mon terminal
title Sauvegarde en cours
title %CD%
```

#### Exemples intermédiaires

```bat
@echo off
title Traitement du dossier %CD%
dir /b
```

#### Exemples avancés

```bat
for /l %i in (1,1,5) do @(title Étape %i sur 5 & timeout /t 1 >nul)
```

#### Résultats attendus

Le titre de la fenêtre ou de l'onglet est modifié pour la session.

#### Erreurs fréquentes

Dans Windows Terminal, le titre peut être écrasé par le profil ; régler `suppressApplicationTitle` dans les paramètres.

#### Précautions

Aucune.

#### Commandes associées

`$Host.UI.RawUI.WindowTitle` (PowerShell), `color`.

#### Référence

Microsoft Learn : « title ».

---

### `color`

#### Définition

Définit la couleur de fond et de texte de la console.

#### Disponibilité

CMD. Interne. Aucun privilège.

#### Syntaxe complète

```bat
color [<fond><texte>]
```

#### Paramètres et options

Deux chiffres hexadécimaux : le premier pour le fond, le second pour le texte.

| Code | Couleur | Code | Couleur |
|---|---|---|---|
| 0 | Noir | 8 | Gris |
| 1 | Bleu | 9 | Bleu clair |
| 2 | Vert | A | Vert clair |
| 3 | Turquoise | B | Turquoise clair |
| 4 | Rouge | C | Rouge clair |
| 5 | Violet | D | Violet clair |
| 6 | Jaune | E | Jaune clair |
| 7 | Blanc | F | Blanc brillant |

#### Exemples simples

```bat
color 0A
color 1F
color
```

#### Exemples intermédiaires

```bat
color 4F & echo ATTENTION
color 07
```

#### Exemples avancés

```bat
@echo off
color 2F
echo Étape réussie
timeout /t 2 >nul
color 07
```

#### Résultats attendus

Les couleurs changent pour toute la fenêtre. `color` sans argument rétablit les couleurs d'origine.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Aucun changement, `ERRORLEVEL` 1 | Fond et texte identiques (par exemple `00`) | Choisir deux couleurs différentes |

#### Précautions

Dans Windows Terminal, les palettes du profil peuvent modifier le rendu des codes.

#### Commandes associées

`prompt` (codes ANSI), `Write-Host -ForegroundColor` (PowerShell).

#### Référence

Microsoft Learn : « color ».

---

### `mode`

#### Définition

Configure les périphériques système : console, ports série, imprimantes et page de codes.

#### Disponibilité

CMD. Externe (`mode.com`). Aucun privilège pour la console.

#### Syntaxe complète

```bat
mode [con[:] [cols=<c>] [lines=<l>]]
mode con codepage [/status]
mode COM<n> [baud=<b>] [parity=<p>] [data=<d>] [stop=<s>]
```

#### Exemples simples

```bat
mode con
mode con cols=120 lines=40
mode con codepage /status
```

#### Exemples intermédiaires

```bat
mode con cols=80 lines=25
mode COM1
```

#### Exemples avancés

```bat
mode COM3 baud=9600 parity=n data=8 stop=1
```

#### Résultats attendus

`mode con` affiche l'état de la console (lignes, colonnes, vitesse de répétition, page de codes).

#### Erreurs fréquentes

« Périphérique inexistant » si le port COM n'existe pas.

#### Précautions

Dans Windows Terminal, le redimensionnement par `mode con` est souvent sans effet visible.

#### Commandes associées

`chcp`, `Get-CimInstance Win32_SerialPort`.

#### Référence

Microsoft Learn : « mode ».

---

### `doskey`

#### Définition

Gère l'historique des commandes et crée des macros (alias) pour CMD.

#### Disponibilité

CMD. Externe (`doskey.exe`). Aucun privilège. Les macros sont limitées à la session.

#### Syntaxe complète

```bat
doskey [/reinstall] [/listsize=<n>] [/macros[:all | :<exe>]] [/history] [/insert | /overstrike] [/exename=<exe>] [/macrofile=<fichier>] [<nom>=[<texte>]]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/history` | Affiche l'historique |
| `/listsize=<n>` | Taille de l'historique |
| `/macros` | Liste les macros |
| `/macrofile=<f>` | Charge des macros depuis un fichier |
| `/reinstall` | Efface l'historique |
| `$1` à `$9`, `$*` | Paramètres d'une macro |
| `$T` | Séparateur de commandes dans une macro |

#### Exemples simples

```bat
doskey ll=dir /a $*
doskey /history
doskey /macros
```

#### Exemples intermédiaires

```bat
doskey cdd=cd /d $1
doskey ..=cd ..
doskey ip=ipconfig /all $T echo Fin
```

#### Exemples avancés

```bat
doskey /macrofile=%USERPROFILE%\macros.doskey
cmd /k doskey /macrofile=C:\Outils\macros.doskey
```

#### Résultats attendus

La macro se comporte comme une commande personnalisée dans la session courante.

#### Erreurs fréquentes

Macro non reconnue dans un script : `doskey` ne s'applique qu'aux saisies interactives.

#### Précautions

Les macros ne sont pas persistantes ; pour les conserver, utiliser la clé de registre `HKCU\Software\Microsoft\Command Processor\AutoRun` (à manier avec prudence).

#### Commandes associées

`Set-Alias` (PowerShell), `F7`.

#### Référence

Microsoft Learn : « doskey ».

---

### `chcp`

#### Définition

Affiche ou change la page de codes active de la console, qui détermine l'affichage des accents.

#### Disponibilité

CMD. Externe (`chcp.com`). Aucun privilège.

#### Syntaxe complète

```bat
chcp [<page>]
```

#### Paramètres et options

| Page | Jeu de caractères |
|---|---|
| 437 | États-Unis (historique) |
| 850 | Europe occidentale (DOS) |
| 1252 | Europe occidentale (ANSI) |
| 65001 | UTF-8 |

#### Exemples simples

```bat
chcp
chcp 65001
chcp 850
```

#### Exemples intermédiaires

```bat
chcp 65001 >nul
type fichier_utf8.txt
```

#### Exemples avancés

```bat
@echo off
for /f "tokens=2 delims=:" %p in ('chcp') do set ANCIEN=%p
chcp 65001 >nul
echo Caractères accentués : é à ç
chcp %ANCIEN% >nul
```

Dans un fichier `.cmd`, doubler les `%` : `%%p`.

#### Résultats attendus

`Page de codes active : 850` (par exemple). Après changement, les accents s'affichent correctement si la police les prend en charge.

#### Erreurs fréquentes

| Symptôme | Cause | Solution |
|---|---|---|
| Accents illisibles | Fichier en UTF-8 lu en 850 | `chcp 65001` |
| Caractères carrés | Police inadaptée | Utiliser Consolas ou Cascadia |

#### Précautions

Certains anciens programmes se comportent mal en UTF-8 (65001).

#### Commandes associées

`mode con codepage`, `[Console]::OutputEncoding` (PowerShell).

#### Référence

Microsoft Learn : « chcp ».

---

### `set`, `setlocal`, `endlocal`

#### Définition

`set` affiche, crée ou supprime des variables d'environnement ; `setlocal` ouvre une zone de variables locales à un script ; `endlocal` la referme et restaure l'environnement précédent.

#### Disponibilité

CMD. Internes. Aucun privilège. La commande `set` n'écrit pas durablement ; voir `setx` (partie sur l'environnement).

#### Syntaxe complète

```bat
set [<variable>[=[<valeur>]]]
set /a <expression>
set /p <variable>=<invite>
setlocal [enableextensions | disableextensions] [enabledelayedexpansion | disabledelayedexpansion]
endlocal
```

#### Paramètres et options

| Forme | Effet |
|---|---|
| `set` | Liste toutes les variables |
| `set P` | Liste les variables dont le nom commence par P |
| `set X=` | Supprime la variable X |
| `set /a` | Évalue une expression arithmétique entière |
| `set /p` | Demande une saisie à l'utilisateur |
| `setlocal enabledelayedexpansion` | Active `!variable!` |

#### Exemples simples

```bat
set NOM=Alice
echo %NOM%
set NOM=
```

#### Exemples intermédiaires

```bat
set /a TOTAL=5*4+2
echo %TOTAL%
set /p REPONSE=Votre prénom : 
echo Bonjour %REPONSE%
```

#### Exemples avancés

```bat
@echo off
setlocal enabledelayedexpansion
set SOMME=0
for %%i in (1 2 3 4) do (
    set /a SOMME+=%%i
    echo Somme intermédiaire : !SOMME!
)
echo Somme finale : %SOMME%
endlocal
```

#### Résultats attendus

La variable est disponible tant que la console ou le bloc `setlocal` est actif. `set /a` n'affiche pas son résultat dans un script, sauf avec `echo`.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| `%SOMME%` reste inchangé dans une boucle | Expansion immédiate des `%` | `setlocal enabledelayedexpansion` et `!SOMME!` |
| Espace dans la valeur | `set X = 5` crée la variable `X ` | Écrire `set X=5` |

#### Précautions

Les variables modifiées avec `set` n'existent que dans la session ; `set /a` ne gère pas les décimaux.

#### Commandes associées

`setx`, `$env:` (PowerShell), `Set-Variable`.

#### Référence

Microsoft Learn : « set », « setlocal », « endlocal ».

---

### `call`

#### Définition

Appelle un autre script ou une sous-routine (label) depuis un script, puis reprend l'exécution.

#### Disponibilité

CMD. Interne. Aucun privilège.

#### Syntaxe complète

```bat
call [<lecteur>:][<chemin>]<script> [<paramètres>]
call :<label> [<paramètres>]
```

#### Exemples simples

```bat
call autre.cmd
call :dire Bonjour
call C:\Scripts\outil.bat arg1 arg2
```

#### Exemples intermédiaires

```bat
@echo off
call :additionner 3 4
echo Résultat : %RES%
exit /b

:additionner
set /a RES=%1+%2
exit /b
```

#### Exemples avancés

```bat
@echo off
set VAR=Valeur
call echo %%VAR%%
```

#### Résultats attendus

Le script appelé s'exécute, puis le contrôle revient à la ligne suivant `call`. Sans `call`, un script lancé depuis un script ne rend pas la main (si ce n'est pas un `.exe`).

#### Erreurs fréquentes

« Le système ne trouve pas l'étiquette de lot spécifiée » : label absent ou mal orthographié (le `:` est obligatoire dans `call :label`).

#### Précautions

Terminer chaque sous-routine par `exit /b` ou `goto :eof`, sinon l'exécution continue dans la routine suivante.

#### Commandes associées

`goto`, `start`, `exit /b`.

#### Référence

Microsoft Learn : « call ».

---

### `start`

#### Définition

Lance un programme, un document ou une URL dans une fenêtre séparée ou en arrière-plan.

#### Disponibilité

CMD. Interne. Droits élevés non fournis automatiquement.

#### Syntaxe complète

```bat
start ["<titre>"] [/d <chemin>] [/i] [/min | /max] [/separate | /shared] [/low | /normal | /high | /realtime | /abovenormal | /belownormal] [/node <n>] [/affinity <masque>] [/wait] [/b] [<commande> [<paramètres>]]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `"<titre>"` | Titre de la fenêtre (à fournir avant tout chemin entre guillemets) |
| `/d <chemin>` | Dossier de démarrage |
| `/min`, `/max` | Fenêtre réduite ou agrandie |
| `/wait` | Attend la fin du programme |
| `/b` | Ne crée pas de nouvelle fenêtre |
| `/low`, `/normal`, `/high`, `/abovenormal`, `/belownormal`, `/realtime` | Priorité |
| `/affinity <masque>` | Masque hexadécimal de processeurs |

#### Exemples simples

```bat
start notepad
start https://learn.microsoft.com
start .
```

#### Exemples intermédiaires

```bat
start "" "C:\Program Files\Mon Appli\appli.exe"
start /min cmd /c robocopy C:\Donnees D:\Sauvegarde /E
start /wait notepad rapport.txt
```

#### Exemples avancés

```bat
start /low /affinity 3 "Tache lourde" cmd /c traitement.cmd
```

#### Résultats attendus

Le programme s'ouvre ; avec `/wait`, le script attend sa fermeture.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Une fenêtre vide s'ouvre | Chemin entre guillemets pris pour le titre | Ajouter `""` avant le chemin |
| Programme introuvable | Chemin incorrect | Fournir le chemin complet |

#### Précautions

La priorité `/realtime` peut rendre le système instable.

#### Commandes associées

`Start-Process`, `call`, `explorer`.

#### Référence

Microsoft Learn : « start ».

---

### `pause`

#### Définition

Suspend l'exécution d'un script et affiche « Appuyez sur une touche pour continuer ».

#### Disponibilité

CMD. Interne. Aucun privilège.

#### Syntaxe complète

```bat
pause
```

#### Exemples simples

```bat
pause
pause >nul
echo Fin & pause
```

#### Exemples intermédiaires

```bat
@echo off
echo Vérifiez les paramètres ci-dessus.
pause
echo Suite du traitement
```

#### Exemples avancés

```bat
@echo off
echo Appuyez sur une touche pour lancer la sauvegarde...
pause >nul
robocopy C:\Donnees D:\Sauvegarde /E
```

#### Résultats attendus

Le script s'arrête jusqu'à l'appui sur une touche.

#### Erreurs fréquentes

Le script bloque dans une tâche planifiée : retirer `pause` des scripts automatisés.

#### Précautions

Ne jamais laisser de `pause` dans un script exécuté sans utilisateur.

#### Commandes associées

`timeout`, `choice`, `Read-Host`.

#### Référence

Microsoft Learn : « pause ».

---

### `rem` et `::`

#### Définition

Insèrent des commentaires dans un script, ignorés à l'exécution.

#### Disponibilité

CMD. Internes. Aucun privilège.

#### Syntaxe complète

```bat
rem <commentaire>
:: <commentaire>
```

#### Exemples simples

```bat
rem Ceci est un commentaire
:: Ceci aussi
@echo off
```

#### Exemples intermédiaires

```bat
@echo off
rem --- Sauvegarde quotidienne ---
robocopy C:\Donnees D:\Sauvegarde /E
```

#### Exemples avancés

```bat
@echo off
(
  rem Bloc entre parenthèses : utiliser rem
  echo Dans le bloc
)
```

#### Résultats attendus

Aucune sortie : les lignes de commentaire n'ont pas d'effet.

#### Erreurs fréquentes

`::` à l'intérieur d'un bloc entre parenthèses (`( ... )`) ou d'une boucle `for` peut provoquer une erreur de syntaxe : préférer `rem` dans les blocs.

#### Précautions

`::` est en réalité un label invalide, non une vraie commande ; il est plus rapide mais moins sûr que `rem`.

#### Commandes associées

`#` (commentaire PowerShell).

#### Référence

Microsoft Learn : « rem ».

---

### `choice`

#### Définition

Affiche une invite et attend un choix parmi une liste de touches ; renvoie l'index du choix dans `ERRORLEVEL`.

#### Disponibilité

CMD. Externe (`choice.exe`), disponible depuis Windows Vista. Aucun privilège.

#### Syntaxe complète

```bat
choice [/c <choix>] [/n] [/cs] [/t <délai> /d <choix>] [/m <texte>]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/c <choix>` | Liste des touches (par défaut `OJN` selon la langue) |
| `/n` | Masque la liste des choix |
| `/cs` | Sensible à la casse |
| `/t <s>` | Délai en secondes avant le choix par défaut |
| `/d <c>` | Choix par défaut après le délai |
| `/m <texte>` | Message d'invite |

#### Exemples simples

```bat
choice
choice /c ON /m "Continuer ?"
echo %errorlevel%
```

#### Exemples intermédiaires

```bat
@echo off
choice /c 123 /m "Votre choix (1, 2 ou 3) "
if errorlevel 3 goto trois
if errorlevel 2 goto deux
if errorlevel 1 goto un
:un
echo Choix 1
goto fin
:deux
echo Choix 2
goto fin
:trois
echo Choix 3
:fin
```

#### Exemples avancés

```bat
choice /c ON /t 10 /d N /m "Lancer la mise à jour ? (annulation auto dans 10 s) "
if errorlevel 2 (echo Annulé) else (echo Lancement)
```

#### Résultats attendus

`ERRORLEVEL` vaut 1 pour la première touche de la liste, 2 pour la deuxième, etc.

#### Erreurs fréquentes

Tester `if errorlevel` dans le mauvais ordre : `if errorlevel n` est vrai pour toute valeur supérieure ou égale à n, il faut donc tester du plus grand au plus petit.

#### Précautions

Sur d'anciens Windows (XP), `choice` n'existe pas.

#### Commandes associées

`set /p`, `Read-Host`, `$Host.UI.PromptForChoice`.

#### Référence

Microsoft Learn : « choice ».

---

### `shutdown`

#### Définition

Arrête, redémarre, met en veille prolongée ou déconnecte l'ordinateur local ou distant.

#### Disponibilité

CMD et PowerShell. Externe (`shutdown.exe`). Droits administrateur pour agir sur un autre poste ; l'arrêt local est généralement permis.

#### Syntaxe complète

```bat
shutdown [/i | /l | /s | /sg | /r | /g | /a | /p | /h | /e | /o] [/hybrid] [/soft] [/fw] [/f] [/m \\<ordinateur>] [/t <secondes>] [/d [p|u:]<xx>:<yy>] [/c "<commentaire>"]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/s` | Arrêt |
| `/r` | Redémarrage |
| `/l` | Fermeture de session |
| `/h` | Veille prolongée |
| `/a` | Annule un arrêt programmé |
| `/p` | Arrêt immédiat sans avertissement |
| `/f` | Force la fermeture des applications |
| `/t <s>` | Délai en secondes (par défaut 30, maximum 315 360 000) |
| `/m \\<pc>` | Cible un ordinateur distant |
| `/c "<texte>"` | Commentaire affiché |
| `/o` | Redémarre vers les options de démarrage avancées |
| `/fw` | Redémarre vers le micrologiciel (UEFI) |
| `/hybrid` | Arrêt hybride (démarrage rapide) avec `/s` |
| `/i` | Interface graphique |

#### Exemples simples

```bat
shutdown /s /t 60
shutdown /a
shutdown /r /t 0
```

#### Exemples intermédiaires

```bat
shutdown /s /t 3600 /c "Arrêt programmé dans une heure"
shutdown /l
shutdown /h
```

#### Exemples avancés

```bat
shutdown /r /f /t 120 /m \\POSTE02 /c "Maintenance planifiée"
shutdown /r /o /t 0
```

#### Résultats attendus

Une notification annonce l'arrêt ou le redémarrage ; `shutdown /a` affiche l'annulation.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Accès refusé (5) » | Pas de droits sur la cible | Droits administrateur, règle de pare-feu et service distant |
| Impossible d'annuler | Délai à 0 | Prévoir un délai avant d'agir |

#### Précautions

`/f` ferme les programmes sans enregistrer : perte de données possible. Un redémarrage forcé sur un serveur interrompt les utilisateurs connectés.

#### Commandes associées

`logoff`, `Restart-Computer`, `Stop-Computer`.

#### Référence

Microsoft Learn : « shutdown ».

---

### `logoff`

#### Définition

Ferme une session utilisateur sur l'ordinateur local ou sur un serveur Bureau à distance.

#### Disponibilité

CMD et PowerShell. Externe (`logoff.exe`). Absente de certaines éditions Famille ; `shutdown /l` reste l'alternative. Droits administrateur pour fermer la session d'un autre utilisateur.

#### Syntaxe complète

```bat
logoff [<ID_session> | <nom_session>] [/server:<nom_serveur>] [/v] [/visible]
```

#### Exemples simples

```bat
logoff
logoff 2
logoff /v
```

#### Exemples intermédiaires

```bat
query user
logoff 3 /server:SRV01
```

#### Exemples avancés

```bat
for /f "skip=1 tokens=3" %i in ('query user') do @echo Session %i
```

#### Résultats attendus

La session ciblée est fermée ; `/v` affiche des informations détaillées.

#### Erreurs fréquentes

« Erreur 5 : accès refusé » : droits insuffisants ou session d'un autre utilisateur.

#### Précautions

Les documents non enregistrés de la session fermée sont perdus.

#### Commandes associées

`shutdown /l`, `query user`, `tsdiscon`.

#### Référence

Microsoft Learn : « logoff ».

# Fichiers et traitement de texte avec CMD

Cette catégorie couvre la navigation dans l'arborescence, la création, la copie, le déplacement et la suppression de fichiers et de dossiers, puis la recherche, le tri, la comparaison et la transformation de texte.

## CMD : navigation et gestion des fichiers

### Objectifs d'apprentissage

- Se déplacer dans l'arborescence et lister son contenu.
- Créer, copier, déplacer, renommer et supprimer fichiers et dossiers.
- Maîtriser `robocopy`, l'outil de copie robuste de référence.
- Manipuler attributs, liens, lecteurs virtuels et métadonnées.

### Notions de chemins

| Type | Exemple | Remarque |
|---|---|---|
| Absolu | `C:\Windows\System32` | Part de la racine du lecteur |
| Relatif | `..\Documents` | Dépend du dossier courant |
| Dossier courant | `.` | |
| Dossier parent | `..` | |
| UNC | `\\serveur\partage\dossier` | Partage réseau |
| Préfixe long | `\\?\C:\chemin\très\long` | Dépasse la limite de 260 caractères |

Un chemin contenant un espace doit être entouré de guillemets. Pour changer de lecteur en même temps que de dossier, utiliser `cd /d`.

---

### `dir`

#### Définition

Affiche la liste des fichiers et sous-dossiers d'un répertoire.

#### Disponibilité

CMD. Interne. Aucun privilège particulier (dans PowerShell : alias de `Get-ChildItem`).

#### Syntaxe complète

```bat
dir [<lecteur>:][<chemin>][<fichier>] [/a[[:]<attributs>]] [/b] [/c] [/d] [/l] [/n] [/o[[:]<tri>]] [/p] [/q] [/r] [/s] [/t[[:]<champ>]] [/w] [/x] [/4]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/a:<attr>` | Filtre par attributs : `d` dossiers, `h` cachés, `s` système, `r` lecture seule, `a` archive ; `-` devant pour exclure |
| `/b` | Format simple (noms seuls) |
| `/s` | Inclut les sous-dossiers |
| `/o:<tri>` | Tri : `n` nom, `e` extension, `d` date, `s` taille ; `-` pour inverser |
| `/t:<champ>` | Champ de date : `c` création, `a` dernier accès, `w` dernière écriture |
| `/w` | Affichage large en colonnes |
| `/p` | Pause à chaque page |
| `/q` | Affiche le propriétaire |
| `/r` | Affiche les flux de données alternatifs |
| `/x` | Affiche les noms courts 8.3 |
| `/c` | Séparateur de milliers (par défaut) ; `/-c` le retire |
| `/l` | Minuscules |

#### Exemples simples

```bat
dir
dir /w
dir C:\Windows
```

#### Exemples intermédiaires

```bat
dir /a:h /b
dir /o:-s /b *.log
dir /s /b *.txt
```

#### Exemples avancés

```bat
dir /s /a:-d /o:-s C:\Users /b > gros_fichiers.txt
dir /a:d /b /s "%USERPROFILE%\Documents" | find /c /v ""
dir /t:w /o:-d /b C:\Logs
```

#### Résultats attendus

Pour chaque entrée : date, heure, `<DIR>` pour un dossier ou la taille en octets, puis le nom. Les dernières lignes indiquent le nombre de fichiers, le total en octets et l'espace libre.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Fichier introuvable » | Filtre sans correspondance | Vérifier le motif et le dossier |
| « Le chemin d'accès spécifié est introuvable » | Chemin erroné | Vérifier l'orthographe, les guillemets |

#### Précautions

Avec `/s` sur un gros disque, la sortie peut être très longue : rediriger vers un fichier.

#### Commandes associées

`tree`, `where`, `Get-ChildItem`.

#### Référence

Microsoft Learn : « dir ».

---

### `cd` et `chdir`

#### Définition

Affiche ou change le dossier courant. `chdir` est un synonyme de `cd`.

#### Disponibilité

CMD. Interne. Aucun privilège (dans PowerShell : alias de `Set-Location`).

#### Syntaxe complète

```bat
cd [/d] [<lecteur>:][<chemin>]
cd ..
cd \
cd
```

#### Paramètres et options

| Forme | Effet |
|---|---|
| `cd` seul | Affiche le dossier courant |
| `cd ..` | Remonte d'un niveau |
| `cd \` | Va à la racine du lecteur |
| `/d` | Change aussi de lecteur |
| `cd %USERPROFILE%` | Va au dossier utilisateur |

#### Exemples simples

```bat
cd
cd ..
cd \
```

#### Exemples intermédiaires

```bat
cd /d D:\Projets
cd "C:\Program Files"
cd /d "%USERPROFILE%\Documents"
```

#### Exemples avancés

```bat
cd /d "%~dp0"
cd \\serveur\partage
```

Dans un script, `cd /d "%~dp0"` place l'exécution dans le dossier du script. `cd` vers un chemin UNC échoue dans CMD ; utiliser `pushd` qui crée un lecteur temporaire.

#### Résultats attendus

L'invite reflète le nouveau dossier.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Le lecteur ne change pas | `cd D:\x` sans `/d` | `cd /d D:\x` ou taper `D:` |
| « Les chemins UNC ne sont pas pris en charge » | CMD refuse un UNC | `pushd \\serveur\partage` |

#### Précautions

Aucune.

#### Commandes associées

`pushd`, `popd`, `Set-Location`.

#### Référence

Microsoft Learn : « cd ».

---

### `md`, `mkdir`, `rd`, `rmdir`

#### Définition

`md` et `mkdir` créent un dossier ; `rd` et `rmdir` en suppriment un.

#### Disponibilité

CMD. Internes. Aucun privilège (hors dossiers protégés).

#### Syntaxe complète

```bat
md [<lecteur>:]<chemin> [<chemin2> ...]
rd [/s] [/q] [<lecteur>:]<chemin>
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/s` | Supprime le dossier avec tout son contenu |
| `/q` | Mode silencieux, sans confirmation (avec `/s`) |

Avec les extensions de commande actives (par défaut), `md` crée les dossiers intermédiaires manquants.

#### Exemples simples

```bat
md essai
md "dossier avec espaces"
rd essai
```

#### Exemples intermédiaires

```bat
md projet\src\modules\core
md rapports\2026 rapports\2025
rd /s /q projet
```

#### Exemples avancés

```bat
for %%d in (Docs Images Videos Archives) do md "Perso\%%d"
for /l %%m in (1,1,12) do md "Compta\2026\%%m"
```

Dans CMD interactif, remplacer `%%d` par `%d`.

#### Résultats attendus

Aucun message en cas de succès. `rd` refuse de supprimer un dossier non vide sans `/s`.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Le répertoire n'est pas vide » | Contenu présent | `rd /s` après vérification |
| « Un sous-répertoire ou un fichier existe déjà » | Dossier déjà présent | Normal, ignorer ou tester avec `if not exist` |
| Accès refusé | Droits ou fichier ouvert | Fermer le programme, élever les droits |

#### Précautions

`rd /s /q` est irréversible : les éléments ne passent pas par la corbeille. Toujours vérifier le chemin avec `dir` auparavant.

#### Commandes associées

`New-Item -ItemType Directory`, `Remove-Item`, `tree`.

#### Référence

Microsoft Learn : « mkdir », « rmdir ».

---

### `copy`

#### Définition

Copie un ou plusieurs fichiers vers un autre emplacement ; peut aussi concaténer des fichiers.

#### Disponibilité

CMD. Interne. Aucun privilège particulier.

#### Syntaxe complète

```bat
copy [/d] [/v] [/n] [/y | /-y] [/z] [/l] [/a | /b] <source> [/a | /b] [+ <source> [/a | /b] [+ ...]] [<destination> [/a | /b]]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/y` | N'invite pas avant d'écraser |
| `/-y` | Demande confirmation avant d'écraser |
| `/v` | Vérifie la copie |
| `/z` | Mode redémarrable (réseau) |
| `/a` | Fichier texte ASCII |
| `/b` | Fichier binaire |
| `+` | Concatène plusieurs sources |

#### Exemples simples

```bat
copy rapport.txt sauvegarde.txt
copy *.txt D:\Copies
copy /y rapport.txt D:\Copies\
```

#### Exemples intermédiaires

```bat
copy partie1.txt + partie2.txt + partie3.txt complet.txt
copy /b image1.bin + image2.bin ensemble.bin
copy con note.txt
```

`copy con note.txt` crée un fichier à partir de la saisie clavier ; terminer par `Ctrl + Z` puis Entrée.

#### Exemples avancés

```bat
copy /y "%USERPROFILE%\Documents\*.docx" "D:\Sauvegarde\"
copy NUL vide.txt
```

#### Résultats attendus

`1 fichier(s) copié(s).` en fin d'opération.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Le fichier spécifié est introuvable » | Source erronée | Vérifier avec `dir` |
| Écrasement involontaire | `/y` ou variable `COPYCMD` | Utiliser `/-y` |

#### Précautions

`copy` ne copie pas les sous-dossiers ni les attributs étendus. Pour une copie fidèle, préférer `robocopy`.

#### Commandes associées

`xcopy`, `robocopy`, `Copy-Item`.

#### Référence

Microsoft Learn : « copy ».

---

### `xcopy`

#### Définition

Copie des fichiers et des arborescences, avec plus d'options que `copy`. Commande ancienne, remplacée par `robocopy` pour les usages courants.

#### Disponibilité

CMD. Externe (`xcopy.exe`). Aucun privilège particulier.

#### Syntaxe complète

```bat
xcopy <source> [<destination>] [/w] [/p] [/c] [/q] [/f] [/l] [/g] [/d[:<mm-jj-aaaa>]] [/u] [/i] [/s [/e]] [/t] [/k] [/r] [/h] [/a | /m] [/n] [/o] [/x] [/exclude:<fichier1>[+<fichier2>]] [/y | /-y] [/z] [/b] [/j]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/s` | Copie les sous-dossiers non vides |
| `/e` | Copie tous les sous-dossiers, même vides |
| `/i` | Considère la destination comme un dossier si ambigu |
| `/y` | N'invite pas avant d'écraser |
| `/d` | Copie les fichiers plus récents seulement |
| `/h` | Inclut fichiers cachés et système |
| `/k` | Conserve l'attribut lecture seule |
| `/c` | Continue malgré les erreurs |
| `/q`, `/f` | Silencieux, noms complets |
| `/exclude:<f>` | Exclut les fichiers dont le chemin contient une chaîne listée |
| `/l` | Simulation : affiche sans copier |

#### Exemples simples

```bat
xcopy source dest /i
xcopy *.txt D:\Copies\
xcopy /l /s source dest
```

#### Exemples intermédiaires

```bat
xcopy C:\Donnees D:\Sauvegarde /e /i /y
xcopy C:\Donnees D:\Sauvegarde /d /e /i /y
xcopy C:\Donnees D:\Sauvegarde /e /h /k /c /i /y
```

#### Exemples avancés

```bat
echo .tmp> exclusions.txt
echo .log>> exclusions.txt
xcopy C:\Projet D:\Archive /e /i /y /exclude:exclusions.txt
```

#### Résultats attendus

Nombre de fichiers copiés en fin d'opération.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Question « Fichier ou répertoire ? » | Destination inexistante | Ajouter `/i` |
| « Mémoire insuffisante » | Chemin trop long | Utiliser `robocopy` |

#### Précautions

`xcopy` n'est plus développé. Il ne gère pas les chemins longs et les liens symboliques de la même façon que `robocopy`.

#### Commandes associées

`robocopy`, `copy`.

#### Référence

Microsoft Learn : « xcopy ».

---

### `robocopy`

#### Définition

Outil robuste de copie de fichiers et de dossiers (« Robust File Copy »), capable de reprendre après une interruption, de synchroniser, de préserver les ACL, d'utiliser le multithread et de journaliser.

#### Disponibilité

CMD et PowerShell. Externe (`robocopy.exe`), intégré depuis Windows Vista. Droits administrateur nécessaires pour les options de sauvegarde `/b` et `/zb` selon les cas, ou pour préserver certaines propriétés de sécurité.

#### Syntaxe complète

```bat
robocopy <source> <destination> [<fichier>[ ...]] [<options>]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/s` | Copie les sous-dossiers non vides |
| `/e` | Copie tous les sous-dossiers, vides inclus |
| `/mir` | Miroir : copie et supprime en destination ce qui n'existe plus en source (dangereux) |
| `/purge` | Supprime en destination ce qui n'existe plus en source |
| `/mov`, `/move` | Déplace fichiers, ou fichiers et dossiers |
| `/z` | Mode redémarrable |
| `/b` | Mode sauvegarde |
| `/zb` | Redémarrable, puis sauvegarde si accès refusé |
| `/copy:<flags>` | Éléments copiés : `D` données, `A` attributs, `T` horodatages, `S` sécurité (ACL), `O` propriétaire, `U` audit |
| `/copyall` | Équivaut à `/copy:DATSOU` |
| `/dcopy:<flags>` | Éléments copiés des dossiers |
| `/sec` | Copie les ACL (équivaut à `/copy:DATS`) |
| `/mt[:n]` | Multithread (8 par défaut, de 1 à 128) |
| `/r:<n>` | Nombre de tentatives en cas d'échec (par défaut 1 000 000) |
| `/w:<s>` | Délai entre les tentatives (par défaut 30 s) |
| `/xf <fichiers>` | Exclut des fichiers |
| `/xd <dossiers>` | Exclut des dossiers |
| `/xo` | Exclut les fichiers plus anciens |
| `/xn`, `/xc` | Exclut les plus récents, ou ceux modifiés |
| `/maxage:<n>`, `/minage:<n>` | Filtre par âge |
| `/max:<n>`, `/min:<n>` | Filtre par taille en octets |
| `/l` | Simulation (aucune copie) |
| `/log:<f>`, `/log+:<f>` | Journal (écrase ou ajoute) |
| `/tee` | Affiche aussi à l'écran |
| `/np` | Pas d'indicateur de progression |
| `/nfl`, `/ndl` | Pas de liste de fichiers, de dossiers |
| `/unicode` | Journal en Unicode |
| `/fft` | Tolérance de 2 secondes sur les horodatages (FAT, NAS) |
| `/dst` | Compense l'heure d'été |
| `/ipg:<ms>` | Pause entre paquets, pour limiter la bande passante |
| `/j` | Copie sans tampon, pour gros fichiers |
| `/eta` | Affiche l'heure d'arrivée estimée |

#### Codes de retour

| Code | Signification |
|---|---|
| 0 | Rien à copier, aucune différence |
| 1 | Fichiers copiés avec succès |
| 2 | Fichiers supplémentaires détectés en destination |
| 3 | Combinaison de 1 et 2 |
| 4 | Fichiers ou dossiers non assortis |
| 5 | Combinaison de 1 et 4 |
| 6 | Combinaison de 2 et 4 |
| 7 | Combinaison de 1, 2 et 4 |
| 8 et plus | Au moins une erreur : échec de copie |

Un code inférieur à 8 est un succès. Dans un script, tester `if %errorlevel% geq 8`.

#### Exemples simples

```bat
robocopy C:\Donnees D:\Sauvegarde
robocopy C:\Donnees D:\Sauvegarde /e
robocopy C:\Donnees D:\Sauvegarde *.docx /s
```

#### Exemples intermédiaires

```bat
robocopy C:\Donnees D:\Sauvegarde /e /r:2 /w:5 /log:sauvegarde.log
robocopy C:\Donnees D:\Sauvegarde /e /xd node_modules .git /xf *.tmp *.log
robocopy C:\Donnees D:\Sauvegarde /e /mt:16 /np /ndl
```

#### Exemples avancés

```bat
rem Simulation d'un miroir pour vérifier ce qui serait supprimé
robocopy C:\Source D:\Cible /mir /l /log:simulation.log

rem Miroir réel avec ACL et journal horodaté
robocopy C:\Source D:\Cible /mir /copyall /dcopy:DAT /r:3 /w:10 /mt:8 /log+:C:\Logs\miroir.log /tee

rem Déplacer uniquement les fichiers de plus de 30 jours
robocopy C:\Donnees D:\Archive /e /move /minage:30
```

#### Résultats attendus

En fin d'exécution, un tableau récapitule par colonne : `Total`, `Copié`, `Ignoré`, `Non assorti`, `Échec`, `Supplémentaires`, pour les dossiers, les fichiers et les octets.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Erreur 5 : accès refusé | Droits insuffisants | Console administrateur, `/b` |
| Erreur 32 : fichier utilisé | Fichier ouvert | Fermer le programme, ou `/r` et `/w` |
| Erreur 112 : espace insuffisant | Disque de destination plein | Libérer de l'espace |
| Destination vidée après `/mir` | Source erronée ou vide | Toujours simuler avec `/l` |

#### Précautions

`/mir` et `/purge` suppriment des fichiers en destination. Une erreur dans le chemin source peut effacer une sauvegarde entière : simuler d'abord avec `/l`. Ne jamais mettre `/mir` avec une destination qui est le dossier parent de la source.

#### Commandes associées

`xcopy`, `copy`, `Copy-Item`, `wbadmin`.

#### Référence

Microsoft Learn : « robocopy ».

---

### `move`

#### Définition

Déplace un ou plusieurs fichiers, ou renomme un dossier.

#### Disponibilité

CMD. Interne. Aucun privilège particulier.

#### Syntaxe complète

```bat
move [/y | /-y] [<source>] [<destination>]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/y` | Écrase sans confirmation |
| `/-y` | Demande confirmation avant d'écraser |

#### Exemples simples

```bat
move rapport.txt D:\Archives\
move *.log Logs\
move ancien nouveau
```

#### Exemples intermédiaires

```bat
move /y *.tmp C:\Poubelle\
move "Mon dossier" "Mon dossier renommé"
```

#### Exemples avancés

```bat
for %%e in (jpg png gif) do move *.%%e Images\
```

#### Résultats attendus

`1 fichier(s) déplacé(s).`

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Le fichier existe déjà » | Destination occupée | `/y` après vérification |
| Impossible de déplacer un dossier entre lecteurs | Limite de `move` | `robocopy /move /e` |

#### Précautions

Un déplacement entre lecteurs copie puis supprime ; en cas d'interruption, vérifier la source.

#### Commandes associées

`ren`, `robocopy /move`, `Move-Item`.

#### Référence

Microsoft Learn : « move ».

---

### `ren` et `rename`

#### Définition

Renomme un fichier ou un dossier (sur le même lecteur).

#### Disponibilité

CMD. Internes. Aucun privilège particulier.

#### Syntaxe complète

```bat
ren [<lecteur>:][<chemin>]<ancien> <nouveau>
```

Le nouveau nom ne peut pas contenir de chemin.

#### Exemples simples

```bat
ren ancien.txt nouveau.txt
ren "mon fichier.txt" "mon fichier 2.txt"
ren *.txt *.bak
```

#### Exemples intermédiaires

```bat
ren photo??.jpg image??.jpg
ren *.jpeg *.jpg
```

Les caractères génériques `?` et `*` conservent les parties correspondantes du nom d'origine.

#### Exemples avancés

```bat
setlocal enabledelayedexpansion
set N=0
for %%f in (*.jpg) do (
  set /a N+=1
  ren "%%f" "voyage_!N!.jpg"
)
endlocal
```

#### Résultats attendus

Aucun message en cas de succès.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Un fichier en double ou introuvable » | Nom cible déjà pris ou source absente | Vérifier avec `dir` |
| « La syntaxe de la commande est incorrecte » | Chemin dans le nouveau nom | Utiliser `move` |

#### Précautions

Renommer en masse avec des caractères génériques peut tronquer des noms : tester sur des copies.

#### Commandes associées

`move`, `Rename-Item`.

#### Référence

Microsoft Learn : « ren ».

---

### `del` et `erase`

#### Définition

Supprime un ou plusieurs fichiers (pas les dossiers).

#### Disponibilité

CMD. Internes. Droits adaptés au fichier.

#### Syntaxe complète

```bat
del [/p] [/f] [/s] [/q] [/a[:<attributs>]] <fichiers>
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/p` | Demande confirmation pour chaque fichier |
| `/f` | Force la suppression des fichiers en lecture seule |
| `/s` | Supprime dans les sous-dossiers |
| `/q` | Mode silencieux, sans confirmation pour les jokers |
| `/a:<attr>` | Filtre par attributs |

#### Exemples simples

```bat
del rapport.txt
del *.tmp
del /p *.log
```

#### Exemples intermédiaires

```bat
del /f /q *.bak
del /s /q C:\Temp\*.tmp
del /a:h desktop.ini
```

#### Exemples avancés

```bat
for /f "delims=" %%f in ('dir /b /s /a:-d *.tmp') do del /f /q "%%f"
```

#### Résultats attendus

Aucun message ; `del` ne passe pas par la corbeille.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Accès refusé | Fichier en lecture seule ou utilisé | `/f`, fermer le programme |
| Rien ne se passe sur un dossier | `del` ne supprime pas les dossiers | `rd /s` |

#### Précautions

La suppression est définitive. `del *.*` supprime tous les fichiers du dossier courant. Vérifier d'abord avec `dir <motif>` ; avec `/p` pour confirmer.

#### Commandes associées

`rd`, `Remove-Item`, `cipher /w`.

#### Référence

Microsoft Learn : « del ».

---

### `type` et `more`

#### Définition

`type` affiche le contenu d'un fichier texte ; `more` affiche un texte page par page.

#### Disponibilité

CMD. `type` interne, `more` externe (`more.com`). Aucun privilège particulier.

#### Syntaxe complète

```bat
type <fichier> [<fichier2> ...]
more [/c] [/p] [/s] [/t<n>] [+<n>] [<fichier>]
<commande> | more
```

#### Paramètres et options (`more`)

| Option | Effet |
|---|---|
| `/c` | Efface l'écran avant l'affichage |
| `/s` | Réduit les lignes vides consécutives |
| `/p` | Développe les sauts de page |
| `/t<n>` | Remplace chaque tabulation par n espaces |
| `+<n>` | Commence à la ligne n |

Touches de `more` : Espace page suivante, Entrée ligne suivante, `q` quitter.

#### Exemples simples

```bat
type fichier.txt
more fichier.txt
type fichier.txt | more
```

#### Exemples intermédiaires

```bat
type partie1.txt partie2.txt > complet.txt
dir /s /b C:\Windows | more
type liste.txt | more +10
```

#### Exemples avancés

```bat
type "%windir%\System32\drivers\etc\hosts" | findstr /v "^#"
for %%f in (*.txt) do @(echo === %%f === & type "%%f")
```

#### Résultats attendus

Le contenu apparaît dans la console. Les fichiers binaires affichent des caractères illisibles.

#### Erreurs fréquentes

Accents mal affichés : fichier UTF-8 lu avec une autre page de codes (`chcp 65001`).

#### Précautions

Ne pas afficher un gros binaire avec `type` : la console peut devenir illisible (`cls` ou `reset`).

#### Commandes associées

`Get-Content`, `find`, `findstr`.

#### Référence

Microsoft Learn : « type », « more ».

---

### `tree`

#### Définition

Affiche graphiquement l'arborescence d'un lecteur ou d'un dossier.

#### Disponibilité

CMD. Externe (`tree.com`). Aucun privilège particulier.

#### Syntaxe complète

```bat
tree [<lecteur>:][<chemin>] [/f] [/a]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/f` | Affiche aussi les fichiers |
| `/a` | Utilise des caractères ASCII au lieu de caractères graphiques |

#### Exemples simples

```bat
tree
tree /f
tree C:\Windows /a
```

#### Exemples intermédiaires

```bat
tree /f /a > arborescence.txt
tree "%USERPROFILE%\Documents"
```

#### Exemples avancés

```bat
tree /f "C:\Projet" | findstr /v "node_modules"
```

Ce filtre masque seulement les lignes contenant le mot, pas toute la branche.

#### Résultats attendus

Un arbre indenté ; `/a` évite les symboles mal rendus lors d'une redirection.

#### Erreurs fréquentes

Symboles illisibles dans un fichier : ajouter `/a`.

#### Précautions

`tree /f` sur un lecteur entier produit une sortie énorme.

#### Commandes associées

`dir /s`, `Get-ChildItem -Recurse`.

#### Référence

Microsoft Learn : « tree ».

---

### `attrib`

#### Définition

Affiche ou modifie les attributs d'un fichier ou dossier : lecture seule, archive, système, caché.

#### Disponibilité

CMD. Externe (`attrib.exe`). Droits adaptés au fichier.

#### Syntaxe complète

```bat
attrib [{+|-}r] [{+|-}a] [{+|-}s] [{+|-}h] [{+|-}i] [<fichier>] [/s [/d]] [/l]
```

#### Paramètres et options

| Attribut | Signification |
|---|---|
| `r` | Lecture seule |
| `a` | Archive |
| `s` | Système |
| `h` | Caché |
| `i` | Non indexé |
| `+` / `-` | Active / retire |
| `/s` | Applique aux sous-dossiers |
| `/d` | Applique aussi aux dossiers |

#### Exemples simples

```bat
attrib rapport.txt
attrib +r rapport.txt
attrib -r rapport.txt
```

#### Exemples intermédiaires

```bat
attrib +h +s secret.txt
attrib -h -s secret.txt
attrib +r *.txt /s
```

#### Exemples avancés

```bat
attrib -h -s -r /s /d D:\*.*
```

Cette commande retire les attributs cachés de tout le contenu d'un lecteur : utile après une infection par un faux raccourci, mais à utiliser avec précaution.

#### Résultats attendus

Les attributs apparaissent en tête de ligne : `A`, `R`, `S`, `H`.

#### Erreurs fréquentes

Impossible de retirer `-s -h` : retirer ensemble les deux attributs dans la même commande.

#### Précautions

Cacher des fichiers n'est pas une mesure de sécurité.

#### Commandes associées

`icacls`, `dir /a`, `Get-ItemProperty`.

#### Référence

Microsoft Learn : « attrib ».

---

### `where`

#### Définition

Localise des fichiers selon un motif, dans le `PATH` ou dans des dossiers donnés.

#### Disponibilité

CMD et PowerShell (dans PowerShell, écrire `where.exe`, car `where` est un alias de `Where-Object`). Externe (`where.exe`).

#### Syntaxe complète

```bat
where [/r <dossier>] [/q] [/f] [/t] <motif> [<motif2> ...]
where [$<variable>:<motif>]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/r <dossier>` | Recherche récursive depuis ce dossier |
| `/q` | Mode silencieux (renvoie seulement un code) |
| `/f` | Affiche entre guillemets |
| `/t` | Affiche taille et date |

#### Exemples simples

```bat
where notepad
where python
where /?
```

#### Exemples intermédiaires

```bat
where /r C:\Windows *.exe
where /r "%USERPROFILE%" *.docx
where /t notepad
```

#### Exemples avancés

```bat
where /q git && (echo Git installé) || (echo Git absent)
where $PATH:cmd.exe
```

#### Résultats attendus

Les chemins complets des fichiers trouvés ; code de retour 0 si trouvé, 1 sinon.

#### Erreurs fréquentes

« INFORMATION : impossible de trouver les fichiers pour les motifs donnés » : absent du `PATH`.

#### Précautions

Dans PowerShell, `where` seul filtre des objets : utiliser `where.exe`.

#### Commandes associées

`Get-Command`, `dir /s /b`, `path`.

#### Référence

Microsoft Learn : « where ».

---

### `path`

#### Définition

Affiche ou définit la liste des dossiers où CMD recherche les exécutables.

#### Disponibilité

CMD. Interne. Modification limitée à la session (voir `setx` pour la persistance).

#### Syntaxe complète

```bat
path [[<lecteur>:]<chemin>[;...][;%PATH%]]
path ;
```

#### Exemples simples

```bat
path
echo %PATH%
path ;
```

`path ;` vide la liste pour la session : à éviter.

#### Exemples intermédiaires

```bat
path %PATH%;C:\Outils
path C:\Outils;%PATH%
```

#### Exemples avancés

```bat
for %%p in ("%PATH:;=" "%") do @echo %%~p
```

Cette boucle affiche chaque dossier du `PATH` sur une ligne.

#### Résultats attendus

`PATH=C:\Windows\system32;C:\Windows;...`

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Commandes introuvables après `path` | `PATH` écrasé sans `%PATH%` | Rouvrir la console |
| Modification non persistante | `path` est limité à la session | `setx` ou paramètres système |

#### Précautions

Les chemins qui commencent par un dossier inscriptible peuvent faciliter le détournement d'exécutables : placer ses outils à la fin.

#### Commandes associées

`set`, `setx`, `$env:Path`.

#### Référence

Microsoft Learn : « path ».

---

### `mklink`

#### Définition

Crée des liens symboliques, des liens physiques ou des jonctions.

#### Disponibilité

CMD. Interne. Droits administrateur, ou mode développeur activé (Windows 10 version 1703 et suivantes) pour les liens symboliques.

#### Syntaxe complète

```bat
mklink [/d | /h | /j] <lien> <cible>
```

#### Paramètres et options

| Option | Type de lien |
|---|---|
| (aucune) | Lien symbolique vers un fichier |
| `/d` | Lien symbolique vers un dossier |
| `/h` | Lien physique (même volume, fichier uniquement) |
| `/j` | Jonction (dossier local) |

#### Exemples simples

```bat
mklink lien.txt original.txt
mklink /d raccourci_dossier C:\Donnees
mklink /h copie_dure.txt original.txt
```

#### Exemples intermédiaires

```bat
mklink /j C:\Jeux D:\Jeux
mklink /d "%USERPROFILE%\Docs" "D:\Documents"
```

#### Exemples avancés

```bat
move "%USERPROFILE%\Videos" D:\Videos
mklink /j "%USERPROFILE%\Videos" D:\Videos
```

Cette technique libère de la place sur C: tout en gardant le chemin d'origine.

#### Résultats attendus

`Lien symbolique créé pour lien.txt <<===>> original.txt`.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Vous n'avez pas les privilèges nécessaires » | Console non élevée | Administrateur ou mode développeur |
| Lien physique refusé | Autre volume | Utiliser un lien symbolique |

#### Précautions

Supprimer le dossier cible rend le lien orphelin. `rd` sur une jonction supprime le lien, non la cible (ne jamais utiliser `del /s` sur un lien dossier).

#### Commandes associées

`fsutil hardlink`, `New-Item -ItemType SymbolicLink`, `dir /al`.

#### Référence

Microsoft Learn : « mklink ».

---

### `subst`

#### Définition

Associe une lettre de lecteur à un chemin local.

#### Disponibilité

CMD. Externe (`subst.exe`). Aucun privilège particulier ; effet limité à la session de connexion.

#### Syntaxe complète

```bat
subst [<lecteur1>: [<lecteur2>:]<chemin>]
subst <lecteur1>: /d
```

#### Exemples simples

```bat
subst
subst P: C:\Projets\2026
subst P: /d
```

#### Exemples intermédiaires

```bat
subst X: "%USERPROFILE%\Documents"
dir X:\
```

#### Exemples avancés

```bat
@echo off
subst Z: "%~dp0"
Z:
echo Travail depuis Z:
subst Z: /d
```

#### Résultats attendus

Le nouveau lecteur apparaît dans l'Explorateur de fichiers pour la session.

#### Erreurs fréquentes

« Lecteur déjà substitué » : supprimer avec `/d` avant de recréer.

#### Précautions

La substitution disparaît au redémarrage ; elle n'est pas visible depuis une console élevée si elle a été créée dans une console non élevée, et inversement.

#### Commandes associées

`net use`, `pushd`, `New-PSDrive`.

#### Référence

Microsoft Learn : « subst ».

---

### `pushd` et `popd`

#### Définition

`pushd` mémorise le dossier courant dans une pile puis change de dossier ; `popd` revient au dossier mémorisé.

#### Disponibilité

CMD (et alias de `Push-Location` et `Pop-Location` dans PowerShell). Internes. Aucun privilège particulier.

#### Syntaxe complète

```bat
pushd [<chemin>]
popd
```

#### Exemples simples

```bat
pushd C:\Windows
cd
popd
```

#### Exemples intermédiaires

```bat
pushd \\serveur\partage
dir
popd
```

Avec un chemin UNC, `pushd` affecte automatiquement une lettre de lecteur temporaire, libérée par `popd`.

#### Exemples avancés

```bat
@echo off
pushd "C:\Projet\src"
pushd "..\tests"
echo Dossier : %CD%
popd
popd
echo Retour : %CD%
```

#### Résultats attendus

Le dossier courant change, puis revient exactement à son état précédent.

#### Erreurs fréquentes

`popd` sans `pushd` préalable ne fait rien.

#### Précautions

Chaque `pushd` doit avoir son `popd`, sinon la pile reste chargée et peut laisser des lecteurs temporaires.

#### Commandes associées

`cd`, `Push-Location`.

#### Référence

Microsoft Learn : « pushd », « popd ».

---

### `fsutil`

#### Définition

Outil d'administration du système de fichiers : propriétés des volumes, fichiers, liens, quotas, journal USN, fichiers creux.

#### Disponibilité

CMD et PowerShell. Externe (`fsutil.exe`). Droits administrateur pour la plupart des sous-commandes.

#### Syntaxe complète

```bat
fsutil <famille> <sous-commande> [<paramètres>]
```

#### Familles principales

| Famille | Usage |
|---|---|
| `fsutil volume` | Informations de volume, `diskfree` |
| `fsutil fsinfo` | Informations système : lecteurs, types, NTFS, taille de secteur |
| `fsutil file` | Fichiers : `createnew`, `queryextents`, `setshortname`, `layout` |
| `fsutil hardlink` | Liens physiques : `create`, `list` |
| `fsutil reparsepoint` | Points d'analyse : `query`, `delete` |
| `fsutil behavior` | Comportement NTFS : `query`, `set` |
| `fsutil dirty` | État « sale » d'un volume |
| `fsutil usn` | Journal USN |
| `fsutil quota` | Quotas de disque |
| `fsutil sparse` | Fichiers creux |
| `fsutil 8dot3name` | Noms courts 8.3 |

#### Exemples simples

```bat
fsutil fsinfo drives
fsutil volume diskfree C:
fsutil fsinfo ntfsinfo C:
```

#### Exemples intermédiaires

```bat
fsutil file createnew test.bin 1048576
fsutil dirty query C:
fsutil hardlink list C:\fichier.txt
```

#### Exemples avancés

```bat
fsutil behavior query disable8dot3
fsutil reparsepoint query C:\lien
fsutil usn queryjournal C:
```

#### Résultats attendus

Des informations techniques : espace libre en octets, taille de cluster, version NTFS.

#### Erreurs fréquentes

« Erreur : accès refusé » : élever les droits.

#### Précautions

`fsutil behavior set` et `fsutil usn deletejournal` modifient le comportement du système : ne les utiliser qu'en connaissance de cause.

#### Commandes associées

`chkdsk`, `diskpart`, `Get-Volume`.

#### Référence

Microsoft Learn : « fsutil ».

---

### `cipher`

#### Définition

Affiche ou modifie le chiffrement EFS des fichiers sur volumes NTFS ; permet aussi d'écraser l'espace libre pour empêcher la récupération de données supprimées.

#### Disponibilité

CMD et PowerShell. Externe (`cipher.exe`). EFS n'est pas disponible dans les éditions Famille de Windows ; `/w` fonctionne sur toutes les éditions. Droits adaptés aux fichiers.

#### Syntaxe complète

```bat
cipher [/e | /d | /c] [/s:<dossier>] [/b] [/h] [/k] [/r:<nomfichier>] [/w:<dossier>] [<chemin> ...]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/e` | Chiffre les fichiers ou dossiers |
| `/d` | Déchiffre |
| `/c` | Affiche les informations de chiffrement |
| `/s:<dossier>` | Applique à tous les sous-dossiers |
| `/w:<dossier>` | Écrase l'espace libre du volume contenant ce dossier |
| `/r:<nom>` | Génère une clé de récupération et un certificat |
| `/k` | Crée une nouvelle clé de chiffrement de fichier |
| `/h` | Inclut les fichiers cachés et système |
| `/u` | Met à jour les clés EFS |

#### Exemples simples

```bat
cipher
cipher /c secret.txt
cipher /e secret.txt
```

#### Exemples intermédiaires

```bat
cipher /e /s:C:\Confidentiel
cipher /d /s:C:\Confidentiel
cipher /r:clerecup
```

#### Exemples avancés

```bat
cipher /w:C:\
```

Le passage à `/w` effectue trois passes d'écrasement de l'espace libre ; l'opération peut durer longtemps.

#### Résultats attendus

`E` indique un fichier chiffré, `U` un fichier non chiffré.

#### Erreurs fréquentes

« Le système de fichiers ne prend pas en charge le chiffrement » : volume FAT32 ou exFAT, ou édition sans EFS.

#### Précautions

Sans sauvegarde de la clé EFS, la perte du profil utilisateur rend les fichiers chiffrés inaccessibles. Sauvegardez le certificat avec `cipher /r` et conservez-le hors de l'ordinateur.

#### Commandes associées

`manage-bde` (BitLocker), `icacls`, `fsutil`.

#### Référence

Microsoft Learn : « cipher ».

## CMD : recherche, traitement et manipulation de texte

### Objectifs d'apprentissage

- Rechercher du texte dans des fichiers et des sorties de commandes.
- Comparer des fichiers, trier des données, remplacer des fichiers.
- Utiliser `for` pour parcourir fichiers, dossiers, lignes et nombres.

### Rappel : redirections et tubes

| Opérateur | Effet |
|---|---|
| `>` | Redirige la sortie vers un fichier (écrase) |
| `>>` | Ajoute à la fin d'un fichier |
| `<` | Lit l'entrée depuis un fichier |
| `\|` | Envoie la sortie d'une commande à la suivante |
| `2>` | Redirige les erreurs |
| `2>&1` | Fusionne erreurs et sortie standard |

Ces opérateurs seront étudiés en détail dans la partie sur les variables, les opérateurs et les redirections.

---

### `find`

#### Définition

Recherche une chaîne de caractères dans un ou plusieurs fichiers, ou dans la sortie d'une commande.

#### Disponibilité

CMD. Externe (`find.exe`). Aucun privilège particulier. Ne pas confondre avec `find` de Linux.

#### Syntaxe complète

```bat
find [/v] [/c] [/n] [/i] [/off[line]] "<chaîne>" [<fichier> ...]
<commande> | find [options] "<chaîne>"
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/v` | Affiche les lignes qui ne contiennent pas la chaîne |
| `/c` | Compte les lignes qui correspondent |
| `/n` | Numérote les lignes |
| `/i` | Insensible à la casse |
| `/off[line]` | Traite aussi les fichiers marqués hors connexion |

La chaîne est obligatoirement entre guillemets. `find` ne gère pas les expressions régulières.

#### Exemples simples

```bat
find "erreur" journal.txt
find /i "erreur" journal.txt
find /c "erreur" journal.txt
```

#### Exemples intermédiaires

```bat
type journal.txt | find /n "echec"
dir /b | find ".txt"
find /v "" fichier.txt
```

#### Exemples avancés

```bat
tasklist | find /i "chrome"
netstat -ano | find "LISTENING"
find /c /v "" fichier.txt
```

La dernière commande compte toutes les lignes d'un fichier.

#### Résultats attendus

Les lignes correspondantes, précédées du nom du fichier (`---------- FICHIER.TXT`) lorsque la recherche porte sur un fichier.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Paramètre de format incorrect » | Guillemets absents | Entourer la chaîne de guillemets |
| Aucun résultat | Casse différente | `/i` |

#### Précautions

`find` ne parcourt pas les sous-dossiers ; pour cela, combiner avec `for /r` ou utiliser `findstr /s`.

#### Commandes associées

`findstr`, `Select-String`.

#### Référence

Microsoft Learn : « find ».

---

### `findstr`

#### Définition

Recherche des motifs, y compris des expressions régulières simplifiées, dans des fichiers ou la sortie de commandes ; peut parcourir des sous-dossiers.

#### Disponibilité

CMD. Externe (`findstr.exe`). Aucun privilège particulier.

#### Syntaxe complète

```bat
findstr [/b] [/e] [/l] [/r] [/s] [/i] [/x] [/v] [/n] [/m] [/o] [/p] [/offline] [/a:<couleur>] [/f:<fichier>] [/c:<chaîne>] [/g:<fichier>] [/d:<liste>] [/off[line]] <chaînes> [<fichier> ...]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/i` | Ignore la casse |
| `/s` | Recherche récursive dans les sous-dossiers |
| `/n` | Affiche le numéro de ligne |
| `/m` | Affiche seulement les noms de fichiers qui correspondent |
| `/v` | Lignes qui ne correspondent pas |
| `/r` | Expressions régulières (par défaut si aucun `/l`) |
| `/l` | Recherche littérale |
| `/c:"<chaîne>"` | Recherche la chaîne exacte, espaces compris |
| `/b` | Correspondance en début de ligne |
| `/e` | Correspondance en fin de ligne |
| `/x` | Ligne entière identique |
| `/g:<fichier>` | Liste de motifs lus dans un fichier |
| `/f:<fichier>` | Liste de fichiers à examiner |
| `/p` | Ignore les fichiers contenant des caractères non imprimables |
| `/o` | Affiche le décalage en octets |
| `/d:<dossiers>` | Liste de dossiers séparés par `;` |
| `/a:<couleur>` | Couleur de sortie (comme `color`) |

#### Syntaxe des expressions régulières de `findstr`

| Motif | Signification |
|---|---|
| `.` | Un caractère quelconque |
| `*` | Répétition (zéro ou plus) du caractère précédent |
| `^` | Début de ligne |
| `$` | Fin de ligne |
| `[abc]` | Un caractère parmi ceux listés |
| `[^abc]` | Un caractère hors de la liste |
| `[a-z]` | Plage de caractères |
| `\<` et `\>` | Début et fin de mot |
| `\x` | Caractère `x` littéral |

#### Exemples simples

```bat
findstr "erreur" journal.txt
findstr /i "erreur" *.txt
findstr /c:"mot de passe" notes.txt
```

#### Exemples intermédiaires

```bat
findstr /s /i /n "TODO" *.py
findstr /s /m "motif" C:\Projets\*.*
findstr /r "^[0-9][0-9]*$" nombres.txt
```

#### Exemples avancés

```bat
findstr /s /i /r /c:"version *= *[0-9]" *.ini
findstr /v /r "^$" fichier.txt
findstr /g:motifs.txt /s /i *.log
```

La deuxième commande supprime les lignes vides.

#### Résultats attendus

Les lignes qui correspondent, avec nom de fichier et numéro de ligne selon les options.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Recherche d'une expression avec espaces interprétée comme plusieurs motifs | Espaces séparent les motifs | Utiliser `/c:"..."` |
| « FINDSTR: Impossible d'ouvrir ... » | Fichier inexistant ou verrouillé | Vérifier le chemin |

#### Précautions

Les expressions régulières de `findstr` sont limitées et leur comportement est subtil ; pour des besoins avancés, utiliser `Select-String` de PowerShell.

#### Commandes associées

`find`, `Select-String`, `where`.

#### Référence

Microsoft Learn : « findstr ».

---

### `sort`

#### Définition

Trie les lignes d'un texte et affiche le résultat.

#### Disponibilité

CMD. Externe (`sort.exe`). Aucun privilège particulier.

#### Syntaxe complète

```bat
sort [/r] [/+<n>] [/m <ko>] [/l <paramètres régionaux>] [/rec <caractères>] [/t <dossier>] [/o <sortie>] [<fichier>]
<commande> | sort [options]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/r` | Tri décroissant |
| `/+<n>` | Trie à partir du caractère n |
| `/o <fichier>` | Fichier de sortie (permet de trier un fichier sur lui-même) |
| `/m <ko>` | Mémoire utilisée en Ko |
| `/unique` | Supprime les doublons consécutifs identiques (selon les versions) |

#### Exemples simples

```bat
sort liste.txt
sort /r liste.txt
type liste.txt | sort
```

#### Exemples intermédiaires

```bat
sort liste.txt /o liste_triee.txt
dir /b | sort /r
sort /+10 fichier.txt
```

#### Exemples avancés

```bat
tasklist | sort /+58
type noms.txt | sort | more
```

#### Résultats attendus

Les lignes triées par ordre alphabétique selon les paramètres régionaux.

#### Erreurs fréquentes

Le tri est alphabétique : `10` précède `2`. Pour un tri numérique, utiliser PowerShell avec `Sort-Object`.

#### Précautions

`sort` limite le fichier d'entrée à 4 Go dans certaines versions ; utiliser PowerShell pour des fichiers plus gros.

#### Commandes associées

`Sort-Object`, `find`, `fc`.

#### Référence

Microsoft Learn : « sort ».

---

### `fc` et `comp`

#### Définition

`fc` compare deux fichiers ou deux ensembles de fichiers et affiche les différences ; `comp` compare octet par octet.

#### Disponibilité

CMD. Externes (`fc.exe`, `comp.exe`). Aucun privilège particulier.

#### Syntaxe complète

```bat
fc [/a] [/b] [/c] [/l] [/lb<n>] [/n] [/off[line]] [/t] [/u] [/w] [/<nnnn>] <fichier1> <fichier2>
comp [<fichier1>] [<fichier2>] [/d] [/a] [/l] [/n=<nombre>] [/c] [/off[line]]
```

#### Paramètres et options (`fc`)

| Option | Effet |
|---|---|
| `/b` | Comparaison binaire |
| `/c` | Ignore la casse |
| `/l` | Compare en texte ASCII |
| `/n` | Affiche les numéros de ligne |
| `/w` | Compresse les espaces |
| `/u` | Compare en Unicode |
| `/<nnnn>` | Nombre de lignes concordantes pour resynchroniser |

#### Paramètres et options (`comp`)

| Option | Effet |
|---|---|
| `/d` | Affiche les différences en décimal |
| `/a` | Affiche les différences en caractères |
| `/l` | Affiche les numéros de ligne |
| `/n=<n>` | Compare seulement les n premières lignes |
| `/c` | Ignore la casse |

#### Exemples simples

```bat
fc fichier1.txt fichier2.txt
fc /n fichier1.txt fichier2.txt
fc /b image1.png image2.png
```

#### Exemples intermédiaires

```bat
fc /c /w a.txt b.txt
comp a.txt b.txt /a /l
fc "C:\Config\*.ini" "D:\Sauvegarde\Config\*.ini"
```

#### Exemples avancés

```bat
fc /b original.bin copie.bin > nul && (echo Identiques) || (echo Différents)
```

#### Résultats attendus

`FC : aucune différence trouvée` lorsque les fichiers sont identiques ; sinon, les blocs de lignes différentes avec leur contexte.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Fichiers considérés comme différents | Casse ou espaces | `/c`, `/w` |
| Comparaison non pertinente | Fichier binaire en mode texte | `/b` |

#### Précautions

Pour comparer l'intégrité de fichiers volumineux, utiliser plutôt `certutil -hashfile <fichier> SHA256`.

#### Commandes associées

`Compare-Object`, `certutil -hashfile`.

#### Référence

Microsoft Learn : « fc », « comp ».

---

### `replace`

#### Définition

Remplace ou ajoute des fichiers dans un dossier de destination à partir d'une source. Ne remplace pas de texte dans un fichier.

#### Disponibilité

CMD. Externe (`replace.exe`). Droits adaptés aux dossiers.

#### Syntaxe complète

```bat
replace [<lecteur1>:][<chemin1>]<fichier> [<lecteur2>:][<chemin2>] [/a] [/p] [/r] [/w] [/s] [/u]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/a` | Ajoute seulement les nouveaux fichiers |
| `/p` | Demande confirmation |
| `/r` | Remplace aussi les fichiers en lecture seule |
| `/s` | Parcourt les sous-dossiers de la destination |
| `/u` | Remplace seulement les fichiers plus anciens |
| `/w` | Attend l'insertion d'un disque |

#### Exemples simples

```bat
replace nouveau.dll C:\App
replace *.cfg C:\App /a
replace *.txt D:\Copies /u
```

#### Exemples intermédiaires

```bat
replace C:\Patch\*.dll C:\App /s /u
replace C:\Patch\*.dll C:\App /s /r
```

#### Exemples avancés

Pour remplacer du texte dans un fichier, `replace` ne convient pas ; utiliser PowerShell :

```powershell
(Get-Content config.txt) -replace 'ancien', 'nouveau' | Set-Content config.txt
```

#### Résultats attendus

`2 fichier(s) remplacé(s)`.

#### Erreurs fréquentes

Confusion avec un remplacement de texte : utiliser PowerShell ou `Set-Content`.

#### Précautions

Les fichiers remplacés sont écrasés sans copie : sauvegardez avant.

#### Commandes associées

`copy`, `robocopy`, `-replace` (PowerShell).

#### Référence

Microsoft Learn : « replace ».

---

### `clip`

#### Définition

Envoie la sortie d'une commande dans le Presse-papiers de Windows.

#### Disponibilité

CMD et PowerShell. Externe (`clip.exe`). Aucun privilège particulier.

#### Syntaxe complète

```bat
<commande> | clip
clip < <fichier>
```

#### Exemples simples

```bat
ipconfig | clip
clip < fichier.txt
echo Bonjour | clip
```

#### Exemples intermédiaires

```bat
dir /b | clip
whoami | clip
systeminfo | clip
```

#### Exemples avancés

```bat
for /f "tokens=2 delims=:" %a in ('ipconfig ^| findstr /c:"IPv4"') do @echo %a | clip
```

#### Résultats attendus

Aucune sortie à l'écran ; le texte est prêt à être collé avec `Ctrl + V`.

#### Erreurs fréquentes

`echo texte | clip` ajoute un retour à la ligne final.

#### Précautions

Le contenu du Presse-papiers peut être lu par d'autres applications : ne pas y placer de mots de passe.

#### Commandes associées

`Set-Clipboard`, `Get-Clipboard`.

#### Référence

Microsoft Learn : « clip ».

---

### La commande `for` : parcourir fichiers, dossiers, lignes et nombres

#### Définition

`for` exécute une commande pour chaque élément d'un ensemble. Elle possède cinq formes : sur une liste, sur des fichiers (`/r`), sur des dossiers (`/d`), sur des nombres (`/l`) et sur le contenu ou la sortie de commandes (`/f`).

#### Disponibilité

CMD. Interne. Aucun privilège particulier. Dans un fichier `.cmd`, la variable s'écrit `%%i` ; en console, `%i`.

#### Syntaxe complète

```bat
for %i in (<ensemble>) do <commande> [<paramètres>]
for /d %i in (<ensemble>) do <commande>
for /r [[<lecteur>:]<chemin>] %i in (<ensemble>) do <commande>
for /l %i in (<début>,<pas>,<fin>) do <commande>
for /f ["<options>"] %i in (<fichier>) do <commande>
for /f ["<options>"] %i in ("<chaîne>") do <commande>
for /f ["<options>"] %i in ('<commande>') do <commande>
```

#### Options de `for /f`

| Option | Effet |
|---|---|
| `delims=<xxx>` | Délimiteurs (par défaut espace et tabulation) |
| `tokens=<x,y,m-n>` | Colonnes récupérées (variables `%i`, `%j`, `%k`...) ; `*` récupère le reste |
| `skip=<n>` | Ignore les n premières lignes |
| `eol=<c>` | Ignore les lignes qui commencent par ce caractère (par défaut `;`) |
| `usebackq` | Autorise les guillemets autour des noms de fichier et `` ` `` pour les commandes |

#### Modificateurs de variable

| Forme | Résultat |
|---|---|
| `%~i` | Supprime les guillemets |
| `%~fi` | Chemin complet |
| `%~di` | Lecteur |
| `%~pi` | Chemin sans lecteur |
| `%~ni` | Nom sans extension |
| `%~xi` | Extension |
| `%~si` | Chemin court (8.3) |
| `%~ai` | Attributs |
| `%~ti` | Date et heure |
| `%~zi` | Taille |
| `%~dpi` | Lecteur et chemin |
| `%~nxi` | Nom avec extension |

#### Exemples simples

```bat
for %i in (a b c) do @echo %i
for /l %i in (1,1,5) do @echo %i
for %f in (*.txt) do @echo %f
```

#### Exemples intermédiaires

```bat
for /r %f in (*.log) do @echo %f
for /d %d in (*) do @echo Dossier : %d
for /f "delims=" %l in (liste.txt) do @echo %l
```

#### Exemples avancés

```bat
for /f "tokens=1,2 delims=," %a in (donnees.csv) do @echo Nom=%a Age=%b
for /f "skip=1 tokens=1" %p in ('tasklist /fo csv /nh') do @echo %p
for /f "tokens=2 delims=:" %a in ('ipconfig ^| findstr /c:"IPv4"') do @echo Adresse :%a
```

Dans un `for /f` avec une commande entre apostrophes, les caractères spéciaux comme `|` doivent être échappés avec `^`.

#### Résultats attendus

Chaque élément traité produit une exécution de la commande ; la variable de boucle prend successivement chaque valeur.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « %f était inattendu » | `%%` requis dans un script | Doubler le `%` |
| Noms avec espaces coupés | `for /f` découpe aux espaces | `delims=` vide : `"delims="` |
| Variable non mise à jour dans la boucle | Expansion immédiate | `setlocal enabledelayedexpansion` et `!var!` |
| Lignes vides ignorées | Comportement de `for /f` | Utiliser `findstr /n "^"` pour les conserver |

#### Précautions

Une boucle qui exécute `del`, `move` ou `rd` doit d'abord être testée en remplaçant la commande par `echo`.

#### Commandes associées

`ForEach-Object`, `foreach`, `Get-ChildItem`, `if`.

#### Référence

Microsoft Learn : « for ».

# Variables, redirections et scripts avec CMD

Cette catégorie présente les variables, les opérateurs et les redirections, puis la programmation de scripts `.bat` et `.cmd` : arguments, conditions, boucles, sous-programmes et débogage.

## CMD : variables, opérateurs et redirections

### Objectifs d'apprentissage

- Créer, lire, modifier et supprimer des variables d'environnement.
- Utiliser les variables prédéfinies de Windows.
- Maîtriser les redirections et les tubes.
- Enchaîner des commandes avec les opérateurs conditionnels.
- Échapper correctement les caractères spéciaux.
- Comprendre l'expansion retardée.

### Les variables d'environnement

Une variable d'environnement est un couple nom / valeur lu par les programmes. On la lit en entourant son nom de `%` : `%NOM%`.

| Niveau | Portée | Persistance |
|---|---|---|
| Processus (`set`) | Console courante et ses processus enfants | Perdue à la fermeture de la console |
| Utilisateur (`setx`) | Tous les processus futurs de l'utilisateur | Enregistrée dans `HKCU\Environment` |
| Système (`setx /m`) | Tous les utilisateurs | Enregistrée dans `HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment` (droits administrateur) |

Une variable créée avec `setx` n'est visible que dans les consoles ouvertes après la commande, pas dans la console courante.

### Variables prédéfinies courantes

| Variable | Contenu typique |
|---|---|
| `%USERNAME%` | Nom de l'utilisateur |
| `%USERPROFILE%` | `C:\Users\<nom>` |
| `%COMPUTERNAME%` | Nom de l'ordinateur |
| `%USERDOMAIN%` | Domaine ou nom de l'ordinateur |
| `%HOMEDRIVE%`, `%HOMEPATH%` | Lecteur et chemin du profil |
| `%APPDATA%` | `C:\Users\<nom>\AppData\Roaming` |
| `%LOCALAPPDATA%` | `C:\Users\<nom>\AppData\Local` |
| `%TEMP%`, `%TMP%` | Dossier temporaire de l'utilisateur |
| `%WINDIR%`, `%SYSTEMROOT%` | `C:\Windows` |
| `%SYSTEMDRIVE%` | `C:` |
| `%PROGRAMFILES%` | `C:\Program Files` |
| `%PROGRAMFILES(X86)%` | `C:\Program Files (x86)` (systèmes 64 bits) |
| `%PROGRAMDATA%` | `C:\ProgramData` |
| `%PATH%` | Dossiers de recherche des exécutables |
| `%PATHEXT%` | Extensions exécutables (`.COM;.EXE;.BAT;.CMD;...`) |
| `%OS%` | `Windows_NT` |
| `%PROCESSOR_ARCHITECTURE%` | `AMD64`, `x86`, `ARM64` |
| `%NUMBER_OF_PROCESSORS%` | Nombre de processeurs logiques |
| `%CD%` | Dossier courant (variable dynamique) |
| `%DATE%`, `%TIME%` | Date et heure (variables dynamiques) |
| `%RANDOM%` | Nombre aléatoire de 0 à 32767 |
| `%ERRORLEVEL%` | Code de retour de la dernière commande |
| `%CMDCMDLINE%` | Ligne de commande ayant lancé `cmd` |
| `%CMDEXTVERSION%` | Version des extensions de commande |
| `%HIGHESTNUMANODENUMBER%` | Plus grand numéro de nœud NUMA |

Les variables dynamiques (`%CD%`, `%DATE%`, `%TIME%`, `%RANDOM%`, `%ERRORLEVEL%`) n'apparaissent pas dans la liste produite par `set`.

---

### `setx`

#### Définition

Crée ou modifie de façon persistante une variable d'environnement utilisateur ou système.

#### Disponibilité

CMD et PowerShell. Externe (`setx.exe`). Droits administrateur pour `/m` (niveau système).

#### Syntaxe complète

```bat
setx <variable> <valeur> [/s <ordinateur> [/u [<domaine>\]<utilisateur> [/p [<mot de passe>]]]] [/m]
setx <variable> /k <chemin_du_registre> [/s <ordinateur>]
setx /f <fichier> {/a <X>,<Y> | /r <X>,<Y> <chaîne>} [/m] [/d <délimiteurs>]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/m` | Niveau système (`HKLM`) au lieu de l'utilisateur |
| `/s <pc>` | Cible un ordinateur distant |
| `/k <clé>` | Lit la valeur depuis une clé de registre |
| `/x` | Affiche les variables sous forme d'arborescence (selon version) |

#### Exemples simples

```bat
setx PROJET "C:\Projets\Demo"
setx EDITEUR notepad
setx /m JAVA_HOME "C:\Program Files\Java\jdk-21"
```

#### Exemples intermédiaires

```bat
setx PROJET "C:\Projets\Demo"
echo %PROJET%
```

Dans la console courante, `%PROJET%` reste vide : ouvrir une nouvelle console pour voir la valeur.

#### Exemples avancés

```bat
set NOUVEAU=C:\Outils
setx PATH "%PATH%;%NOUVEAU%"
```

Cette forme est dangereuse : `setx` tronque la valeur à 1024 caractères dans les anciennes versions, et fusionne le `PATH` système et utilisateur dans une seule valeur utilisateur. Préférer modifier le `PATH` via les paramètres système ou PowerShell avec `[Environment]::SetEnvironmentVariable`.

#### Résultats attendus

`RÉUSSITE : la valeur spécifiée a été enregistrée.`

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Variable vide après `setx` | Console non rafraîchie | Rouvrir la console |
| « ERREUR : accès au chemin du Registre refusé » | `/m` sans droits | Console administrateur |
| `PATH` tronqué | Limite de longueur | Utiliser PowerShell ou l'interface graphique |

#### Précautions

`setx PATH "%PATH%;..."` écrase le `PATH` utilisateur avec la valeur combinée et peut doubler les entrées. Sauvegardez la valeur d'origine : `echo %PATH% > path_sauvegarde.txt`.

#### Commandes associées

`set`, `[Environment]::SetEnvironmentVariable` (PowerShell), `reg add`.

#### Référence

Microsoft Learn : « setx ».

---

### Expansion et manipulation des variables

CMD offre des transformations directes sur les variables.

#### Sous-chaînes

| Forme | Résultat |
|---|---|
| `%VAR:~n%` | À partir du caractère n (0 = premier) |
| `%VAR:~n,m%` | m caractères à partir de n |
| `%VAR:~-n%` | Les n derniers caractères |
| `%VAR:~0,-n%` | Tout sauf les n derniers caractères |

#### Remplacement

| Forme | Résultat |
|---|---|
| `%VAR:ancien=nouveau%` | Remplace toutes les occurrences |
| `%VAR:ancien=%` | Supprime toutes les occurrences |
| `%VAR:*texte=nouveau%` | Remplace tout ce qui précède `texte` (inclus) |

#### Exemples

```bat
set NOM=fichier_rapport.txt
echo %NOM:~0,7%
echo %NOM:~-3%
echo %NOM:_= %
echo %NOM:.txt=.md%
```

Sorties : `fichier`, `txt`, `fichier rapport.txt`, `fichier_rapport.md`.

#### Arithmétique

```bat
set /a A=10
set /a B=A*3+2
set /a C=B %% 5
set /a D="B >> 1"
echo %A% %B% %C% %D%
```

Dans un script, l'opérateur modulo s'écrit `%%` ; en console, `%`. Les opérateurs `<<`, `>>`, `&`, `|`, `^` doivent être entourés de guillemets car ce sont aussi des opérateurs de CMD. `set /a` ne gère que des entiers 32 bits signés (de -2 147 483 648 à 2 147 483 647) et accepte les formes `+=`, `-=`, `*=`, `/=`, `%%=`.

#### Saisie et valeur par défaut

```bat
set /p NOM=Votre nom [Alice] : 
if "%NOM%"=="" set NOM=Alice
echo Bonjour %NOM%
```

#### Variables spéciales de nombre aléatoire

```bat
set /a TIRAGE=%RANDOM% %% 6 + 1
echo Dé : %TIRAGE%
```

#### Vérifier qu'une variable existe

```bat
if defined PROJET (echo PROJET vaut %PROJET%) else (echo PROJET non défini)
```

---

### Les redirections

Chaque commande dispose de trois flux, identifiés par un numéro (descripteur) :

| Numéro | Flux | Usage |
|---|---|---|
| 0 | Entrée standard (stdin) | Clavier ou fichier |
| 1 | Sortie standard (stdout) | Résultats |
| 2 | Erreur standard (stderr) | Messages d'erreur |

#### Opérateurs

| Opérateur | Effet |
|---|---|
| `>` | Redirige la sortie vers un fichier (crée ou écrase) |
| `>>` | Ajoute la sortie à la fin d'un fichier |
| `<` | Lit l'entrée depuis un fichier |
| `2>` | Redirige les erreurs vers un fichier |
| `2>>` | Ajoute les erreurs à un fichier |
| `2>&1` | Envoie les erreurs dans le même flux que la sortie standard |
| `1>&2` | Envoie la sortie dans le flux des erreurs |
| `>&` | Duplique un descripteur (forme générale : `n>&m`) |
| `\|` | Tube : la sortie de la commande de gauche devient l'entrée de celle de droite |
| `nul` | Périphérique « poubelle » : `> nul`, `2> nul`, `>nul 2>&1` |

#### Exemples simples

```bat
dir > liste.txt
dir C:\Windows >> liste.txt
sort < liste.txt
```

#### Exemples intermédiaires

```bat
dir fichier_absent.txt 2> erreurs.txt
dir fichier_absent.txt > sortie.txt 2>&1
ping -n 1 127.0.0.1 > nul
```

L'ordre compte : `commande > fichier 2>&1` envoie les deux flux dans le fichier, alors que `commande 2>&1 > fichier` laisse les erreurs à l'écran.

#### Exemples avancés

```bat
(echo Ligne 1 & echo Ligne 2 & echo Ligne 3) > bloc.txt
dir /b | find /c /v ""
robocopy C:\Donnees D:\Sauvegarde /e > sauvegarde.log 2>&1
type fichier.txt | findstr /i "erreur" | sort > resultats.txt
```

#### Résultats attendus

Aucun affichage à l'écran quand la sortie est redirigée ; le fichier est créé ou complété.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Un espace est écrit dans le fichier | `echo a > f.txt` | `echo a> f.txt` |
| « Le fichier est utilisé par un autre processus » | Lecture et écriture simultanées du même fichier | Passer par un fichier temporaire |
| Un fichier vide est créé alors que la commande a échoué | `>` crée le fichier avant l'exécution | Vérifier le code de retour |
| `echo 1>fichier` écrit une ligne vide | `1>` est lu comme descripteur | `echo 1 >fichier` ou `(echo 1)>fichier` |

#### Précautions

`>` écrase silencieusement un fichier existant. Utiliser `>>` pour conserver le contenu. Ne pas rediriger la sortie d'une commande vers l'un de ses propres fichiers d'entrée.

---

### Les opérateurs d'enchaînement

| Opérateur | Effet |
|---|---|
| `cmd1 & cmd2` | Exécute cmd1 puis cmd2, quel que soit le résultat |
| `cmd1 && cmd2` | Exécute cmd2 seulement si cmd1 réussit (code 0) |
| `cmd1 \|\| cmd2` | Exécute cmd2 seulement si cmd1 échoue (code différent de 0) |
| `( ... )` | Regroupe plusieurs commandes en un bloc |
| `cmd1 && cmd2 \|\| cmd3` | cmd3 s'exécute aussi si cmd2 échoue : à manier avec précaution |

#### Exemples

```bat
mkdir essai && echo Dossier créé
mkdir essai || echo Le dossier existe peut-être
ping -n 1 8.8.8.8 >nul && (echo Internet OK) || (echo Pas de connexion)
cd /d D:\ & dir & cd /d C:\
```

#### Piège classique

```bat
cmd1 && cmd2 || cmd3
```

Si `cmd1` réussit mais `cmd2` échoue, `cmd3` s'exécute quand même. Pour une vraie alternative, utiliser `if` ou `else`.

---

### Caractères spéciaux et échappement

| Caractère | Rôle dans CMD | Écrire littéralement |
|---|---|---|
| `&` | Enchaînement | `^&` |
| `\|` | Tube | `^\|` |
| `<` `>` | Redirection | `^<` `^>` |
| `^` | Échappement | `^^` |
| `(` `)` | Blocs | `^(` `^)` (dans un bloc) |
| `%` | Variable | `%%` dans un script ; `^%` ou `%` isolé en console |
| `!` | Expansion retardée (si activée) | `^^!` |
| `"` | Délimite une chaîne avec espaces | `\"` pour certains programmes ; `""` en CMD |
| `,` `;` `=` | Séparateurs d'arguments | Entourer l'argument de guillemets |
| `*` `?` | Jokers (gérés par la commande) | Entre guillemets selon la commande |

#### Exemples

```bat
echo Salle A ^& Salle B
echo 100%% terminé
echo ^<titre^>
echo Les parenthèses ^(sont^) échappées
echo "Texte avec & et | à l'intérieur de guillemets"
```

Entre guillemets, `&`, `|`, `<` et `>` ne sont pas interprétés ; les guillemets sont toutefois affichés par `echo`.

#### Guillemets et espaces

```bat
set "DOSSIER=C:\Mon Dossier"
echo %DOSSIER%
cd /d "%DOSSIER%"
```

La forme `set "VAR=valeur"` est recommandée : elle empêche les espaces finaux accidentels et protège les caractères spéciaux.

---

### L'expansion retardée

Dans un bloc entre parenthèses (`if`, `for`), CMD remplace toutes les variables `%VAR%` avant d'exécuter le bloc. Une modification de la variable dans le bloc n'est donc pas visible par `%VAR%` dans le même bloc.

#### Problème

```bat
@echo off
set COMPTEUR=0
for %%i in (1 2 3) do (
  set /a COMPTEUR+=1
  echo Compteur : %COMPTEUR%
)
```

Cette boucle affiche trois fois `Compteur : 0`.

#### Solution

```bat
@echo off
setlocal enabledelayedexpansion
set COMPTEUR=0
for %%i in (1 2 3) do (
  set /a COMPTEUR+=1
  echo Compteur : !COMPTEUR!
)
endlocal
```

Résultat : 1, 2 puis 3.

#### Activer l'expansion retardée

| Méthode | Portée |
|---|---|
| `setlocal enabledelayedexpansion` | Dans le script, jusqu'à `endlocal` |
| `cmd /v:on` | Pour toute une instance de `cmd` |
| Clé de registre `DelayedExpansion` | Pour toutes les consoles (déconseillé) |

#### Précaution

Quand l'expansion retardée est active, le caractère `!` devient spécial : les noms de fichiers qui en contiennent peuvent être mal traités dans une boucle `for`. Activer `enabledelayedexpansion` seulement dans les blocs qui en ont besoin.

---

### Traitement interactif et dans un script

| Point | Console | Script `.cmd` |
|---|---|---|
| Variable de boucle `for` | `%i` | `%%i` |
| Modulo dans `set /a` | `%` | `%%` |
| Écho des commandes | Activé | Activé, sauf `@echo off` |
| `exit` | Ferme la console | Ferme la console ; `exit /b` quitte seulement le script |
| Paramètres | Sans objet | `%1` à `%9`, `%*` |
| `::` en commentaire | Fonctionne | Fonctionne hors des blocs |

## CMD : programmation et scripts

### Objectifs d'apprentissage

- Écrire, exécuter et déboguer des fichiers `.bat` et `.cmd`.
- Gérer les arguments, les conditions, les boucles et les codes de retour.
- Structurer un script avec des fonctions simulées.
- Appliquer les bonnes pratiques.

### `.bat` ou `.cmd` ?

Les deux extensions sont exécutées par `cmd.exe`. La différence tient au comportement d'`ERRORLEVEL` : dans un `.bat`, certaines commandes (`append`, `dpath`, `ftype`, `set`, `path`, `assoc`, `prompt`) ne modifient `ERRORLEVEL` qu'en cas d'erreur, alors que dans un `.cmd` elles le modifient aussi en cas de succès (remise à 0). On préfère `.cmd` pour les scripts modernes.

### Structure type d'un script

```bat
@echo off
setlocal enabledelayedexpansion
title Mon script

rem --- Variables de configuration ---
set "SRC=C:\Donnees"
set "DST=D:\Sauvegarde"

rem --- Programme principal ---
call :verifier_dossier "%SRC%" || exit /b 1
call :sauvegarder
exit /b 0

rem --- Fonctions ---
:verifier_dossier
if not exist "%~1" (
  echo Dossier introuvable : %~1
  exit /b 1
)
exit /b 0

:sauvegarder
robocopy "%SRC%" "%DST%" /e /r:2 /w:5 /np >nul
if %errorlevel% geq 8 (
  echo Erreur de sauvegarde
  exit /b 1
)
echo Sauvegarde terminée
exit /b 0
```

### Les arguments : `%0` à `%9`, `%*`

| Forme | Contenu |
|---|---|
| `%0` | Nom du script tel qu'appelé |
| `%1` à `%9` | Arguments 1 à 9 |
| `%*` | Tous les arguments |
| `shift` | Décale les arguments (`%2` devient `%1`) |

#### Modificateurs sur les arguments

| Forme | Résultat |
|---|---|
| `%~1` | Argument sans guillemets |
| `%~f1` | Chemin complet |
| `%~d1` | Lecteur |
| `%~p1` | Chemin sans lecteur |
| `%~n1` | Nom sans extension |
| `%~x1` | Extension |
| `%~dp0` | Lecteur et dossier du script (avec `\` final) |
| `%~nx0` | Nom et extension du script |
| `%~f0` | Chemin complet du script |
| `%~s1` | Chemin court (8.3) |
| `%~a1` | Attributs |
| `%~t1` | Date et heure |
| `%~z1` | Taille |
| `%~$PATH:1` | Cherche l'argument dans le `PATH` |

#### Exemple

```bat
@echo off
echo Script : %~nx0
echo Dossier : %~dp0
echo Premier argument : %~1
echo Nom sans extension : %~n1
echo Extension : %~x1
echo Tous : %*
```

Appel : `args.cmd "C:\Docs\rapport final.pdf" autre`.

#### Parcourir tous les arguments avec `shift`

```bat
@echo off
:boucle
if "%~1"=="" goto fin
echo Argument : %~1
shift
goto boucle
:fin
```

#### Vérifier les arguments

```bat
@echo off
if "%~1"=="" (
  echo Usage : %~nx0 ^<fichier^>
  exit /b 1
)
if not exist "%~1" (
  echo Fichier introuvable : %~1
  exit /b 2
)
echo Traitement de %~1
```

---

### `if`

#### Définition

Exécute une commande selon une condition.

#### Disponibilité

CMD. Interne.

#### Syntaxe complète

```bat
if [not] errorlevel <n> <commande> [else <commande>]
if [not] <chaîne1>==<chaîne2> <commande> [else <commande>]
if [not] exist <fichier> <commande> [else <commande>]
if [/i] <chaîne1> <opérateur> <chaîne2> <commande> [else <commande>]
if [not] defined <variable> <commande> [else <commande>]
if [not] cmdextversion <n> <commande>
```

#### Opérateurs de comparaison

| Opérateur | Signification |
|---|---|
| `equ` | Égal |
| `neq` | Différent |
| `lss` | Inférieur |
| `leq` | Inférieur ou égal |
| `gtr` | Supérieur |
| `geq` | Supérieur ou égal |

`/i` ignore la casse. Les comparaisons `equ`, `lss`, etc. sont numériques si les deux opérandes sont des nombres, sinon alphabétiques.

#### Exemples simples

```bat
if exist rapport.txt echo Le fichier existe
if not exist sauvegarde md sauvegarde
if "%USERNAME%"=="Admin" echo Bonjour administrateur
```

#### Exemples intermédiaires

```bat
if %NOMBRE% gtr 10 (echo Grand) else (echo Petit)
if /i "%REP%"=="oui" echo Confirmé
if defined PROJET echo Projet : %PROJET%
```

#### Exemples avancés

```bat
@echo off
ping -n 1 8.8.8.8 >nul
if errorlevel 1 (
  echo Pas de connexion
) else (
  echo Connexion active
)
```

#### Précautions

- Le `else` doit se trouver sur la même ligne que la parenthèse fermante : `) else (`.
- Pour comparer des chaînes pouvant être vides, entourer chaque opérande de guillemets.
- `if errorlevel n` est vrai pour tout code supérieur ou égal à n ; `if %errorlevel% equ n` teste l'égalité.

#### Référence

Microsoft Learn : « if ».

---

### `goto`, étiquettes (labels) et fonctions simulées

#### Définition

`goto` saute à une étiquette (`:nom`) du script. `call :nom` appelle une étiquette comme une sous-routine, avec retour.

#### Syntaxe complète

```bat
goto <étiquette>
goto :eof
call :<étiquette> [<arguments>]
exit /b [<code>]
```

`goto :eof` (ou `exit /b`) termine le script ou la sous-routine courante. Les étiquettes ont au plus 8 caractères significatifs dans les anciens interpréteurs, ce qui n'est plus le cas sous Windows moderne.

#### Exemple : fonction avec paramètres et valeur de retour

```bat
@echo off
setlocal
call :carre 7 RESULTAT
echo Le carré de 7 est %RESULTAT%
call :bonjour Alice
exit /b 0

:carre
set /a %2=%1*%1
exit /b 0

:bonjour
echo Bonjour %~1 !
exit /b 0
```

Le deuxième paramètre de `:carre` contient le nom de la variable de retour ; `set /a %2=...` la remplit. Cette technique contourne l'absence de valeur de retour dans CMD.

#### Retourner plusieurs valeurs sans perdre le contexte

```bat
@echo off
setlocal
call :decouper "2026-11-22" ANNEE MOIS JOUR
echo Année %ANNEE%, mois %MOIS%, jour %JOUR%
exit /b 0

:decouper
for /f "tokens=1-3 delims=-" %%a in ("%~1") do (
  endlocal
  set "%~2=%%a"
  set "%~3=%%b"
  set "%~4=%%c"
)
exit /b 0
```

Dans cet exemple, `%~2`, `%~3` et `%~4` sont développés dès la lecture du bloc, avant l'exécution de `endlocal` ; c'est ce qui permet de faire sortir les valeurs de la zone locale.

#### Précautions

Toute sous-routine doit se terminer par `exit /b` ou `goto :eof`, sinon l'exécution se poursuit dans la suivante. Placer le programme principal avant les sous-routines et terminer par `exit /b`.

---

### `errorlevel` et codes de retour

Chaque programme renvoie un code entier : 0 signifie succès, toute autre valeur signale une erreur (le sens exact dépend du programme).

```bat
ping -n 1 inconnu.invalid >nul 2>&1
echo Code : %errorlevel%
if errorlevel 1 echo Echec

if %errorlevel% neq 0 (
  echo Erreur numéro %errorlevel%
  exit /b %errorlevel%
)
```

Codes fréquents :

| Code | Signification courante |
|---|---|
| 0 | Succès |
| 1 | Erreur générale |
| 2 | Fichier introuvable (selon l'outil) |
| 5 | Accès refusé |
| 9009 | Commande introuvable (message « n'est pas reconnu ») |

Les opérateurs `&&` et `||` s'appuient sur ce code : `cmd1 && cmd2` exécute `cmd2` si le code est 0.

Pour définir son propre code de retour : `exit /b 3`. Pour le récupérer dans l'appelant : `%errorlevel%`.

---

### `choice`, `set /p` et menus interactifs

Menu de base avec `choice` :

```bat
@echo off
:menu
cls
echo ===== MENU =====
echo 1. Afficher l'adresse IP
echo 2. Afficher l'espace disque
echo 3. Quitter
choice /c 123 /n /m "Votre choix : "
if errorlevel 3 goto fin
if errorlevel 2 goto disque
if errorlevel 1 goto ip

:ip
ipconfig | findstr /c:"IPv4"
pause
goto menu

:disque
fsutil volume diskfree C:
pause
goto menu

:fin
exit /b 0
```

Les tests `if errorlevel` vont du plus grand au plus petit, car chaque test est vrai pour toute valeur supérieure ou égale.

---

### Les boucles

#### Boucle `for` sur un ensemble

```bat
for %%i in (rouge vert bleu) do echo Couleur : %%i
```

#### Boucle numérique

```bat
for /l %%i in (1,1,5) do echo Tour %%i
for /l %%i in (10,-2,0) do echo %%i
```

La syntaxe est `(début,pas,fin)`.

#### Boucle sur des fichiers et des dossiers

```bat
for %%f in (*.txt) do echo %%~nxf
for /r C:\Projet %%f in (*.log) do echo %%f
for /d %%d in (*) do echo Dossier : %%d
```

#### Boucle sur le contenu

```bat
for /f "tokens=1,2 delims=;" %%a in (donnees.csv) do echo %%a - %%b
for /f "skip=1 delims=" %%l in (liste.txt) do echo %%l
for /f "tokens=*" %%o in ('hostname') do echo Nom : %%o
```

#### Boucle avec `goto`

```bat
@echo off
set /a N=1
:debut
if %N% gtr 5 goto fin
echo Valeur %N%
set /a N+=1
goto debut
:fin
```

#### Boucle `while` simulée avec lecture d'entrée

```bat
@echo off
:demande
set /p MOT=Mot de passe : 
if not "%MOT%"=="secret" goto demande
echo Accès accordé
```

---

### `setlocal`, `endlocal` et portée des variables

- Sans `setlocal`, un script modifie l'environnement de la console qui l'a lancé (les variables créées subsistent après la fin).
- `setlocal` ouvre une copie isolée de l'environnement ; `endlocal` (ou la fin du script) la détruit.
- Les appels `call :fonction` partagent les variables du script appelant.

```bat
@echo off
setlocal
set TEMPORAIRE=Valeur interne
echo %TEMPORAIRE%
endlocal
echo [%TEMPORAIRE%]
```

La dernière ligne affiche `[]` : la variable n'existe plus.

---

### Les fichiers temporaires

```bat
@echo off
set "TMPF=%TEMP%\sortie_%RANDOM%.tmp"
ipconfig /all > "%TMPF%"
findstr /i "DNS" "%TMPF%"
del "%TMPF%"
```

Utiliser `%TEMP%` plutôt que le dossier courant, un nom unique (`%RANDOM%`, ou horodatage), et supprimer le fichier avant de quitter, y compris en cas d'erreur.

---

### Interactions avec les programmes externes

```bat
rem Lancer et attendre
start /wait notepad.exe

rem Lancer sans attendre
start "" "C:\Program Files\App\app.exe"

rem Récupérer la sortie d'un programme
for /f "delims=" %%v in ('git --version') do set "VERSION=%%v"
echo %VERSION%

rem Appeler PowerShell depuis CMD
powershell -NoProfile -Command "Get-Date -Format 'yyyy-MM-dd'"

rem Lancer un script PowerShell sans modifier la stratégie globale
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0script.ps1"

rem Appeler un autre script CMD et récupérer son code
call autre.cmd
echo Code de retour : %errorlevel%
```

`-ExecutionPolicy Bypass` ne s'applique qu'à ce processus ; il ne doit être employé que pour des scripts dont vous connaissez la provenance.

---

### Techniques de débogage

| Technique | Mise en œuvre |
|---|---|
| Afficher les commandes | Retirer `@echo off` ou le remplacer par `@echo on` |
| Afficher une variable | `echo [%VAR%]` : les crochets révèlent les espaces |
| Pause pour inspecter | `pause` aux endroits clés |
| Tracer l'exécution | `echo ETAPE 3 atteinte` |
| Neutraliser une commande dangereuse | Préfixer par `echo` pour voir ce qui serait exécuté |
| Journaliser | `commande >> debug.log 2>&1` |
| Console persistante | Lancer le script depuis `cmd /k` plutôt que par double-clic |
| Vérifier le code de retour | `echo Code : %errorlevel%` après chaque appel important |
| Isoler le problème | Copier le script et en retirer des blocs successivement |

Exemple de neutralisation :

```bat
for %%f in (*.tmp) do echo del "%%f"
```

Une fois la sortie vérifiée, retirer `echo`.

---

### Bonnes pratiques

1. Commencer par `@echo off` et `setlocal`.
2. Toujours entourer de guillemets les chemins et les variables contenant des chemins : `"%DOSSIER%"`.
3. Utiliser `set "VAR=valeur"` pour éviter les espaces parasites.
4. Utiliser `%~dp0` pour les chemins relatifs au script, plutôt que de supposer le dossier courant.
5. Vérifier les prérequis (fichiers, droits) au début et sortir avec un code d'erreur explicite.
6. Tester les codes de retour des commandes critiques.
7. Éviter `::` dans les blocs entre parenthèses ; utiliser `rem`.
8. Ne jamais placer `pause` dans un script destiné à l'automatisation.
9. Nommer les sous-routines clairement et les terminer par `exit /b`.
10. Tester d'abord sur un dossier d'essai toute commande destructive (`del`, `rd`, `robocopy /mir`).
11. Commenter les parties non évidentes et indiquer l'usage en en-tête.
12. Pour les traitements complexes (JSON, objets, dates, calculs décimaux), préférer PowerShell.

# Administration du système avec CMD

Cette catégorie traite de l'administration de base du système, de la gestion des utilisateurs, des groupes et des permissions, puis de la gestion des processus, des services et des tâches planifiées (`schtasks`).

## CMD : administration système de base

### Objectifs d'apprentissage

- Identifier la machine, la version de Windows, le matériel et l'état du système.
- Savoir si une console est élevée.
- Mesurer des temps d'attente dans un script avec `timeout`.
- Connaître l'état de dépréciation de `wmic` et ses alternatives.

### `hostname`

#### Définition

Affiche le nom de l'ordinateur.

#### Disponibilité

CMD et PowerShell. Externe (`hostname.exe`). Aucun privilège.

#### Syntaxe

```bat
hostname
```

#### Exemples

```bat
hostname
echo %COMPUTERNAME%
hostname > nom_machine.txt
```

#### Erreurs, précautions

Aucune erreur typique. `hostname` ne modifie pas le nom : pour renommer, utiliser `wmic computersystem` (déprécié) ou `Rename-Computer` (PowerShell), avec redémarrage.

#### Commandes associées

`systeminfo`, `whoami`, `Rename-Computer`.

#### Référence

Microsoft Learn : « hostname ».

---

### `systeminfo`

#### Définition

Affiche la configuration du système : version et édition de Windows, date d'installation, dernier démarrage, fabricant, processeurs, mémoire, correctifs, cartes réseau, prise en charge de Hyper-V.

#### Disponibilité

CMD et PowerShell. Externe (`systeminfo.exe`). Aucun privilège pour la machine locale ; droits administrateur sur la cible pour un ordinateur distant.

#### Syntaxe complète

```bat
systeminfo [/s <ordinateur> [/u <domaine>\<utilisateur> [/p <mot de passe>]]] [/fo {TABLE | LIST | CSV}] [/nh]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/s <pc>` | Ordinateur distant |
| `/u`, `/p` | Compte utilisé pour la connexion distante |
| `/fo <format>` | Format de sortie : `TABLE`, `LIST` ou `CSV` |
| `/nh` | Sans en-tête (avec `TABLE` et `CSV`) |

#### Exemples simples

```bat
systeminfo
systeminfo | more
systeminfo > systeme.txt
```

#### Exemples intermédiaires

```bat
systeminfo | findstr /b /c:"Nom de l'hôte" /c:"Nom du système d'exploitation" /c:"Version du système"
systeminfo | findstr /i "mémoire"
systeminfo /fo csv > systeme.csv
```

Les libellés sont localisés : en français, `Nom de l'hôte`, `Nom du système d'exploitation` ; en anglais, `Host Name`, `OS Name`. Les scripts destinés à plusieurs langues devraient plutôt utiliser PowerShell (`Get-ComputerInfo`).

#### Exemples avancés

```bat
systeminfo /fo csv /nh | find /c ","
systeminfo /s SRV01 /u DOMAINE\admin /fo list
```

#### Résultats attendus

Un bloc de lignes `Nom : valeur`. Les sections `Correctif(s)` et `Carte(s) réseau` listent chacune plusieurs éléments.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Accès refusé » sur un poste distant | Droits ou pare-feu | Compte administrateur, règle WMI et RPC |
| Exécution lente (plusieurs secondes) | Requêtes WMI | Normal |
| Libellés illisibles dans le fichier | Page de codes | `chcp 65001` ou lecture avec encodage OEM |

#### Précautions

Le rapport contient des informations sensibles (nom de machine, correctifs, adresses) : à ne pas partager sans nettoyage.

#### Commandes associées

`ver`, `msinfo32`, `Get-ComputerInfo`, `Get-CimInstance Win32_OperatingSystem`.

#### Référence

Microsoft Learn : « systeminfo ».

---

### `timeout`

#### Définition

Attend un nombre de secondes ou la pression d'une touche.

#### Disponibilité

CMD et PowerShell. Externe (`timeout.exe`), disponible depuis Windows Vista. Aucun privilège.

#### Syntaxe

```bat
timeout /t <secondes> [/nobreak]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/t <n>` | Durée en secondes (de -1 à 99999) ; -1 attend indéfiniment une touche |
| `/nobreak` | Ignore les touches : seul `Ctrl + C` interrompt |

#### Exemples

```bat
timeout /t 5
timeout /t 10 /nobreak
timeout /t 3 >nul
timeout /t -1
```

#### Erreurs fréquentes

« ERREUR : l'redirection d'entrée n'est pas prise en charge » quand l'entrée standard est redirigée (par exemple dans certaines tâches planifiées ou avec un tube) : utiliser `ping -n 4 127.0.0.1 >nul` comme attente de 3 secondes environ, ou `powershell -Command "Start-Sleep 3"`.

#### Commandes associées

`pause`, `choice /t`, `Start-Sleep`.

#### Référence

Microsoft Learn : « timeout ».

---

### `wmic` : état de dépréciation et alternatives

#### Définition

`wmic` (Windows Management Instrumentation Command-line) interroge et administre WMI depuis CMD.

#### Disponibilité et état

Déprécié depuis Windows 10, version 21H1 (et Windows Server 2022). Sur Windows 11, il est une fonctionnalité à la demande ; à partir de Windows 11 24H2, elle n'est plus installée par défaut. Un script qui dépend de `wmic` peut donc échouer sur une installation récente. Microsoft recommande PowerShell (cmdlets CIM).

#### Syntaxe historique

```bat
wmic <alias> [where "<condition>"] get <propriétés> [/format:<format>]
```

#### Exemples historiques

```bat
wmic os get Caption,Version,OSArchitecture
wmic cpu get Name,NumberOfCores
wmic logicaldisk get DeviceID,Size,FreeSpace
wmic process where "name='notepad.exe'" get ProcessId
wmic bios get SerialNumber
```

#### Équivalents PowerShell (recommandés)

| Besoin | `wmic` | PowerShell |
|---|---|---|
| Système | `wmic os get Caption,Version` | `Get-CimInstance Win32_OperatingSystem \| Select-Object Caption,Version` |
| Processeur | `wmic cpu get Name` | `Get-CimInstance Win32_Processor \| Select-Object Name,NumberOfCores` |
| Disques | `wmic logicaldisk get DeviceID,Size,FreeSpace` | `Get-CimInstance Win32_LogicalDisk \| Select-Object DeviceID,Size,FreeSpace` |
| Numéro de série | `wmic bios get SerialNumber` | `(Get-CimInstance Win32_BIOS).SerialNumber` |
| Processus | `wmic process list brief` | `Get-CimInstance Win32_Process` |
| Logiciels installés | `wmic product get Name` | `Get-Package` ou lecture du registre (voir remarque) |

Remarque : `wmic product` et `Win32_Product` déclenchent une revalidation des installations MSI et sont déconseillés pour l'inventaire ; préférer le registre ou `winget list`.

#### Utilisation depuis CMD sans `wmic`

```bat
powershell -NoProfile -Command "(Get-CimInstance Win32_BIOS).SerialNumber"
powershell -NoProfile -Command "Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version | Format-List"
```

#### Précautions

Ne pas bâtir de nouveaux scripts sur `wmic`. Pour migrer un script existant, remplacer chaque appel par la commande CIM équivalente.

#### Référence

Microsoft Learn : « WMI command-line (WMIC) utility deprecation ».

## CMD : gestion des utilisateurs, groupes et permissions

### Objectifs d'apprentissage

- Distinguer comptes locaux, comptes Microsoft et comptes de domaine.
- Identifier l'utilisateur, ses groupes et ses privilèges.
- Créer, modifier et supprimer des comptes et des groupes locaux.
- Lancer un programme avec un autre compte.
- Lire et modifier les permissions NTFS avec `icacls` et `takeown`.

### Notions de base

| Notion | Explication |
|---|---|
| Compte local | Compte enregistré dans la base SAM de l'ordinateur ; connexion sans réseau |
| Compte Microsoft | Compte en ligne lié à un profil local ; le nom local diffère souvent de l'adresse e-mail |
| Compte de domaine | Compte géré par Active Directory ; syntaxe `DOMAINE\utilisateur` ou `utilisateur@domaine` |
| Groupe | Ensemble de comptes auquel on attribue des droits (Administrateurs, Utilisateurs, Utilisateurs du Bureau à distance) |
| SID | Identifiant de sécurité unique d'un compte ou d'un groupe (`S-1-5-21-...-RID`) |
| Session | Connexion interactive ou distante, identifiée par un numéro |
| Privilège | Droit système (par exemple « Arrêter le système », « Charger des pilotes ») |
| UAC | Contrôle de compte d'utilisateur : un administrateur utilise par défaut un jeton réduit, puis un jeton élevé sur confirmation |
| Stratégie | Règle appliquée par stratégie locale ou de groupe (mot de passe, verrouillage, audit) |

Les éditions Famille de Windows n'incluent pas `lusrmgr.msc` ni l'éditeur de stratégie locale (`gpedit.msc`) ; les commandes `net user` et `net localgroup` restent disponibles.

---

### `whoami`

#### Définition

Affiche l'utilisateur courant, son domaine, ses groupes, ses privilèges et son SID.

#### Disponibilité

CMD et PowerShell. Externe (`whoami.exe`). Aucun privilège.

#### Syntaxe complète

```bat
whoami [/upn | /fqdn | /logonid]
whoami {/user | /groups | /claims | /priv} [/fo {TABLE | LIST | CSV}] [/nh]
whoami /all [/fo {TABLE | LIST | CSV}] [/nh]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| (aucune) | `domaine\utilisateur` |
| `/user` | Utilisateur et SID |
| `/groups` | Groupes et attributs |
| `/priv` | Privilèges et leur état (activé ou désactivé) |
| `/all` | Tout ce qui précède |
| `/upn` | Nom d'utilisateur principal (domaine) |
| `/fqdn` | Nom complet |
| `/logonid` | Identifiant de session de connexion |

#### Exemples simples

```bat
whoami
whoami /user
whoami /groups
```

#### Exemples intermédiaires

```bat
whoami /priv
whoami /all > identite.txt
whoami /groups /fo csv /nh
```

#### Exemples avancés

```bat
whoami /groups | find "S-1-5-32-544" >nul && (echo Membre du groupe Administrateurs) || (echo Non membre)
whoami /groups | find "S-1-16-12288" >nul && (echo Jeton élevé) || (echo Jeton non élevé)
```

Le SID `S-1-5-32-544` identifie le groupe Administrateurs (indépendamment de la langue) ; `S-1-16-12288` est le niveau d'intégrité « Élevé », présent quand la console est lancée en administrateur.

#### Résultats attendus

`pc01\alice`. Pour `/priv`, des lignes `SeShutdownPrivilege ... Désactivé`.

#### Erreurs fréquentes

« L'option `/upn` n'est pas applicable » hors domaine.

#### Précautions

Un privilège « Désactivé » est disponible mais non actif : ce n'est pas une absence de droit.

#### Commandes associées

`net user`, `query user`, `[Security.Principal.WindowsIdentity]::GetCurrent()`.

#### Référence

Microsoft Learn : « whoami ».

---

### `net user`

#### Définition

Crée, modifie, active, désactive, supprime ou affiche des comptes d'utilisateurs locaux (ou de domaine avec `/domain`).

#### Disponibilité

CMD et PowerShell. Externe (`net.exe`). Droits administrateur pour toute modification. Disponible sur toutes les éditions.

#### Syntaxe complète

```bat
net user [<nom> [<mot de passe> | *] [options]] [/domain]
net user <nom> {<mot de passe> | *} /add [options] [/domain]
net user <nom> [/delete] [/domain]
```

#### Options principales

| Option | Effet |
|---|---|
| `/add` | Crée le compte |
| `/delete` | Supprime le compte |
| `*` | Demande le mot de passe sans l'afficher |
| `/active:{yes\|no}` | Active ou désactive le compte |
| `/fullname:"<nom>"` | Nom complet |
| `/comment:"<texte>"` | Commentaire |
| `/expires:{<date> \| never}` | Date d'expiration |
| `/passwordchg:{yes\|no}` | L'utilisateur peut changer son mot de passe |
| `/passwordreq:{yes\|no}` | Mot de passe obligatoire |
| `/logonpasswordchg:{yes\|no}` | Changement à la prochaine ouverture de session |
| `/homedir:<chemin>` | Dossier de base |
| `/profilepath:<chemin>` | Chemin du profil |
| `/times:{<jour>,<heure> \| all}` | Horaires de connexion autorisés |
| `/workstations:{<pc> \| *}` | Postes autorisés |

#### Exemples simples

```bat
net user
net user alice
net user /?
```

#### Exemples intermédiaires

```bat
net user stagiaire * /add /fullname:"Stagiaire Été" /comment:"Compte temporaire"
net user stagiaire /active:no
net user stagiaire /expires:31/12/2026
```

Le format de date dépend des paramètres régionaux.

#### Exemples avancés

```bat
net user stagiaire /logonpasswordchg:yes
net user stagiaire /times:lundi-vendredi,08:00-18:00
net user stagiaire /delete
```

#### Résultats attendus

`La commande s'est terminée correctement.` Pour l'affichage d'un compte : nom, nom complet, compte actif, expiration du compte, dernier changement de mot de passe, groupes locaux et globaux, dernier accès.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Erreur système 5 : accès refusé | Console non élevée | Console administrateur |
| Erreur système 2224 : le compte existe déjà | Nom déjà utilisé | Choisir un autre nom |
| Erreur système 2245 : mot de passe trop court ou non conforme | Stratégie de mot de passe | Respecter la longueur et la complexité (`net accounts`) |
| Erreur système 2221 : nom d'utilisateur introuvable | Faute de frappe | `net user` pour lister |

#### Précautions

Saisir un mot de passe en clair dans la commande (`net user nom MotDePasse /add`) le laisse dans l'historique de la console et éventuellement dans les journaux. Utiliser `*`. Ne supprimez jamais un compte sans avoir sauvegardé ses données : le profil n'est pas supprimé automatiquement, mais les fichiers chiffrés EFS deviennent illisibles sans la clé.

#### Commandes associées

`net localgroup`, `net accounts`, `New-LocalUser` (PowerShell).

#### Référence

Microsoft Learn : « net user ».

---

### `net localgroup` et `net group`

#### Définition

`net localgroup` gère les groupes locaux et leurs membres ; `net group` gère les groupes globaux d'un domaine (uniquement sur un contrôleur de domaine ou avec `/domain`).

#### Disponibilité

CMD et PowerShell. Externes (`net.exe`). Droits administrateur pour modifier.

#### Syntaxe complète

```bat
net localgroup [<groupe> [/comment:"<texte>"]] [/domain]
net localgroup <groupe> {/add | /delete} [/comment:"<texte>"] [/domain]
net localgroup <groupe> <membre> [...] {/add | /delete} [/domain]
net group [<groupe> [/comment:"<texte>"]] [/domain]
```

#### Exemples simples

```bat
net localgroup
net localgroup Administrateurs
net localgroup "Utilisateurs du Bureau à distance"
```

#### Exemples intermédiaires

```bat
net localgroup Comptabilite /add /comment:"Service comptabilité"
net localgroup Comptabilite alice bob /add
net localgroup Comptabilite alice /delete
```

#### Exemples avancés

```bat
net localgroup Administrateurs stagiaire /add
net localgroup Administrateurs stagiaire /delete
net localgroup Administrateurs | find /i "stagiaire" >nul && echo stagiaire est administrateur
```

L'ajout d'un compte de domaine s'écrit `net localgroup Administrateurs DOMAINE\utilisateur /add`.

#### Résultats attendus

La liste des groupes avec le préfixe `*`, ou la liste des membres d'un groupe.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Erreur système 1376 : groupe introuvable | Nom incorrect ou localisé | Lister avec `net localgroup` |
| Erreur système 1378 : membre déjà dans le groupe | Doublon | Aucune action |
| Erreur système 1387 : membre introuvable | Compte absent | Créer le compte d'abord |

#### Précautions

Ajouter un compte au groupe Administrateurs donne un contrôle total de l'ordinateur. Appliquer le principe du moindre privilège.

#### Commandes associées

`Get-LocalGroup`, `Add-LocalGroupMember`, `dsquery`.

#### Référence

Microsoft Learn : « net localgroup », « net group ».

---

### `net accounts`

#### Définition

Affiche ou modifie les stratégies de mot de passe et de verrouillage des comptes locaux, et les paramètres d'expiration des sessions.

#### Disponibilité

CMD. Externe (`net.exe`). Droits administrateur pour modifier.

#### Syntaxe complète

```bat
net accounts [/forcelogoff:{<minutes> | no}] [/minpwlen:<n>] [/maxpwage:{<jours> | unlimited}] [/minpwage:<jours>] [/uniquepw:<n>] [/domain]
```

Les paramètres de verrouillage `/lockoutthreshold`, `/lockoutduration` et `/lockoutwindow` sont disponibles dans les versions récentes de Windows.

#### Exemples

```bat
net accounts
net accounts /minpwlen:12
net accounts /maxpwage:90 /uniquepw:5
net accounts /lockoutthreshold:5 /lockoutduration:30 /lockoutwindow:30
```

#### Résultats attendus

Un tableau : durée avant déconnexion forcée, âge minimal et maximal du mot de passe, longueur minimale, historique, seuil de verrouillage.

#### Précautions

Un seuil de verrouillage trop bas expose à des blocages malveillants ; un âge maximal trop court pousse à des mots de passe faibles. Sur un poste de domaine, la stratégie de groupe prévaut.

#### Commandes associées

`secedit`, `gpresult`, `net user`.

#### Référence

Microsoft Learn : « net accounts ».

---

### `runas`

#### Définition

Exécute un programme sous l'identité d'un autre utilisateur.

#### Disponibilité

CMD et PowerShell. Externe (`runas.exe`). Nécessite le service « Ouverture de session secondaire » (`seclogon`). Aucun privilège particulier, mais il faut connaître le mot de passe du compte cible.

#### Syntaxe complète

```bat
runas [{/profile | /noprofile}] [/env] [{/netonly | /savecred}] [/smartcard] [/showtrustlevels] [/trustlevel:<niveau>] /user:<compte> "<programme>"
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/user:<compte>` | `utilisateur@domaine` ou `domaine\utilisateur` |
| `/noprofile` | Ne charge pas le profil (démarrage plus rapide) |
| `/profile` | Charge le profil (par défaut) |
| `/env` | Utilise l'environnement courant |
| `/netonly` | Les identifiants ne servent qu'aux connexions réseau |
| `/savecred` | Enregistre le mot de passe (déconseillé) |
| `/smartcard` | Carte à puce |

#### Exemples simples

```bat
runas /user:Administrateur notepad
runas /user:PC01\alice "cmd.exe"
runas /user:DOMAINE\admin "mmc.exe %windir%\system32\compmgmt.msc"
```

#### Exemples intermédiaires

```bat
runas /user:admin@domaine.local "cmd /k title Console admin"
runas /netonly /user:DOMAINE\admin "mmc.exe"
```

#### Résultats attendus

L'invite « Entrez le mot de passe pour ... » apparaît, puis le programme s'ouvre sous le compte indiqué.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « RUNAS ERROR: Unable to run » | Compte sans mot de passe, service `seclogon` arrêté | Définir un mot de passe, démarrer le service |
| Erreur 1326 : échec d'ouverture de session | Identifiants erronés | Vérifier compte et mot de passe |
| Le programme s'ouvre mais ne s'élève pas | UAC | Lancer ensuite le programme depuis cette console |

#### Précautions

`/savecred` conserve le mot de passe dans le gestionnaire d'informations d'identification : n'importe quelle personne utilisant la session peut ensuite lancer des programmes avec ces droits. À ne pas utiliser. `runas` ne permet pas de passer un mot de passe en argument.

#### Commandes associées

`Start-Process -Credential`, `sudo` (Windows 11 récent), `psexec` (Sysinternals, externe).

#### Référence

Microsoft Learn : « runas ».

---

### `query user`, `quser`, `qwinsta`, `qprocess`

#### Définition

Outils d'interrogation des sessions et des processus par session (hérités des services Bureau à distance).

| Commande | Rôle |
|---|---|
| `query user` ou `quser` | Utilisateurs connectés et leurs sessions |
| `query session` ou `qwinsta` | Sessions (console, RDP, services) |
| `query process` ou `qprocess` | Processus par session ou utilisateur |
| `reset session` ou `rwinsta` | Réinitialise une session |

#### Disponibilité

CMD et PowerShell. Externes. Présents sur les éditions Professionnel, Entreprise et Server ; absents de certaines éditions Famille. Consulter une session d'un autre utilisateur ou distante peut exiger les droits administrateur.

#### Syntaxe complète

```bat
query user [<utilisateur> | <nom_session> | <ID_session>] [/server:<serveur>]
qwinsta [<nom_session> | <ID_session>] [/server:<serveur>]
qprocess [<ID_processus> | <nom_processus> | *] [/id:<ID_session> | /server:<serveur>]
```

#### Exemples simples

```bat
quser
qwinsta
qprocess *
```

#### Exemples intermédiaires

```bat
query user /server:SRV01
qprocess /id:2
rwinsta 3
```

#### Exemples avancés

```bat
for /f "skip=1 tokens=1" %u in ('quser') do @echo Utilisateur connecté : %u
```

Une ligne commençant par `>` désigne votre session ; il faut la nettoyer dans les scripts.

#### Résultats attendus

Colonnes : utilisateur, session, ID, état (Actif, Déco), temps d'inactivité, heure d'ouverture de session.

#### Erreurs fréquentes

« Aucun utilisateur n'existe pour * » : aucune session interactive sur la machine ou le serveur.

#### Précautions

`rwinsta` ferme une session sans enregistrement : l'utilisateur perd ses données non enregistrées.

#### Commandes associées

`logoff`, `tsdiscon`, `Get-Process -IncludeUserName` (PowerShell).

#### Référence

Microsoft Learn : « query user », « query session », « query process ».

---

### Autres outils liés aux comptes

| Outil | Usage | Disponibilité |
|---|---|---|
| `lusrmgr.msc` | Console graphique des utilisateurs et groupes locaux | Professionnel et supérieur ; absente de Famille |
| `netplwiz`, `control userpasswords2` | Gestion des comptes et connexion automatique | Toutes éditions |
| `dsquery` | Requêtes Active Directory en ligne de commande | Nécessite les outils RSAT (AD DS Tools) ou un contrôleur de domaine |
| `dsget`, `dsmod`, `dsadd` | Lire, modifier, créer des objets AD | Idem |
| `whoami /upn` | Nom principal d'utilisateur de domaine | Poste joint à un domaine |
| `logonui`, `tsdiscon`, `shutdown /l` | Fermeture et déconnexion de session | Selon édition |
| `PowerShell` | `Get-LocalUser`, `New-LocalUser`, `Add-LocalGroupMember` | Windows 10 et suivants |

---

### `icacls`

#### Définition

Affiche et modifie les listes de contrôle d'accès discrétionnaires (DACL) des fichiers et dossiers NTFS : permissions, héritage, propriétaire.

#### Disponibilité

CMD et PowerShell. Externe (`icacls.exe`), disponible depuis Windows Vista. Droits de modification de la DACL (propriétaire ou « Contrôle total » ou « Modifier les autorisations ») ; droits administrateur souvent nécessaires.

#### Syntaxe complète

```bat
icacls <nom> [/grant[:r] <SID>:<perm>[...]] [/deny <SID>:<perm>[...]] [/remove[:g|:d] <SID>[...]] [/inheritance:{e|d|r}] [/reset] [/setowner <SID>] [/save <fichier_acl> [/t] [/c] [/l] [/q]] [/restore <fichier_acl> [/c] [/l] [/q]] [/findsid <SID> [/t] [/c] [/l] [/q]] [/verify [/t] [/c] [/l] [/q]] [/t] [/c] [/l] [/q]
```

#### Droits simples

| Code | Signification |
|---|---|
| `F` | Contrôle total |
| `M` | Modification |
| `RX` | Lecture et exécution |
| `R` | Lecture seule |
| `W` | Écriture seule |
| `D` | Suppression |

#### Droits d'héritage (placés avant le droit)

| Code | Signification |
|---|---|
| `(OI)` | Hérité par les fichiers de ce dossier |
| `(CI)` | Hérité par les sous-dossiers |
| `(IO)` | S'applique seulement aux enfants, pas au dossier lui-même |
| `(NP)` | Pas de propagation aux niveaux inférieurs |
| `(I)` | Droit hérité (affichage) |

#### Autres options

| Option | Effet |
|---|---|
| `/grant` | Ajoute les droits (conserve les droits existants) |
| `/grant:r` | Remplace les droits existants de cet utilisateur |
| `/deny` | Refuse (prioritaire sur l'autorisation) |
| `/remove` | Supprime les entrées de cet utilisateur |
| `/inheritance:e` | Active l'héritage |
| `/inheritance:d` | Désactive l'héritage en copiant les entrées héritées |
| `/inheritance:r` | Désactive l'héritage en supprimant les entrées héritées |
| `/reset` | Rétablit les ACL par défaut (hérités du parent) |
| `/t` | Récursif |
| `/c` | Continue malgré les erreurs |
| `/q` | Silencieux |
| `/setowner` | Change le propriétaire |
| `/save`, `/restore` | Sauvegarde et restaure les ACL |

Un nom d'utilisateur peut être indiqué sous la forme `utilisateur`, `DOMAINE\utilisateur` ou un SID précédé de `*` (par exemple `*S-1-5-32-544` pour les Administrateurs), ce qui évite les problèmes de langue.

#### Exemples simples

```bat
icacls "C:\Partage"
icacls "C:\Partage" /grant alice:(R)
icacls "C:\Partage" /remove alice
```

#### Exemples intermédiaires

```bat
icacls "C:\Partage" /grant Comptabilite:(OI)(CI)M
icacls "C:\Partage" /grant:r "Utilisateurs":(OI)(CI)RX
icacls "C:\Partage" /deny stagiaire:(OI)(CI)W
```

#### Exemples avancés

```bat
icacls "D:\Projet" /inheritance:r /grant:r "*S-1-5-32-544":(OI)(CI)F /grant:r "*S-1-5-18":(OI)(CI)F /grant:r Equipe:(OI)(CI)M
icacls "D:\Projet" /save acl_projet.txt /t /c
icacls "D:" /restore acl_projet.txt
icacls "D:\Projet" /reset /t /c
```

La troisième ligne de la première commande rend le dossier accessible à Administrateurs (`S-1-5-32-544`), à SYSTEM (`S-1-5-18`) et au groupe `Equipe`, après avoir retiré les droits hérités.

#### Résultats attendus

Pour un affichage : une ligne par entrée, par exemple `BUILTIN\Administrateurs:(OI)(CI)(F)`. Après une modification : `1 fichiers traités correctement ; 0 fichiers non traités`.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Accès refusé | Pas de droit de modifier la DACL | `takeown`, puis `icacls` en administrateur |
| « Aucun mappage entre les noms de compte et les ID de sécurité » | Compte inexistant ou nom localisé | Vérifier le nom ou utiliser un SID |
| Permission non appliquée aux sous-dossiers | `(OI)(CI)` absent | Ajouter les indicateurs d'héritage |
| Utilisateur toujours bloqué | `/deny` prioritaire | Retirer le refus avec `/remove:d` |

#### Précautions

Retirer l'accès à SYSTEM ou aux Administrateurs d'un dossier système peut empêcher Windows de fonctionner. Ne modifiez jamais les ACL de `C:\Windows` ou de `C:\Program Files`. Faites toujours `icacls ... /save` avant une modification récursive. `/reset /t` sur un dossier de données écrase les permissions personnalisées.

#### Commandes associées

`takeown`, `cacls`, `Get-Acl`, `Set-Acl`, `attrib`.

#### Référence

Microsoft Learn : « icacls ».

---

### `cacls`

#### Définition

Ancienne commande de modification des ACL, remplacée par `icacls`.

#### Disponibilité et état

CMD. Externe (`cacls.exe`). Obsolète : Microsoft recommande `icacls`. Elle subsiste pour compatibilité et peut disparaître.

#### Syntaxe historique

```bat
cacls <fichier> [/t] [/m] [/l] [/s[:<sddl>]] [/e] [/c] [/g <utilisateur>:<perm>] [/r <utilisateur>] [/p <utilisateur>:<perm>] [/d <utilisateur>]
```

Les permissions de `cacls` : `n` aucune, `r` lecture, `w` écriture, `c` modification, `f` contrôle total.

#### Exemple et équivalent

```bat
cacls fichier.txt /e /g alice:r
icacls fichier.txt /grant alice:(R)
```

Sans `/e`, `cacls` remplace entièrement l'ACL au lieu de la modifier : une source fréquente de perte de droits.

#### Référence

Microsoft Learn : « cacls ».

---

### `takeown`

#### Définition

Prend possession d'un fichier ou d'un dossier : l'utilisateur ou le groupe Administrateurs devient propriétaire.

#### Disponibilité

CMD et PowerShell. Externe (`takeown.exe`). Droits administrateur.

#### Syntaxe complète

```bat
takeown /f <nom_fichier> [/s <ordinateur> [/u <utilisateur> [/p <mot de passe>]]] [/a] [/r [/d {Y | N}]] [/skipsl]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/f <nom>` | Fichier ou dossier (jokers possibles) |
| `/a` | Donne la propriété au groupe Administrateurs plutôt qu'à l'utilisateur courant |
| `/r` | Récursif |
| `/d {Y\|N}` | Réponse par défaut quand l'accès au répertoire est refusé (`Y` prend possession) |
| `/skipsl` | Ne suit pas les liens symboliques |

#### Exemples simples

```bat
takeown /f "D:\Ancien\fichier.txt"
takeown /f "D:\Ancien" /r /d o
takeown /f "D:\Ancien" /a /r /d o
```

La lettre de réponse `/d` dépend de la langue (`o` pour oui en français, `y` en anglais).

#### Exemples avancés

```bat
takeown /f "D:\Ancien" /r /d o
icacls "D:\Ancien" /grant "%USERNAME%":(OI)(CI)F /t /c
```

Cette séquence est celle qu'on utilise pour récupérer un dossier hérité d'un ancien disque ou d'une ancienne installation.

#### Résultats attendus

`RÉUSSITE : le fichier (ou le dossier) "..." appartient maintenant à l'utilisateur "PC01\alice".`

#### Erreurs fréquentes

Accès refusé : console non élevée.

#### Précautions

Prendre possession ne donne pas de permissions : il faut ensuite accorder des droits avec `icacls`. Ne pas utiliser `takeown /r` sur `C:\Windows` ou `C:\Program Files` : cela détruit les protections de fichiers système (`TrustedInstaller`) et peut empêcher les mises à jour.

#### Commandes associées

`icacls`, `Get-Acl`, `Set-Acl`.

#### Référence

Microsoft Learn : « takeown ».

## CMD : gestion des processus, des services et des tâches planifiées

### Objectifs d'apprentissage

- Lister, filtrer et arrêter des processus.
- Comprendre PID, processus parent et processus enfants.
- Interroger, démarrer, arrêter et configurer des services.
- Créer et gérer des tâches planifiées.

### Notions de base

| Notion | Explication |
|---|---|
| Processus | Instance d'un programme en cours d'exécution ; possède un PID |
| PID | Identifiant numérique unique d'un processus (réutilisé après la fin) |
| Processus enfant | Processus lancé par un autre (processus parent) |
| Service | Programme géré par le Gestionnaire de contrôle des services, souvent sans interface, démarrable au boot |
| Type de démarrage | Automatique, Automatique (début différé), Manuel, Désactivé |
| État d'un service | Running, Stopped, Start_Pending, Stop_Pending, Paused |
| Dépendance | Un service peut exiger le démarrage préalable d'un autre |
| Compte de service | `LocalSystem`, `LocalService`, `NetworkService` ou un compte dédié |
| Tâche planifiée | Action exécutée par le Planificateur de tâches selon un déclencheur |
| Arrière-plan | Processus sans fenêtre (services, tâches) |

---

### `tasklist`

#### Définition

Affiche la liste des processus en cours d'exécution, locaux ou distants.

#### Disponibilité

CMD et PowerShell. Externe (`tasklist.exe`). Aucun privilège pour la liste ; certaines informations (nom d'utilisateur des processus d'autres sessions) exigent des droits élevés.

#### Syntaxe complète

```bat
tasklist [/s <ordinateur> [/u <domaine>\<utilisateur> [/p <mot de passe>]]] [{/m [<module>] | /svc | /v}] [/fi <filtre>] [/fo {TABLE | LIST | CSV}] [/nh] [/apps]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/v` | Mode détaillé (état, utilisateur, temps CPU, titre de fenêtre) |
| `/svc` | Services hébergés par chaque processus |
| `/m [<module>]` | Processus qui ont chargé un module (DLL) donné |
| `/apps` | Applications du Microsoft Store et leurs processus |
| `/fi <filtre>` | Filtre |
| `/fo <format>` | `TABLE`, `LIST`, `CSV` |
| `/nh` | Sans en-tête |
| `/s`, `/u`, `/p` | Ordinateur distant et identifiants |

#### Filtres

| Champ | Opérateurs | Exemples |
|---|---|---|
| `IMAGENAME` | `eq`, `ne` | `imagename eq chrome.exe` |
| `PID` | `eq`, `ne`, `gt`, `lt`, `ge`, `le` | `pid gt 1000` |
| `STATUS` | `eq`, `ne` | `status eq not responding` |
| `SESSION` | `eq`, `ne`, `gt`, `lt`, `ge`, `le` | `session eq 1` |
| `MEMUSAGE` | `eq`, `ne`, `gt`, `lt`, `ge`, `le` | `memusage gt 500000` (en Ko) |
| `CPUTIME` | `eq`, `ne`, `gt`, `lt`, `ge`, `le` | `cputime gt 00:10:00` |
| `USERNAME` | `eq`, `ne` | `username eq PC01\alice` |
| `SERVICES` | `eq`, `ne` | `services eq wuauserv` |
| `WINDOWTITLE` | `eq`, `ne` | `windowtitle eq *Bloc-notes*` |
| `MODULES` | `eq`, `ne` | `modules eq ntdll.dll` |

Les filtres `status`, `username`, `services` et `windowtitle` ne fonctionnent pas avec un ordinateur distant.

#### Exemples simples

```bat
tasklist
tasklist /v
tasklist /svc
```

#### Exemples intermédiaires

```bat
tasklist /fi "imagename eq chrome.exe"
tasklist /fi "memusage gt 500000"
tasklist /fi "status eq not responding"
```

#### Exemples avancés

```bat
tasklist /fo csv /nh > processus.csv
tasklist /m ntdll.dll /fi "imagename eq svchost.exe"
tasklist /fi "services eq wuauserv" /svc
for /f "tokens=2 delims=," %p in ('tasklist /fi "imagename eq notepad.exe" /fo csv /nh') do @echo PID : %~p
```

#### Résultats attendus

Colonnes : nom de l'image, PID, nom de la session, numéro de session, utilisation mémoire. Quand le filtre ne trouve rien : `INFORMATION : aucune tâche en service ne correspond aux critères spécifiés.`

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Filtre non reconnu | Guillemets absents | Entourer le filtre de guillemets |
| Accès refusé sur un poste distant | Droits | Compte administrateur, pare-feu |
| Colonne utilisateur vide | Manque de droits | Console administrateur |

#### Précautions

La colonne « Utilisation mémoire » indique la mémoire de travail (working set) en Ko, qui n'est pas la mémoire totale consommée.

#### Commandes associées

`taskkill`, `Get-Process`, `qprocess`, Gestionnaire des tâches (`taskmgr`).

#### Référence

Microsoft Learn : « tasklist ».

---

### `taskkill`

#### Définition

Termine un ou plusieurs processus, par PID, par nom d'image ou par filtre.

#### Disponibilité

CMD et PowerShell. Externe (`taskkill.exe`). Droits administrateur pour terminer les processus d'autres utilisateurs ou les processus protégés.

#### Syntaxe complète

```bat
taskkill [/s <ordinateur> [/u <domaine>\<utilisateur> [/p <mot de passe>]]] {[/fi <filtre>] [/pid <ID> | /im <nom_image>]} [/t] [/f]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/pid <ID>` | Cible un PID |
| `/im <nom>` | Cible un nom d'image (jokers `*` possibles) |
| `/fi <filtre>` | Filtre (mêmes champs que `tasklist`) |
| `/t` | Arbre : termine aussi les processus enfants |
| `/f` | Force l'arrêt |

Sans `/f`, `taskkill` demande poliment au processus de se fermer, ce qui permet l'enregistrement des données.

#### Exemples simples

```bat
taskkill /im notepad.exe
taskkill /pid 4120
taskkill /im notepad.exe /f
```

#### Exemples intermédiaires

```bat
taskkill /im chrome.exe /t /f
taskkill /fi "status eq not responding" /f
taskkill /fi "username eq PC01\stagiaire" /im winword.exe /f
```

#### Exemples avancés

```bat
taskkill /f /fi "imagename eq node.exe" /fi "memusage gt 500000"
for /f "tokens=2 delims=," %p in ('tasklist /fi "imagename eq java.exe" /fo csv /nh') do @taskkill /pid %~p /f
```

#### Résultats attendus

`RÉUSSITE : le signal d'arrêt a été envoyé au processus "notepad.exe" de PID 4120.`

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « ERREUR : le processus "..." est introuvable » | Mauvais nom ou PID | `tasklist` pour vérifier |
| Accès refusé | Processus protégé ou droits | Console administrateur ; certains processus système ne peuvent pas être arrêtés |
| Le processus réapparaît | Redémarrage automatique par un service | Arrêter le service avec `sc stop` |
| Messages d'erreur dans un script | Processus déjà arrêté | Ajouter `2>nul` |

#### Précautions

`/f` provoque une perte de données non enregistrées. Ne terminez pas `winlogon.exe`, `csrss.exe`, `lsass.exe`, `services.exe` : l'arrêt provoque un plantage du système. Vérifiez toujours le nom exact : `taskkill /im explorer.exe /f` ferme la barre des tâches et le Bureau (relancez avec `start explorer`).

#### Commandes associées

`Stop-Process`, `tasklist`, `sc stop`.

#### Référence

Microsoft Learn : « taskkill ».

---

### `sc` (Service Control)

#### Définition

Communique avec le Gestionnaire de contrôle des services : interroge, démarre, arrête, configure, crée et supprime des services.

#### Disponibilité

CMD. Externe (`sc.exe`). Interroger un service : aucun privilège particulier ; démarrer, arrêter, configurer, créer ou supprimer : droits administrateur.

Dans PowerShell, `sc` est un alias de `Set-Content` : utiliser `sc.exe`.

#### Syntaxe complète

```bat
sc [\\<serveur>] <commande> [<nom_service>] [<options>]
```

#### Commandes principales

| Commande | Effet |
|---|---|
| `sc query [<nom>] [type= ...] [state= ...]` | État d'un service, ou liste des services |
| `sc queryex <nom>` | État détaillé, avec PID |
| `sc qc <nom>` | Configuration (type de démarrage, chemin, compte, dépendances) |
| `sc start <nom>` | Démarre |
| `sc stop <nom>` | Arrête |
| `sc pause <nom>`, `sc continue <nom>` | Suspend, reprend |
| `sc config <nom> start= <type>` | Type de démarrage : `auto`, `delayed-auto`, `demand`, `disabled`, `boot`, `system` |
| `sc config <nom> binPath= "<chemin>"` | Chemin du binaire |
| `sc config <nom> obj= <compte> password= <mdp>` | Compte d'exécution |
| `sc config <nom> depend= <services>` | Dépendances (séparées par `/`) |
| `sc description <nom> "<texte>"` | Description |
| `sc create <nom> binPath= "<chemin>" [start= ...] [DisplayName= "..."]` | Crée un service |
| `sc delete <nom>` | Supprime un service |
| `sc failure <nom> reset= <s> actions= <actions>` | Actions de récupération |
| `sc qfailure <nom>` | Affiche les actions de récupération |
| `sc sdshow <nom>` | Descripteur de sécurité (SDDL) |

Dans `sc`, chaque option est de la forme `clé= valeur` avec un espace après le signe égal et aucun avant. L'espace est obligatoire.

#### Exemples simples

```bat
sc query
sc query wuauserv
sc qc wuauserv
```

#### Exemples intermédiaires

```bat
sc start Spooler
sc stop Spooler
sc config Spooler start= demand
sc query state= all type= service
```

#### Exemples avancés

```bat
sc queryex wuauserv
sc config MonService start= delayed-auto
sc failure MonService reset= 86400 actions= restart/60000/restart/60000/""/0
sc create MonService binPath= "C:\Outils\monservice.exe" start= auto DisplayName= "Mon service"
sc description MonService "Service de test du cours"
sc delete MonService
```

#### Résultats attendus

Pour `sc query` :

```
SERVICE_NAME: Spooler
        TYPE               : 110  WIN32_OWN_PROCESS  (interactive)
        STATE              : 4  RUNNING
                                (STOPPABLE, NOT_PAUSABLE, ACCEPTS_SHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
```

Les valeurs `STATE` : 1 `STOPPED`, 2 `START_PENDING`, 3 `STOP_PENDING`, 4 `RUNNING`, 5 `CONTINUE_PENDING`, 6 `PAUSE_PENDING`, 7 `PAUSED`.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Erreur 5 : accès refusé | Droits | Console administrateur |
| Erreur 1060 : le service n'existe pas | Nom incorrect (nom court et non nom d'affichage) | `sc query state= all` ; utiliser le nom court |
| Erreur 1053 : le service n'a pas répondu à temps | Programme qui n'est pas un vrai service ou qui plante | Vérifier le binaire et le journal d'événements |
| Erreur 1056 : service déjà en cours | Déjà démarré | `sc query` |
| Erreur 1058 : service désactivé | `start= disabled` | `sc config ... start= demand` puis démarrer |
| Erreur 1072 : service marqué pour suppression | Un handle est ouvert | Fermer `services.msc` et le Gestionnaire des tâches, redémarrer |
| Erreur 1075 : dépendance supprimée | Dépendance manquante | Corriger avec `sc config ... depend=` |
| La syntaxe `start=auto` est refusée | Espace manquant après `=` | `start= auto` |

#### Précautions

Désactiver un service système (par exemple `WinDefend`, `EventLog`, `RpcSs`) peut rendre Windows instable ou non démarrable. Notez toujours la configuration d'origine avec `sc qc` avant de modifier. `sc delete` est définitif.

#### Commandes associées

`net start`, `net stop`, `Get-Service`, `Set-Service`, `services.msc`.

#### Référence

Microsoft Learn : « sc config », « sc query », « sc create ».

---

### `net start`, `net stop`, `net pause`, `net continue`

#### Définition

Démarrent, arrêtent, suspendent ou reprennent un service par son nom d'affichage ou son nom court.

#### Disponibilité

CMD et PowerShell. Externes (`net.exe`). Droits administrateur.

#### Syntaxe

```bat
net start [<service>]
net stop <service>
net pause <service>
net continue <service>
```

#### Exemples

```bat
net start
net start Spooler
net stop "Spouleur d'impression"
net stop wuauserv & net start wuauserv
```

`net start` sans argument liste les services démarrés. `net stop` arrête aussi les services dépendants après confirmation.

#### Différences avec `sc`

| Critère | `net start` / `net stop` | `sc` |
|---|---|---|
| Attente de la fin | Attend l'état final | Renvoie immédiatement l'état « pending » |
| Dépendances à l'arrêt | Arrête les dépendants après confirmation | Échoue si des dépendants existent |
| Configuration | Non | Oui (`config`, `create`, `delete`, `failure`) |
| Nom accepté | Nom court ou nom d'affichage | Nom court uniquement |

#### Erreurs fréquentes

Erreur 2185 : service non reconnu (nom incorrect) ; erreur 2182 : service déjà démarré ; erreur 2189 : service dépendant.

#### Commandes associées

`sc`, `Restart-Service`.

#### Référence

Microsoft Learn : « net start », « net stop ».

---

### `schtasks`

#### Définition

Crée, modifie, exécute, interrompt, supprime et affiche des tâches planifiées.

#### Disponibilité

CMD et PowerShell. Externe (`schtasks.exe`). Interroger ses propres tâches : aucun privilège ; créer des tâches exécutées avec privilèges élevés, en tant que SYSTEM ou pour un autre compte : droits administrateur.

#### Syntaxe complète

```bat
schtasks /create /tn <nom> /tr <commande> /sc <fréquence> [/mo <modificateur>] [/d <jours>] [/st <HH:mm>] [/sd <date>] [/ed <date>] [/ru <compte> [/rp <mdp>]] [/rl {limited | highest}] [/f] [/s <ordinateur>]
schtasks /query [/tn <nom>] [/fo {TABLE | LIST | CSV}] [/v] [/nh]
schtasks /run /tn <nom>
schtasks /end /tn <nom>
schtasks /change /tn <nom> [/tr <commande>] [/st <heure>] [/ru <compte>] [/rp <mdp>] [/enable | /disable]
schtasks /delete /tn <nom> [/f]
```

#### Fréquences (`/sc`)

`minute`, `hourly`, `daily`, `weekly`, `monthly`, `once`, `onstart`, `onlogon`, `onidle`, `onevent`.

#### Paramètres principaux

| Option | Effet |
|---|---|
| `/tn <nom>` | Nom de la tâche (peut inclure un dossier : `\Mes tâches\Sauvegarde`) |
| `/tr <commande>` | Commande à exécuter, entre guillemets si espaces |
| `/sc <fréquence>` | Fréquence |
| `/mo <n>` | Intervalle (tous les n minutes, jours, etc.) |
| `/d <jours>` | Jours de la semaine (`MON,TUE,...`) ou du mois |
| `/st <HH:mm>` | Heure de départ |
| `/ru <compte>` | Compte d'exécution (`SYSTEM` pour le compte système) |
| `/rl highest` | Droits les plus élevés |
| `/f` | Force (écrase une tâche existante, ne demande pas confirmation) |
| `/s`, `/u`, `/p` | Ordinateur distant et compte |

#### Exemples simples

```bat
schtasks /query
schtasks /query /tn "Sauvegarde" /v /fo list
schtasks /run /tn "Sauvegarde"
```

#### Exemples intermédiaires

```bat
schtasks /create /tn "Sauvegarde" /tr "C:\Scripts\sauvegarde.cmd" /sc daily /st 22:00
schtasks /create /tn "Nettoyage" /tr "cmd /c del /q /f %TEMP%\*" /sc weekly /d SUN /st 03:00
schtasks /create /tn "Ping" /tr "cmd /c ping -n 1 8.8.8.8 >> C:\Logs\ping.log" /sc minute /mo 15
```

#### Exemples avancés

```bat
schtasks /create /tn "Sauvegarde nuit" /tr "\"C:\Scripts\sauvegarde.cmd\"" /sc daily /st 02:00 /ru SYSTEM /rl highest /f
schtasks /create /tn "Au démarrage" /tr "C:\Scripts\init.cmd" /sc onstart /ru SYSTEM
schtasks /change /tn "Sauvegarde" /st 23:30
schtasks /change /tn "Sauvegarde" /disable
schtasks /delete /tn "Ping" /f
```

#### Résultats attendus

`RÉUSSITE : la tâche planifiée "Sauvegarde" a été créée.` L'affichage `/query` indique : nom, prochaine exécution, statut (Prêt, En cours, Désactivé), et avec `/v` le dernier résultat (0 = succès) et le compte d'exécution.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « ERREUR : accès refusé » | Droits insuffisants | Console administrateur |
| « ERREUR : syntaxe de l'argument /tr incorrecte » | Guillemets mal imbriqués | Utiliser `\"` à l'intérieur de `/tr` |
| Dernier résultat différent de 0 | Le script a échoué, ou le programme est introuvable (`0x1`, `0x2`) | Tester la commande manuellement avec le même compte |
| La tâche ne s'exécute pas quand l'utilisateur est déconnecté | Compte sans l'option « exécuter même si l'utilisateur n'est pas connecté » | Spécifier `/ru` et `/rp`, ou `/ru SYSTEM` |
| Le script s'exécute dans un mauvais dossier | Dossier de démarrage par défaut `C:\Windows\System32` | Utiliser des chemins absolus ou `cd /d "%~dp0"` |
| `pause` bloque la tâche | Entrée attendue | Retirer `pause` |

#### Précautions

Une tâche exécutée en `SYSTEM` avec `/rl highest` a des droits étendus : s'assurer que le script et son dossier ne sont modifiables que par des administrateurs, sinon un utilisateur peut y insérer du code qui s'exécutera avec ces droits. Ne pas laisser de mot de passe en clair dans un script (`/rp`).

#### Commandes associées

`Register-ScheduledTask`, `taskschd.msc`, `at` (supprimée), `timeout`.

#### Référence

Microsoft Learn : « schtasks », « schtasks create ».

---

### Outils graphiques associés

| Outil | Commande de lancement | Usage |
|---|---|---|
| Gestionnaire des tâches | `taskmgr` | Processus, performances, démarrage |
| Services | `services.msc` | Gestion graphique des services |
| Planificateur de tâches | `taskschd.msc` | Gestion graphique des tâches planifiées |
| Moniteur de ressources | `resmon` | CPU, mémoire, disque, réseau par processus |
| Moniteur de performances | `perfmon` | Compteurs de performances |
| Observateur d'événements | `eventvwr.msc` | Journaux |

# Réseau et stockage avec CMD

Cette catégorie traite de la configuration et du diagnostic du réseau, puis de la gestion des disques, des partitions et des volumes. Les équivalents PowerShell (`Test-NetConnection`, `Get-NetIPAddress`, `Get-Disk`, etc.) seront détaillés dans les chapitres PowerShell.

## CMD : le réseau

### Objectifs d'apprentissage

- Comprendre les notions de base : IPv4, IPv6, MAC, DNS, DHCP, passerelle, masque, ports, TCP et UDP.
- Lire et modifier la configuration réseau d'une machine.
- Diagnostiquer une panne de connectivité par étapes.
- Inspecter les connexions et les ports ouverts.
- Gérer partages, lecteurs réseau et pare-feu en ligne de commande.

### Notions de base

| Notion | Explication |
|---|---|
| Adresse IPv4 | 32 bits, notée en quatre nombres (`192.168.1.20`) |
| Adresse IPv6 | 128 bits, notée en hexadécimal (`2001:db8::1`) ; `fe80::/10` = adresses locales de lien |
| Masque de sous-réseau | Sépare la partie réseau et la partie machine (`255.255.255.0` = `/24`) |
| Passerelle par défaut | Routeur utilisé pour atteindre les réseaux extérieurs |
| Adresse MAC | Identifiant matériel de 48 bits d'une carte réseau (`00-1A-2B-3C-4D-5E`) |
| DHCP | Attribution automatique de l'adresse, du masque, de la passerelle et du DNS |
| APIPA | Adresse `169.254.x.x` attribuée automatiquement quand aucun serveur DHCP ne répond |
| DNS | Traduit un nom (`exemple.org`) en adresse IP |
| Port | Numéro (0 à 65535) identifiant un service sur une machine ; ports bien connus : 22 SSH, 53 DNS, 80 HTTP, 443 HTTPS, 445 SMB, 3389 Bureau à distance |
| TCP | Protocole orienté connexion, fiable |
| UDP | Protocole sans connexion, rapide, sans garantie |
| ICMP | Protocole de diagnostic utilisé par `ping` et `tracert` |
| Routage | Choix du chemin des paquets d'après la table de routage |
| Proxy | Intermédiaire pour les accès web |
| Pare-feu | Filtre les connexions entrantes et sortantes |
| SMB | Protocole de partage de fichiers Windows (port 445) |
| VPN | Tunnel chiffré vers un autre réseau |

### Méthode de diagnostic en couches

Un diagnostic efficace suit un ordre précis, de la machine vers Internet :

| Étape | Test | Commande |
|---|---|---|
| 1. Pile TCP/IP locale | La carte répond-elle ? | `ping 127.0.0.1` |
| 2. Configuration IP | Adresse, masque, passerelle, DNS valides ? | `ipconfig /all` |
| 3. Réseau local | La passerelle répond-elle ? | `ping <passerelle>` |
| 4. Accès extérieur par IP | Internet est-il joignable ? | `ping 8.8.8.8` |
| 5. Résolution DNS | Les noms sont-ils résolus ? | `nslookup exemple.org` |
| 6. Accès par nom | Le site répond-il ? | `ping exemple.org`, `curl -I https://exemple.org` |
| 7. Chemin | Où le trafic s'arrête-t-il ? | `tracert`, `pathping` |
| 8. Services et ports | Le service écoute-t-il ? | `netstat -ano`, `Test-NetConnection` |

Si l'étape 4 réussit et l'étape 6 échoue, le problème vient du DNS. Si l'étape 3 échoue, le problème est local (câble, Wi-Fi, passerelle).

---

### `ipconfig`

#### Définition

Affiche et gère la configuration IP des cartes réseau, le cache DNS et le bail DHCP.

#### Disponibilité

CMD et PowerShell. Externe (`ipconfig.exe`). Affichage : aucun privilège ; `/release`, `/renew`, `/flushdns` : généralement droits administrateur pour `/release` et `/renew`.

#### Syntaxe complète

```bat
ipconfig [/allcompartments] [/? | /all | /renew [<carte>] | /release [<carte>] | /renew6 [<carte>] | /release6 [<carte>] | /flushdns | /displaydns | /registerdns | /showclassid <carte> | /setclassid <carte> [<id>]]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| (aucune) | Adresse IP, masque, passerelle de chaque carte |
| `/all` | Détails complets : nom d'hôte, MAC, DHCP, serveurs DNS, bail |
| `/release [<carte>]` | Libère l'adresse IPv4 obtenue par DHCP |
| `/renew [<carte>]` | Renouvelle le bail DHCP |
| `/release6`, `/renew6` | Équivalents IPv6 |
| `/flushdns` | Vide le cache de résolution DNS |
| `/displaydns` | Affiche le cache DNS |
| `/registerdns` | Réenregistre les noms DNS et renouvelle les baux |
| `/allcompartments` | Affiche tous les compartiments réseau |

Le nom de carte accepte des jokers : `ipconfig /renew "Wi-Fi*"`.

#### Exemples simples

```bat
ipconfig
ipconfig /all
ipconfig /flushdns
```

#### Exemples intermédiaires

```bat
ipconfig /release
ipconfig /renew
ipconfig /all | findstr /i "IPv4 Passerelle DNS DHCP"
ipconfig /displaydns | more
```

#### Exemples avancés

```bat
ipconfig /release "Wi-Fi" & ipconfig /renew "Wi-Fi"
ipconfig /all > "%USERPROFILE%\Desktop\config_ip_%COMPUTERNAME%.txt"
for /f "tokens=2 delims=:" %a in ('ipconfig ^| findstr /c:"IPv4"') do @echo Adresse :%a
```

#### Résultats attendus

Pour chaque carte : suffixe DNS propre à la connexion, adresse IPv6 de liaison locale, adresse IPv4, masque, passerelle. Avec `/all`, ajouter : description, adresse physique, DHCP activé, serveur DHCP, dates du bail, serveurs DNS.

#### Interprétation

| Constat | Signification probable |
|---|---|
| Adresse `169.254.x.x` | Aucun serveur DHCP n'a répondu (APIPA) |
| Adresse `0.0.0.0` ou « Média déconnecté » | Câble débranché, Wi-Fi non connecté |
| Pas de passerelle | Pas d'accès hors du réseau local |
| DNS vide ou inattendu | Résolution de noms impossible ou détournée |
| `DHCP activé : Non` | Configuration statique |

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Une opération a été tentée sur autre chose qu'un socket » ou erreur de libération | Carte déconnectée | Vérifier la connexion, relancer |
| `/release` coupe l'accès | Comportement normal | `/renew` ensuite |
| Droits insuffisants | Console non élevée | Console administrateur |

#### Précautions

`/release` supprime l'adresse : à ne jamais lancer sur une session distante (SSH, Bureau à distance) qui passe par cette carte, vous perdriez la connexion.

#### Commandes associées

`Get-NetIPAddress`, `Get-NetAdapter`, `netsh interface ip show config`, `getmac`.

#### Référence

Microsoft Learn : « ipconfig ».

---

### `ping`

#### Définition

Vérifie qu'une machine répond, en envoyant des paquets ICMP « echo request » et en mesurant le temps de réponse.

#### Disponibilité

CMD et PowerShell. Externe (`ping.exe`). Aucun privilège.

#### Syntaxe complète

```bat
ping [-t] [-a] [-n <nombre>] [-l <taille>] [-f] [-i <TTL>] [-v <TOS>] [-r <nombre>] [-w <délai>] [-4] [-6] [-S <adresse_source>] <destination>
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `-t` | Envoie en continu jusqu'à `Ctrl + C` (`Ctrl + Pause` affiche les statistiques) |
| `-n <n>` | Nombre de requêtes (4 par défaut) |
| `-l <taille>` | Taille des données en octets (32 par défaut) |
| `-f` | Interdit la fragmentation (IPv4) |
| `-i <TTL>` | Durée de vie du paquet |
| `-w <ms>` | Délai d'attente par réponse (4000 ms par défaut) |
| `-a` | Résout l'adresse en nom d'hôte |
| `-4`, `-6` | Force IPv4 ou IPv6 |
| `-S <adr>` | Adresse source |
| `-r <n>` | Enregistre l'itinéraire (IPv4, jusqu'à 9 sauts) |

#### Exemples simples

```bat
ping 127.0.0.1
ping 8.8.8.8
ping exemple.org
```

#### Exemples intermédiaires

```bat
ping -n 10 192.168.1.1
ping -t 8.8.8.8
ping -a 192.168.1.10
```

#### Exemples avancés

```bat
ping -f -l 1472 8.8.8.8
ping -n 1 -w 1000 192.168.1.50 | find "TTL=" >nul && echo Machine active || echo Pas de réponse
ping -n 20 8.8.8.8 | find "Moyenne"
```

Le test `-f -l 1472` détermine la MTU : 1472 octets de données + 28 octets d'en-têtes = 1500. Si « Le paquet doit être fragmenté » apparaît, diminuer la taille jusqu'à ce que le test passe.

#### Résultats attendus

```
Réponse de 8.8.8.8 : octets=32 temps=14 ms TTL=117
```

Les statistiques finales indiquent paquets envoyés, reçus, perdus et temps minimum, maximum, moyen.

#### Interprétation

| Message | Signification |
|---|---|
| `Délai d'attente de la demande dépassé` | Pas de réponse : machine éteinte, pare-feu qui bloque l'ICMP, ou route absente |
| `Impossible de joindre l'hôte de destination` | Aucune route ou hôte injoignable depuis un routeur |
| `La requête Ping n'a pas pu trouver l'hôte` | Échec de la résolution DNS |
| `Échec général` | Problème de carte ou de pile réseau |
| TTL proche de 128 | Souvent un système Windows ; proche de 64, Linux ou équipement ; la valeur diminue à chaque routeur traversé |
| Temps variables ou paquets perdus | Congestion, Wi-Fi faible |

#### Erreurs fréquentes

Une absence de réponse ne prouve pas qu'une machine est éteinte : le pare-feu Windows bloque l'ICMP entrant par défaut sur les profils public et privé. Le code de retour de `ping` n'est pas fiable pour tester la réussite (une réponse « hôte injoignable » provenant d'un routeur peut renvoyer 0) : analyser la sortie avec `find "TTL="`.

#### Précautions

N'envoyez pas de `ping` de grande taille ou en rafale vers des machines qui ne vous appartiennent pas.

#### Commandes associées

`tracert`, `pathping`, `Test-NetConnection`, `Test-Connection`.

#### Référence

Microsoft Learn : « ping ».

---

### `tracert` et `pathping`

#### Définition

`tracert` affiche le chemin (les routeurs traversés) vers une destination et le temps d'aller-retour de chaque saut. `pathping` combine `ping` et `tracert` et calcule les pertes de paquets saut par saut.

#### Disponibilité

CMD et PowerShell. Externes (`tracert.exe`, `pathping.exe`). Aucun privilège. Le `traceroute` de Linux correspond à `tracert`.

#### Syntaxe complète

```bat
tracert [-d] [-h <sauts_max>] [-j <liste_hôtes>] [-w <délai>] [-R] [-S <adresse_source>] [-4 | -6] <destination>
pathping [-g <liste_hôtes>] [-h <sauts_max>] [-i <adresse>] [-n] [-p <période>] [-q <nombre_requêtes>] [-w <délai>] [-4] [-6] <destination>
```

#### Paramètres et options

| Option | `tracert` | `pathping` |
|---|---|---|
| `-d` | Pas de résolution de noms (plus rapide) | |
| `-n` | | Pas de résolution de noms |
| `-h <n>` | Nombre maximal de sauts (30 par défaut) | Idem |
| `-w <ms>` | Délai par réponse | Idem |
| `-q <n>` | | Requêtes par saut (100 par défaut) |
| `-p <ms>` | | Période entre les requêtes (250 ms par défaut) |
| `-4`, `-6` | Force IPv4 ou IPv6 | Idem |

#### Exemples simples

```bat
tracert exemple.org
tracert -d 8.8.8.8
tracert -h 15 exemple.org
```

#### Exemples intermédiaires

```bat
tracert -d -w 500 exemple.org > chemin.txt
pathping -n -q 20 exemple.org
```

#### Exemples avancés

```bat
tracert -d 8.8.8.8 | find /c "ms"
pathping -n -h 15 -q 50 -p 100 exemple.org > pathping.txt
```

#### Résultats attendus

`tracert` : une ligne par saut avec trois temps et l'adresse du routeur. `* * * Délai d'attente de la demande dépassé` signifie que ce routeur ne répond pas aux demandes de diagnostic ; ce n'est pas forcément une panne si les sauts suivants répondent.

`pathping` : après la phase de calcul du chemin (une minute environ pour 25 sauts), un tableau de pertes par saut. Une perte qui apparaît à un saut et disparaît aux suivants est souvent due à une limitation de débit d'ICMP sur ce routeur ; une perte qui se répète jusqu'à la destination révèle un vrai problème.

#### Erreurs fréquentes

Interrompu par `* * *` en fin de parcours : pare-feu qui bloque les réponses ; essayer `-h` plus grand, ou utiliser `Test-NetConnection -TraceRoute`.

#### Précautions

`pathping` est long (plusieurs minutes) : réduire `-q`.

#### Commandes associées

`ping`, `Test-NetConnection -TraceRoute`, `mtr` (externe).

#### Référence

Microsoft Learn : « tracert », « pathping ».

---

### `nslookup`

#### Définition

Interroge les serveurs DNS pour obtenir des enregistrements (adresse, messagerie, serveurs de noms, texte).

#### Disponibilité

CMD et PowerShell. Externe (`nslookup.exe`). Aucun privilège. Microsoft indique que `nslookup` est conservé pour compatibilité ; PowerShell propose `Resolve-DnsName`.

#### Syntaxe complète

```bat
nslookup [-<option>] [<nom> | -] [<serveur>]
```

Mode interactif : `nslookup` sans argument, puis les commandes `server`, `set type=`, `set debug`, `ls`, `exit`.

#### Types d'enregistrements courants

| Type | Contenu |
|---|---|
| `A` | Adresse IPv4 |
| `AAAA` | Adresse IPv6 |
| `CNAME` | Alias |
| `MX` | Serveur de messagerie |
| `NS` | Serveur de noms de la zone |
| `TXT` | Texte (SPF, vérifications) |
| `SOA` | Début d'autorité de la zone |
| `PTR` | Résolution inverse |
| `SRV` | Localisation de services (domaines Active Directory) |
| `ANY` | Tous (souvent refusé) |

#### Exemples simples

```bat
nslookup exemple.org
nslookup 8.8.8.8
nslookup exemple.org 1.1.1.1
```

#### Exemples intermédiaires

```bat
nslookup -type=MX exemple.org
nslookup -type=NS exemple.org
nslookup -type=TXT exemple.org 8.8.8.8
```

#### Exemples avancés

```bat
nslookup -debug exemple.org
nslookup -type=SRV _ldap._tcp.dc._msdcs.domaine.local
```

Mode interactif :

```
nslookup
> server 1.1.1.1
> set type=A
> exemple.org
> exit
```

#### Résultats attendus

```
Serveur :   dns.exemple.local
Address:    192.168.1.1

Réponse ne faisant pas autorité :
Nom :    exemple.org
Address:  93.184.216.34
```

« Réponse ne faisant pas autorité » indique une réponse issue du cache d'un serveur, ce qui est normal.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| `Non-existent domain` / `NXDOMAIN` | Nom inexistant | Vérifier l'orthographe |
| `DNS request timed out` | Serveur DNS injoignable | Tester un autre serveur (`nslookup nom 1.1.1.1`) |
| `Can't find server name for address` | Pas de résolution inverse pour le DNS | Sans gravité |
| Réponse différente selon le serveur | Cache ou détournement DNS | Comparer plusieurs serveurs |

#### Précautions

Les résultats dépendent du serveur interrogé : comparez le DNS de l'entreprise et un DNS public pour isoler un problème de résolution interne.

#### Commandes associées

`Resolve-DnsName`, `ipconfig /displaydns`, `ipconfig /flushdns`.

#### Référence

Microsoft Learn : « nslookup ».

---

### `netstat`

#### Définition

Affiche les connexions réseau actives, les ports en écoute, les statistiques par protocole et la table de routage.

#### Disponibilité

CMD et PowerShell. Externe (`netstat.exe`). `-b` et `-o` pour les noms de processus exigent les droits administrateur pour `-b`. PowerShell propose `Get-NetTCPConnection`.

#### Syntaxe complète

```bat
netstat [-a] [-b] [-e] [-f] [-n] [-o] [-p <protocole>] [-q] [-r] [-s] [-t] [-x] [-y] [<intervalle>]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `-a` | Toutes les connexions et les ports en écoute |
| `-n` | Adresses et ports en numérique |
| `-o` | Affiche le PID du processus propriétaire |
| `-b` | Affiche le programme (exige les droits administrateur ; lent) |
| `-p <proto>` | Filtre : `TCP`, `UDP`, `TCPv6`, `UDPv6` |
| `-e` | Statistiques Ethernet |
| `-s` | Statistiques par protocole |
| `-r` | Table de routage (équivaut à `route print`) |
| `-q` | Ports liés mais non en écoute (avec `-a -n -o`) |
| `<intervalle>` | Répète toutes les n secondes |

#### États TCP courants

| État | Signification |
|---|---|
| `LISTENING` | Le port attend des connexions |
| `ESTABLISHED` | Connexion active |
| `TIME_WAIT` | Fermeture récente, attente de sécurité |
| `CLOSE_WAIT` | L'autre extrémité a fermé, le programme local n'a pas encore fermé |
| `SYN_SENT` | Tentative de connexion sortante |
| `SYN_RECEIVED` | Connexion entrante en cours d'établissement |

#### Exemples simples

```bat
netstat
netstat -a
netstat -an
```

#### Exemples intermédiaires

```bat
netstat -ano
netstat -ano | find "LISTENING"
netstat -ano | find ":443"
netstat -p tcp -n
```

#### Exemples avancés

```bat
netstat -ano | findstr ":3389"
netstat -ab > connexions_avec_programmes.txt
netstat -ano 5
for /f "tokens=5" %p in ('netstat -ano ^| findstr ":8080" ^| findstr "LISTENING"') do @tasklist /fi "pid eq %p"
```

La dernière commande trouve quel programme écoute sur le port 8080, en croisant le PID obtenu avec `tasklist`.

#### Résultats attendus

Colonnes : protocole, adresse locale, adresse distante, état, PID. `0.0.0.0:445` signifie : écoute sur toutes les interfaces IPv4 ; `127.0.0.1:5432` : écoute locale seulement ; `[::]:80` : toutes les interfaces IPv6.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « La demande nécessite une élévation » avec `-b` | Console non élevée | Console administrateur |
| Sortie très lente sans `-n` | Résolution des noms | Ajouter `-n` |
| Un port « occupé » inconnu | Processus qui l'utilise | `-ano` puis `tasklist /fi "pid eq <PID>"` |

#### Précautions

Une connexion `ESTABLISHED` vers une adresse inconnue n'est pas forcément malveillante ; identifier le processus (`-b` ou le PID) avant toute conclusion.

#### Commandes associées

`Get-NetTCPConnection`, `Get-NetUDPEndpoint`, `Test-NetConnection`, `tasklist`.

#### Référence

Microsoft Learn : « netstat ».

---

### `arp`

#### Définition

Affiche et modifie la table ARP, qui associe adresses IPv4 et adresses MAC du réseau local.

#### Disponibilité

CMD et PowerShell. Externe (`arp.exe`). Modification : droits administrateur.

#### Syntaxe complète

```bat
arp -a [<adresse_IP>] [-N <adresse_interface>] [-v]
arp -s <adresse_IP> <adresse_MAC> [<adresse_interface>]
arp -d [<adresse_IP> | *]
```

#### Exemples

```bat
arp -a
arp -a 192.168.1.1
arp -s 192.168.1.50 00-1A-2B-3C-4D-5E
arp -d *
```

`arp -a` n'affiche que les machines contactées récemment ; pour remplir la table, faire d'abord un `ping` sur le réseau.

#### Résultats attendus

Colonnes : adresse Internet, adresse physique, type (`dynamique` ou `statique`).

#### Interprétation

Deux adresses IP avec la même MAC peuvent indiquer un routeur qui fait du proxy ARP ou une anomalie à étudier. Une adresse IP associée à des MAC différentes à des moments différents peut révéler un conflit d'adresse.

#### Précautions

Une entrée statique (`-s`) disparaît au redémarrage mais peut perturber le réseau si elle est erronée.

#### Commandes associées

`getmac`, `Get-NetNeighbor`, `nbtstat`.

#### Référence

Microsoft Learn : « arp ».

---

### `route`

#### Définition

Affiche et modifie la table de routage IP locale.

#### Disponibilité

CMD et PowerShell. Externe (`route.exe`). Modification : droits administrateur.

#### Syntaxe complète

```bat
route [-f] [-p] [-4 | -6] <commande> [<destination>] [mask <masque>] [<passerelle>] [metric <métrique>] [if <interface>]
```

Commandes : `print`, `add`, `delete`, `change`.

#### Paramètres et options

| Option | Effet |
|---|---|
| `print` | Affiche la table (`route print -4`, `route print -6`) |
| `add` | Ajoute une route |
| `delete` | Supprime une route |
| `change` | Modifie une route existante |
| `-p` | Route persistante (conservée au redémarrage) |
| `-f` | Vide la table des passerelles (dangereux) |
| `metric` | Coût de la route |
| `if` | Numéro d'interface (lu dans `route print`) |

#### Exemples simples

```bat
route print
route print -4
route print 192.168.*
```

#### Exemples intermédiaires

```bat
route add 10.10.0.0 mask 255.255.0.0 192.168.1.254
route add 10.10.0.0 mask 255.255.0.0 192.168.1.254 metric 5 -p
route delete 10.10.0.0
```

#### Exemples avancés

```bat
route -p add 172.16.0.0 mask 255.240.0.0 192.168.1.250 if 12
route change 10.10.0.0 mask 255.255.0.0 192.168.1.253
```

#### Résultats attendus

`route print` affiche la liste des interfaces, la table IPv4 (destination réseau, masque, passerelle, interface, métrique), la table IPv6 et les routes persistantes. La route `0.0.0.0 0.0.0.0` est la route par défaut.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « L'opération demandée nécessite une élévation » | Console non élevée | Console administrateur |
| « Le paramètre est incorrect » | Masque ou passerelle hors du réseau local | Vérifier que la passerelle est joignable directement |

#### Précautions

Une route par défaut erronée coupe l'accès à Internet. `route -f` supprime toutes les routes de passerelle : à éviter sur un poste distant.

#### Commandes associées

`Get-NetRoute`, `New-NetRoute`, `netstat -r`, `tracert`.

#### Référence

Microsoft Learn : « route ».

---

### `getmac`

#### Définition

Affiche l'adresse MAC des cartes réseau.

#### Disponibilité

CMD et PowerShell. Externe (`getmac.exe`). Aucun privilège pour la machine locale.

#### Syntaxe

```bat
getmac [/s <ordinateur> [/u <utilisateur> [/p <mot de passe>]]] [/fo {TABLE | LIST | CSV}] [/nh] [/v]
```

#### Exemples

```bat
getmac
getmac /v
getmac /fo csv /nh
getmac /s SRV01
```

#### Résultats attendus

Adresse physique et nom de transport (`\Device\Tcpip_{GUID}`). `/v` ajoute le nom de la connexion et de la carte. Une adresse affichée « Support déconnecté » indique que la carte est inactive.

#### Précautions

Windows peut utiliser une adresse MAC aléatoire pour les réseaux Wi-Fi (option de confidentialité) : l'adresse vue par le réseau peut différer de l'adresse matérielle.

#### Commandes associées

`ipconfig /all`, `Get-NetAdapter`.

#### Référence

Microsoft Learn : « getmac ».

---

### `netsh`

#### Définition

Outil de configuration réseau en ligne de commande, organisé en contextes (`interface`, `wlan`, `advfirewall`, `winsock`, `winhttp`, etc.). Il peut se lancer en commande unique ou en mode interactif.

#### Disponibilité

CMD et PowerShell. Externe (`netsh.exe`). Affichage : généralement sans droits ; modification : droits administrateur. Microsoft recommande progressivement les cmdlets PowerShell (`NetTCPIP`, `NetSecurity`) pour de nouveaux scripts ; `netsh` reste très utilisé.

#### Syntaxe générale

```bat
netsh [-a <fichier_alias>] [-c <contexte>] [-r <ordinateur_distant>] [-u <compte>] [-p <mot de passe>] [<commande> | -f <fichier_script>]
netsh <contexte> <sous-contexte> <commande> [<paramètres>]
```

Exploration : `netsh /?`, `netsh interface /?`, `netsh wlan show ?`.

#### `netsh interface`

| Besoin | Commande |
|---|---|
| Lister les interfaces | `netsh interface show interface` |
| Configuration IP | `netsh interface ip show config` |
| Adresses IP | `netsh interface ip show addresses` |
| IP statique | `netsh interface ip set address name="Ethernet" static 192.168.1.50 255.255.255.0 192.168.1.1` |
| Retour au DHCP | `netsh interface ip set address name="Ethernet" dhcp` |
| DNS statique | `netsh interface ip set dns name="Ethernet" static 1.1.1.1` |
| DNS secondaire | `netsh interface ip add dns name="Ethernet" 8.8.8.8 index=2` |
| DNS par DHCP | `netsh interface ip set dns name="Ethernet" dhcp` |
| Désactiver une interface | `netsh interface set interface name="Ethernet" admin=disabled` |
| Réactiver | `netsh interface set interface name="Ethernet" admin=enabled` |
| Réinitialiser TCP/IP | `netsh int ip reset` (redémarrage nécessaire) |
| Affichage IPv6 | `netsh interface ipv6 show address` |
| Ports exclus | `netsh interface ipv4 show excludedportrange protocol=tcp` |
| Redirection de port | `netsh interface portproxy add v4tov4 listenport=8080 listenaddress=0.0.0.0 connectport=80 connectaddress=192.168.1.10` |
| Afficher les redirections | `netsh interface portproxy show all` |

Les noms d'interface sont ceux de `netsh interface show interface` (« Ethernet », « Wi-Fi »).

#### `netsh wlan`

| Besoin | Commande |
|---|---|
| Profils Wi-Fi enregistrés | `netsh wlan show profiles` |
| Détail d'un profil | `netsh wlan show profile name="MonWifi"` |
| Mot de passe du profil (administrateur) | `netsh wlan show profile name="MonWifi" key=clear` |
| État de la connexion | `netsh wlan show interfaces` |
| Réseaux visibles | `netsh wlan show networks mode=bssid` |
| Pilotes et modes pris en charge | `netsh wlan show drivers` |
| Rapport WLAN détaillé | `netsh wlan show wlanreport` (génère un rapport HTML) |
| Connexion à un profil | `netsh wlan connect name="MonWifi"` |
| Déconnexion | `netsh wlan disconnect` |
| Supprimer un profil | `netsh wlan delete profile name="MonWifi"` |
| Export d'un profil | `netsh wlan export profile name="MonWifi" folder="C:\Wifi" key=clear` |
| Import d'un profil | `netsh wlan add profile filename="C:\Wifi\Wi-Fi-MonWifi.xml"` |

`key=clear` affiche le mot de passe en clair : l'utiliser uniquement pour vos propres réseaux, et ne jamais conserver ni transmettre les fichiers exportés avec `key=clear`.

#### `netsh advfirewall`

| Besoin | Commande |
|---|---|
| État des profils | `netsh advfirewall show allprofiles` |
| Activer le pare-feu | `netsh advfirewall set allprofiles state on` |
| Désactiver (déconseillé) | `netsh advfirewall set currentprofile state off` |
| Politique par défaut | `netsh advfirewall set allprofiles firewallpolicy blockinbound,allowoutbound` |
| Lister les règles | `netsh advfirewall firewall show rule name=all` |
| Règle précise | `netsh advfirewall firewall show rule name="Serveur web"` |
| Ouvrir un port | `netsh advfirewall firewall add rule name="Serveur web" dir=in action=allow protocol=TCP localport=8080` |
| Règle pour un programme | `netsh advfirewall firewall add rule name="Mon appli" dir=in action=allow program="C:\Outils\appli.exe" enable=yes` |
| Bloquer une adresse | `netsh advfirewall firewall add rule name="Blocage IP" dir=in action=block remoteip=203.0.113.5` |
| Supprimer une règle | `netsh advfirewall firewall delete rule name="Serveur web"` |
| Exporter la configuration | `netsh advfirewall export "C:\Sauvegarde\pare-feu.wfw"` |
| Importer la configuration | `netsh advfirewall import "C:\Sauvegarde\pare-feu.wfw"` |
| Réinitialiser | `netsh advfirewall reset` (supprime toutes les règles personnalisées) |

#### `netsh winsock` et `netsh winhttp`

| Besoin | Commande |
|---|---|
| Réinitialiser Winsock (redémarrage nécessaire) | `netsh winsock reset` |
| Catalogue Winsock | `netsh winsock show catalog` |
| Proxy WinHTTP | `netsh winhttp show proxy` |
| Définir un proxy | `netsh winhttp set proxy proxy-server="proxy.exemple.local:8080" bypass-list="*.local"` |
| Importer le proxy du navigateur | `netsh winhttp import proxy source=ie` |
| Supprimer le proxy | `netsh winhttp reset proxy` |

#### Exemples avancés

```bat
netsh interface ip set address name="Ethernet" static 192.168.1.50 255.255.255.0 192.168.1.1
netsh interface ip set dns name="Ethernet" static 1.1.1.1
netsh interface ip add dns name="Ethernet" 8.8.8.8 index=2

netsh advfirewall export "%USERPROFILE%\Desktop\pare-feu_avant.wfw"
netsh advfirewall firewall add rule name="Test web 8080" dir=in action=allow protocol=TCP localport=8080 profile=private

netsh -c interface -f commandes.txt
```

#### Résultats attendus

`Ok.` après une commande de modification réussie.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « L'opération demandée nécessite une élévation » | Console non élevée | Console administrateur |
| « Le nom de l'interface est introuvable » | Nom incorrect | `netsh interface show interface` |
| Commande non reconnue | Contexte erroné | `netsh <contexte> ?` |
| « La méthode ou l'opération n'est pas implémentée » | Fonction retirée dans votre version | Utiliser les cmdlets PowerShell |
| Pas d'accès Internet après `set address static` | Passerelle ou DNS omis | Définir les deux |

#### Précautions

`netsh winsock reset` et `netsh int ip reset` effacent des paramètres réseau et exigent un redémarrage ; les logiciels VPN et de sécurité peuvent devoir être réinstallés. Une règle de pare-feu trop large (`remoteip=any`, port ouvert à tout le monde) expose la machine. Exportez la configuration du pare-feu avant toute modification.

#### Commandes associées

`Get-NetIPAddress`, `Set-NetIPAddress`, `Set-DnsClientServerAddress`, `New-NetFirewallRule`, `Get-NetFirewallRule`.

#### Référence

Microsoft Learn : « netsh », « netsh advfirewall », « netsh wlan ».

---

### `net use`, `net view`, `net share`, `net session`

#### Définition

Famille de sous-commandes `net` pour les partages réseau : connecter des lecteurs, explorer, créer des partages, voir les sessions entrantes.

#### Disponibilité

CMD et PowerShell. Externes (`net.exe`). `net share` et `net session` exigent les droits administrateur. Le serveur de fichiers SMB doit être autorisé par le pare-feu (port TCP 445).

#### Syntaxe

```bat
net use [<lecteur>: | *] [\\<serveur>\<partage> [<mot de passe> | *]] [/user:[<domaine>\]<utilisateur>] [/persistent:{yes | no}] [/delete]
net view [\\<ordinateur>] [/all] [/domain[:<domaine>]]
net share [<nom>=<chemin> [/grant:<utilisateur>,{read | change | full}] [/remark:"<texte>"] [/users:<n>] [/cache:<mode>]] [<nom> /delete]
net session [\\<ordinateur>] [/delete] [/list]
```

#### Exemples simples

```bat
net use
net view \\SERVEUR
net share
```

#### Exemples intermédiaires

```bat
net use Z: \\SERVEUR\Documents
net use Z: \\SERVEUR\Documents /user:DOMAINE\alice * /persistent:yes
net use Z: /delete
net use * /delete /y
```

`*` après l'utilisateur demande le mot de passe sans l'afficher.

```bat
net share Projets=C:\Projets /grant:alice,full /remark:"Dossier des projets"
net share Projets /delete
net session
```

#### Exemples avancés

```bat
net use \\SERVEUR\IPC$ /user:DOMAINE\admin *
net use \\SERVEUR\C$ /user:DOMAINE\admin *
net view \\SERVEUR /all
net share Sauvegardes=D:\Sauvegardes /grant:Administrateurs,full /grant:Equipe,change
```

`IPC$` et `C$` sont des partages administratifs : ils nécessitent un compte administrateur sur la machine distante.

#### Résultats attendus

`net use` affiche l'état de chaque connexion (`OK`, `Déconnecté`, `Indisponible`) avec le lecteur et le chemin distant. `net view` liste les partages visibles.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Erreur système 53 : chemin réseau introuvable | Nom incorrect, DNS, serveur éteint, SMB bloqué | `ping`, `nslookup`, `Test-NetConnection <serveur> -Port 445` |
| Erreur système 67 : nom réseau introuvable | Partage inexistant | `net view \\serveur` |
| Erreur système 85 : nom de périphérique déjà utilisé | Lettre prise | Choisir une autre lettre ou `/delete` |
| Erreur système 1219 : connexion multiple au même serveur avec des identifiants différents | Session déjà ouverte | `net use \\serveur /delete` puis recommencer |
| Erreur système 5 : accès refusé | Mauvais compte ou droits de partage | Vérifier compte, droits NTFS et droits de partage |
| Erreur système 1326 : échec d'ouverture de session | Identifiants erronés | Corriger |
| Erreur système 1231 : l'emplacement réseau est inaccessible | Réseau, DNS ou pare-feu | Voir diagnostic |
| Le lecteur disparaît après redémarrage | Absence de `/persistent:yes` | Ajouter l'option |

#### Précautions

Les droits effectifs sur un dossier partagé sont l'intersection des droits de partage et des permissions NTFS : le plus restrictif s'applique. Ne partagez jamais la racine d'un lecteur avec « Tout le monde » en contrôle total. Le protocole SMB1 est obsolète et dangereux : le désactiver.

#### Commandes associées

`New-SmbMapping`, `Get-SmbShare`, `New-SmbShare`, `pushd \\serveur\partage`, `subst`.

#### Référence

Microsoft Learn : « net use », « net share », « net view », « net session ».

---

### `nbtstat`

#### Définition

Affiche les statistiques et les connexions NetBIOS sur TCP/IP et le cache de noms NetBIOS.

#### Disponibilité

CMD. Externe (`nbtstat.exe`). Aucun privilège. NetBIOS sur TCP/IP est ancien ; sa présence dépend de la configuration réseau.

#### Syntaxe

```bat
nbtstat [-a <nom_distant>] [-A <adresse_IP>] [-c] [-n] [-r] [-R] [-RR] [-s] [-S] [<intervalle>]
```

#### Exemples

```bat
nbtstat -n
nbtstat -c
nbtstat -A 192.168.1.20
nbtstat -R
```

`-A` affiche la table de noms NetBIOS d'une machine distante par son IP ; `-R` purge et recharge le cache.

#### Précautions

Le NetBIOS expose des informations (noms, groupes de travail) : à désactiver sur les cartes si l'environnement n'en a pas besoin.

#### Commandes associées

`net view`, `nslookup`, `arp`.

#### Référence

Microsoft Learn : « nbtstat ».

---

### Outils de transfert et d'accès distant : `curl`, `ftp`, `tftp`, `telnet`, `ssh`, `scp`, `sftp`

| Outil | Disponibilité | Usage |
|---|---|---|
| `curl` | Natif depuis Windows 10 version 1803 (`curl.exe` dans System32) | Requêtes HTTP, HTTPS, FTP, téléchargements |
| `wget` | Non natif en CMD ; alias de `Invoke-WebRequest` dans Windows PowerShell 5.1 | Téléchargement via PowerShell |
| `ftp` | Natif (`ftp.exe`) | Client FTP interactif ; le protocole transmet les identifiants en clair |
| `tftp` | Fonctionnalité Windows facultative (« Client TFTP ») | Transfert simple sans authentification |
| `telnet` | Fonctionnalité facultative (« Client Telnet »), désactivée par défaut | Tests de port TCP ; protocole non chiffré |
| `ssh`, `scp`, `sftp` | Client OpenSSH : fonctionnalité facultative installée par défaut sur les versions récentes de Windows 10 et 11 ; à vérifier | Accès distant chiffré et transferts |

Vérifier la présence : `where curl`, `where ssh`.

Dans Windows PowerShell 5.1, `curl` est un alias de `Invoke-WebRequest` : utiliser `curl.exe` pour appeler le véritable programme.

#### `curl`

```bat
curl https://exemple.org
curl -I https://exemple.org
curl -L -o page.html https://exemple.org
curl -O https://exemple.org/fichier.zip
curl -s -o nul -w "%{http_code}\n" https://exemple.org
curl -H "Accept: application/json" https://api.exemple.org/v1/etat
curl -X POST -H "Content-Type: application/json" -d "{\"nom\":\"alice\"}" https://api.exemple.org/v1/utilisateurs
curl -u utilisateur:motdepasse https://exemple.org/prive
curl --connect-timeout 5 --max-time 20 https://exemple.org
```

| Option | Effet |
|---|---|
| `-I` | En-têtes seulement (requête HEAD) |
| `-L` | Suit les redirections |
| `-o <f>` | Enregistre dans un fichier nommé |
| `-O` | Enregistre sous le nom distant |
| `-s` | Silencieux |
| `-S` | Montre les erreurs avec `-s` |
| `-v` | Détail de l'échange |
| `-w <format>` | Affiche des informations (`%{http_code}`, `%{time_total}`) |
| `-X <méthode>` | Méthode HTTP |
| `-H` | En-tête personnalisé |
| `-d` | Corps de la requête |
| `-k` | Ignore la validation du certificat (à éviter) |
| `-u` | Authentification de base |
| `--connect-timeout`, `--max-time` | Délais |

Dans CMD, `%` doit être doublé dans un script : `%%{http_code}`.

#### `ssh`, `scp`, `sftp`

```bat
ssh utilisateur@serveur
ssh -p 2222 utilisateur@192.168.1.20
ssh -i "%USERPROFILE%\.ssh\id_ed25519" utilisateur@serveur
ssh utilisateur@serveur "uname -a"
scp rapport.txt utilisateur@serveur:/home/utilisateur/
scp -r dossier utilisateur@serveur:/tmp/
sftp utilisateur@serveur
ssh-keygen -t ed25519 -C "poste-de-travail"
```

#### Test de port sans `telnet`

```bat
powershell -NoProfile -Command "Test-NetConnection serveur -Port 443"
```

#### Précautions

N'envoyez jamais d'identifiants dans la ligne de commande : ils restent dans l'historique et dans la liste des processus. Préférez les clés SSH. `-k` de `curl` désactive la sécurité TLS : réservé aux tests.

#### Références

Microsoft Learn : « curl », « ftp », « tftp », « Install OpenSSH ».

---

### Autres outils réseau natifs

| Outil | Usage |
|---|---|
| `Test-NetConnection` (PowerShell) | Test de port, ICMP, tracé de route |
| `Resolve-DnsName` (PowerShell) | Requêtes DNS |
| `Get-NetIPAddress`, `Get-NetAdapter`, `Get-NetRoute`, `Get-NetTCPConnection` (PowerShell) | Configuration et état réseau |
| `New-NetFirewallRule`, `Get-NetFirewallRule`, `Set-NetFirewallRule` (PowerShell) | Pare-feu |
| `rasdial`, `rasphone` | Connexions VPN et accès distant en ligne de commande |
| `mstsc` | Client Bureau à distance (`mstsc /v:serveur`) |
| `ncpa.cpl` | Connexions réseau (fenêtre) |
| `netdom`, `nltest`, `dcdiag`, `repadmin` | Domaines Active Directory (outils RSAT ou rôle serveur) |
| `w32tm` | Synchronisation de l'heure (`w32tm /query /status`, `w32tm /resync`) |
| `ipconfig /all` + `pathping` | Diagnostic de base |

Les outils de domaine (`netdom`, `nltest`, `dcdiag`, `repadmin`) ne sont pas présents sur une installation standard de poste : ils nécessitent les outils d'administration de serveur distants (RSAT) ou un contrôleur de domaine.

## CMD : stockage et disques

### Objectifs d'apprentissage

- Comprendre disques, partitions, volumes, lettres de lecteur et systèmes de fichiers.
- Lister, préparer, partitionner et formater un disque avec `diskpart` et `format`.
- Vérifier et réparer un volume avec `chkdsk`.
- Optimiser et surveiller le stockage.

### Notions de base

| Notion | Explication |
|---|---|
| Disque physique | Périphérique de stockage (SSD, disque dur, clé USB) |
| Disque virtuel | Fichier VHD ou VHDX monté comme un disque |
| Style de partition MBR | Ancien schéma : 4 partitions principales, disques jusqu'à 2 To |
| Style de partition GPT | Schéma moderne : nombreuses partitions, grands disques, requis pour le démarrage UEFI |
| Partition | Zone d'un disque |
| Volume | Partition formatée ou ensemble logique, avec lettre de lecteur ou point de montage |
| Lettre de lecteur | `C:`, `D:`, etc. |
| Point de montage | Volume monté dans un dossier NTFS |
| Cluster | Unité d'allocation d'un système de fichiers |
| NTFS | Système de fichiers standard de Windows : permissions, journalisation, chiffrement, compression, quotas |
| FAT32 | Compatibilité large ; fichiers limités à 4 Go ; formatage natif limité à 32 Go sous Windows |
| exFAT | Pour clés USB et cartes ; pas de limite de 4 Go ; sans permissions |
| ReFS | Système résilient pour serveurs et espaces de stockage |
| Disque de base ou dynamique | Les disques de base sont la norme ; les disques dynamiques sont hérités |
| Partition système EFI, MSR, Récupération | Partitions d'un disque système moderne : ne pas les supprimer sans savoir |

---

### `diskpart`

#### Définition

Interpréteur de commandes de gestion des disques, des partitions et des volumes. Il agit au niveau le plus bas : une erreur de sélection peut effacer un mauvais disque.

#### Disponibilité

CMD et PowerShell. Externe (`diskpart.exe`). Droits administrateur obligatoires.

#### Syntaxe générale

```bat
diskpart
diskpart /s <fichier_script>
```

À l'invite `DISKPART>`, on tape les commandes ; on quitte avec `exit`.

#### Commandes principales

| Commande | Effet |
|---|---|
| `list disk`, `list volume`, `list partition`, `list vdisk` | Liste |
| `select disk <n>`, `select volume <n>`, `select partition <n>` | Sélectionne l'objet sur lequel agissent les commandes suivantes |
| `detail disk`, `detail volume`, `detail partition` | Détails |
| `convert gpt`, `convert mbr` | Change le style de partition (disque vide) |
| `create partition primary [size=<Mo>]` | Crée une partition |
| `create partition efi`, `create partition msr` | Partitions EFI, MSR |
| `format fs=ntfs label="Données" quick` | Formate (`fs=ntfs`, `fat32`, `exfat`) |
| `assign letter=<X>` | Attribue une lettre |
| `assign mount=<dossier>` | Monte dans un dossier |
| `remove letter=<X>` | Retire la lettre |
| `extend [size=<Mo>]` | Étend le volume dans l'espace libre contigu |
| `shrink desired=<Mo>` | Réduit le volume |
| `delete partition`, `delete volume` | Supprime (`override` pour les partitions protégées) |
| `clean` | Efface la table de partitions du disque sélectionné : toutes les partitions disparaissent |
| `clean all` | Écrase tous les secteurs avec des zéros : irréversible et très long |
| `online disk`, `offline disk` | Met en ligne ou hors ligne |
| `attributes disk clear readonly` | Retire la lecture seule d'un disque |
| `attributes volume set hidden` | Cache un volume |
| `active` | Marque la partition active (MBR) |
| `rescan` | Rescanne les disques |
| `create vdisk file="C:\disque.vhdx" maximum=10240 type=expandable` | Crée un VHDX |
| `attach vdisk`, `detach vdisk` | Monte ou démonte un disque virtuel |
| `help`, `exit` | Aide, quitter |

#### Exemples simples (lecture seule)

```bat
diskpart
DISKPART> list disk
DISKPART> list volume
DISKPART> select disk 1
DISKPART> detail disk
DISKPART> exit
```

#### Exemples intermédiaires : préparer une clé USB vide

À n'exécuter qu'après avoir identifié le bon disque avec `list disk` (taille, type) et sauvegardé ses données. Ici, le disque 1 est la clé USB.

```
diskpart
list disk
select disk 1
detail disk
clean
create partition primary
format fs=ntfs label="CLE_USB" quick
assign letter=U
exit
```

Vérifiez à chaque étape que l'astérisque de `list disk` et le numéro après `select disk` correspondent au disque voulu.

#### Exemples avancés : script de préparation

Fichier `preparer.txt` :

```
select disk 1
clean
convert gpt
create partition primary
format fs=exfat label="TRANSFERT" quick
assign letter=T
```

Exécution :

```bat
diskpart /s preparer.txt
```

Étendre une partition après avoir agrandi un disque virtuel :

```
select volume 3
extend
```

Créer et monter un disque virtuel de 10 Go :

```
create vdisk file="C:\Disques\test.vhdx" maximum=10240 type=expandable
attach vdisk
create partition primary
format fs=ntfs label="TEST" quick
assign letter=V
```

#### Résultats attendus

`DiskPart a correctement nettoyé le disque.`, `100 pour cent effectués`, `DiskPart a formaté le volume.`. `list disk` indique pour chaque disque : numéro, état (En ligne), taille, espace libre, `Dyn` (dynamique) et `GPT` (style de partition, repéré par un astérisque).

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Le disque spécifié n'est pas valide » | Mauvais numéro | `list disk` |
| « Le périphérique n'est pas prêt » | Disque hors ligne ou non initialisé | `online disk`, `rescan` |
| « Le média est protégé en écriture » | Attribut lecture seule ou verrou matériel | `attributes disk clear readonly`, vérifier l'interrupteur de la clé |
| « Il n'y a pas assez d'espace utilisable » (extend) | L'espace libre n'est pas contigu à droite du volume | Déplacer la partition intermédiaire, ou utiliser un outil de gestion des disques |
| Partition impossible à supprimer | Partition protégée (système, récupération) | `delete partition override` seulement si vous êtes certain |
| « Accès refusé » | Console non élevée | Console administrateur |
| `shrink` réduit moins que souhaité | Fichiers non déplaçables | Désactiver l'hibernation et le fichier d'échange temporairement, relancer |

#### Précautions

`clean`, `delete`, `format` sont irréversibles (sauf outils de récupération qui ne garantissent rien). Procédure de sécurité : `list disk`, repérer la taille du disque cible, `select disk n`, `detail disk`, `list volume` pour confirmer le contenu avant toute commande destructrice. Débrancher les disques externes qui ne sont pas concernés. Ne touchez pas aux partitions du disque système sans sauvegarde et sans comprendre leur rôle. Utiliser `diskpart` sur un disque contenant Windows en fonctionnement est impossible pour les opérations qui le verrouillent.

#### Commandes associées

`Get-Disk`, `Initialize-Disk`, `New-Partition`, `Format-Volume`, `diskmgmt.msc`, `fsutil`.

#### Référence

Microsoft Learn : « diskpart ».

---

### `format`

#### Définition

Formate un volume avec un système de fichiers ; efface les données (le formatage rapide efface la table des fichiers sans écraser les données).

#### Disponibilité

CMD et PowerShell. Externe (`format.com`). Droits administrateur pour la plupart des volumes.

#### Syntaxe complète

```bat
format <volume> [/fs:{FAT | FAT32 | exFAT | NTFS | ReFS | UDF}] [/v:<étiquette>] [/q] [/a:<taille_unité>] [/c] [/x] [/p:<n>] [/s:{enable | disable}] [/l[:{enable | disable}]]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/fs:<type>` | Système de fichiers |
| `/v:<nom>` | Étiquette du volume |
| `/q` | Formatage rapide |
| `/a:<taille>` | Taille d'unité d'allocation (512, 1024, 4096, 64K...) |
| `/c` | Active la compression NTFS |
| `/x` | Force le démontage du volume avant formatage |
| `/p:<n>` | Écrase chaque secteur avec des zéros, n passes |
| `/l` | Fichiers d'enregistrement volumineux (NTFS) |

#### Exemples simples

```bat
format E: /fs:ntfs /q
format E: /fs:exfat /v:TRANSFERT /q
format E: /fs:fat32 /q
```

#### Exemples intermédiaires

```bat
format E: /fs:ntfs /v:Archives /a:4096 /q
format E: /fs:ntfs /x /q
```

#### Exemples avancés

```bat
format E: /fs:ntfs /p:1 /v:Securise
```

Cette commande écrase le volume avec des zéros (un passage) : bien plus long qu'un formatage rapide, mais empêche la récupération simple des données.

#### Résultats attendus

Confirmation `Avertissement, TOUTES LES DONNÉES du disque E: seront perdues ! Continuer (O/N) ?`, puis la progression, puis un récapitulatif avec la taille totale et l'espace disponible.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Le volume est en cours d'utilisation » | Fichiers ouverts | Fermer les programmes, utiliser `/x` |
| « Le volume est trop grand pour FAT32 » | Limite de 32 Go du formatage natif | Utiliser exFAT ou NTFS, ou un outil tiers |
| « Le média est protégé en écriture » | Verrou ou attribut | Interrupteur physique, `diskpart` |
| « Impossible de formater le lecteur système » | Volume Windows | Impossible depuis ce Windows ; démarrer sur un support d'installation |

#### Précautions

Le formatage détruit les données du volume. Vérifiez la lettre avec `vol E:` et `dir E:` avant. Un formatage rapide ne supprime pas définitivement les données ; pour un effacement sûr, utiliser `/p`, `cipher /w` ou un outil d'effacement adapté (les SSD nécessitent des méthodes particulières comme l'effacement sécurisé du fabricant).

#### Commandes associées

`diskpart`, `Format-Volume`, `label`.

#### Référence

Microsoft Learn : « format ».

---

### `chkdsk` et `chkntfs`

#### Définition

`chkdsk` vérifie l'intégrité d'un volume (système de fichiers et, avec `/r`, surface du disque) et corrige les erreurs. `chkntfs` affiche ou règle la vérification automatique au démarrage.

#### Disponibilité

CMD et PowerShell. Externes (`chkdsk.exe`, `chkntfs.exe`). Droits administrateur pour les corrections.

#### Syntaxe complète

```bat
chkdsk [<volume>[[<chemin>]<fichier>]] [/f] [/v] [/r] [/x] [/i] [/c] [/l[:<taille>]] [/b] [/scan] [/spotfix] [/offlinescanandfix] [/perf] [/sdcleanup] [/forceofflinefix] [/markclean]
chkntfs <volume> [...]
chkntfs /d
chkntfs /x <volume> [...]
chkntfs /c <volume> [...]
chkntfs /t[:<temps>]
```

#### Paramètres et options (`chkdsk`)

| Option | Effet |
|---|---|
| (aucune) | Lecture seule : rapporte sans corriger |
| `/f` | Corrige les erreurs du système de fichiers (le volume doit être verrouillé) |
| `/r` | Recherche les secteurs défectueux et récupère les données lisibles (inclut `/f`) ; très long |
| `/x` | Force le démontage du volume (inclut `/f`) |
| `/v` | Détail : nom de chaque fichier |
| `/scan` | Analyse en ligne, sans démonter (NTFS) |
| `/spotfix` | Correction ciblée hors ligne, très rapide (NTFS) |
| `/offlinescanandfix` | Analyse et correction hors ligne |
| `/i`, `/c` | Vérification d'index allégée, ignorer les cycles (NTFS, plus rapide, moins complète) |
| `/b` | Réévalue les clusters défectueux (NTFS) |
| `/perf` | Utilise davantage de ressources (avec `/scan`) |
| `/sdcleanup` | Nettoie les descripteurs de sécurité inutilisés |

#### Exemples simples

```bat
chkdsk
chkdsk C:
chkdsk D: /f
```

#### Exemples intermédiaires

```bat
chkdsk D: /scan
chkdsk D: /scan /perf
chkdsk D: /spotfix
chkdsk E: /f /x
```

#### Exemples avancés

```bat
chkdsk D: /r
chkdsk D: /v > chkdsk_D.txt
chkntfs C:
chkntfs /x D:
chkntfs /c D:
```

`chkntfs C:` indique si le volume est « sain » ou « sale » (marqué pour vérification au prochain démarrage). `chkntfs /x D:` exclut D: de la vérification automatique ; `chkntfs /c D:` programme la vérification au prochain démarrage.

#### Résultats attendus

Cinq (ou trois selon les options) phases : examen de la structure de base, des liens de noms de fichiers, des descripteurs de sécurité, des journaux, des secteurs. Le rapport final indique la taille du disque, l'espace utilisé par les fichiers, les secteurs défectueux et l'espace disponible. Le message `Windows a analysé le système de fichiers et n'a trouvé aucun problème` signale un volume sain.

Codes de retour :

| Code | Signification |
|---|---|
| 0 | Aucune erreur |
| 1 | Erreurs trouvées et corrigées |
| 2 | Nettoyage (fichiers supprimés, etc.) ou besoin de `/f` |
| 3 | Impossible de vérifier ou de corriger (erreurs non corrigées) |

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Impossible d'exécuter CHKDSK car le volume est utilisé par un autre processus. Voulez-vous planifier... au prochain redémarrage ? » | Volume système ou ouvert | Répondre `O` puis redémarrer |
| « Accès refusé car vous n'avez pas de privilèges suffisants » | Console non élevée | Console administrateur |
| Vérification interminable | `/r` sur un gros disque | Normal : prévoir plusieurs heures ; ne pas interrompre |
| « Type de système de fichiers : RAW » | Système de fichiers illisible | Ne pas formater ; tenter la récupération des données avant |

#### Précautions

Sur un disque qui présente des erreurs matérielles (clic, lenteur extrême, secteurs réalloués dans les données SMART), `chkdsk /r` sollicite le disque et peut aggraver la panne : sauvegardez d'abord ce qui peut l'être. Les fichiers retrouvés sont placés dans `found.000`. Ne coupez pas l'alimentation pendant une réparation.

#### Commandes associées

`Repair-Volume`, `fsutil dirty query`, `sfc`, `DISM`.

#### Référence

Microsoft Learn : « chkdsk », « chkntfs ».

---

### `mountvol`

#### Définition

Crée, affiche ou supprime les points de montage de volumes ; lie un volume à une lettre ou à un dossier.

#### Disponibilité

CMD. Externe (`mountvol.exe`). Droits administrateur pour modifier.

#### Syntaxe

```bat
mountvol [<lecteur>:]<chemin> <GUID_volume>
mountvol [<lecteur>:]<chemin> /d
mountvol [<lecteur>:]<chemin> /l
mountvol [<lecteur>:] /p
mountvol /r
mountvol /n
mountvol /e
```

#### Options

| Option | Effet |
|---|---|
| (sans argument) | Liste les GUID de volumes et leurs points de montage |
| `/d` | Supprime le point de montage |
| `/l` | Affiche le GUID du volume monté à cet emplacement |
| `/p` | Démonte le volume et le met hors ligne (aucun point de montage) |
| `/r` | Supprime les dossiers de point de montage orphelins |
| `/n` | Désactive le montage automatique des nouveaux volumes |
| `/e` | Réactive le montage automatique |

#### Exemples

```bat
mountvol
mountvol D: /l
md C:\Montages\Donnees
mountvol C:\Montages\Donnees \\?\Volume{2f3a4b5c-6d7e-8f90-a1b2-c3d4e5f6a7b8}\
mountvol C:\Montages\Donnees /d
```

Le GUID est celui affiché par `mountvol` seul. Le dossier de montage doit être vide et situé sur un volume NTFS.

#### Précautions

`/n` empêche le montage automatique des nouveaux volumes : pratique pour la sécurité, mais déroutant après coup.

#### Commandes associées

`diskpart assign mount`, `mklink /j`, `Add-PartitionAccessPath`.

#### Référence

Microsoft Learn : « mountvol ».

---

### `vol` et `label`

#### Définition

`vol` affiche l'étiquette et le numéro de série d'un volume. `label` crée, modifie ou supprime l'étiquette.

#### Disponibilité

CMD. `vol` et `label` internes. `label` exige les droits administrateur pour certains volumes.

#### Syntaxe

```bat
vol [<lecteur>:]
label [<lecteur>:][<étiquette>]
label [/mp] [<volume>] [<étiquette>]
```

#### Exemples

```bat
vol
vol D:
label D: Données
label D:
label C: Windows
```

`label D:` sans étiquette demande une nouvelle étiquette (et peut proposer de supprimer l'actuelle). Une étiquette NTFS peut avoir jusqu'à 32 caractères ; FAT, 11 majuscules.

#### Résultats attendus

```
Le volume dans le lecteur D s'appelle Données
Le numéro de série du volume est 1A2B-3C4D
```

#### Commandes associées

`Set-Volume`, `fsutil volume`.

#### Référence

Microsoft Learn : « vol », « label ».

---

### `defrag`

#### Définition

Analyse et optimise les volumes : défragmentation des disques durs, « retrim » des SSD, consolidation de l'espace libre.

#### Disponibilité

CMD et PowerShell. Externe (`defrag.exe`). Droits administrateur. Sur les SSD, Windows effectue un « retrim » et ne défragmente normalement pas ; l'optimisation est planifiée automatiquement.

#### Syntaxe complète

```bat
defrag <volumes> | /c | /e <volumes> [/h] [/m [n] | [/u] [/v]] [/i <n>]
defrag <volumes> /a [/u] [/v]
defrag <volumes> /d [/u] [/v]
defrag <volumes> /k [/u] [/v]
defrag <volumes> /l [/u] [/v]
defrag <volumes> /o [/u] [/v]
defrag <volumes> /x [/u] [/v]
defrag /t <volume> [/u] [/v]
```

#### Paramètres et options

| Option | Effet |
|---|---|
| `/a` | Analyse seulement |
| `/o` | Optimisation adaptée au type de support (défragmentation pour HDD, retrim pour SSD) |
| `/d` | Défragmentation classique |
| `/l` | Retrim (SSD) |
| `/x` | Consolide l'espace libre |
| `/k` | Optimise les tranches de mémoire sur des volumes alloués |
| `/c` | Tous les volumes |
| `/e` | Tous les volumes sauf ceux indiqués |
| `/u` | Affiche la progression |
| `/v` | Affiche le détail |
| `/h` | Priorité normale (au lieu de basse) |
| `/m` | Plusieurs volumes en parallèle |

#### Exemples

```bat
defrag C: /a
defrag C: /a /v
defrag D: /o /u /v
defrag /c /o
```

#### Résultats attendus

Un rapport d'analyse avec la taille du volume, l'espace libre, la fragmentation totale (en pourcentage), la plus grande portion d'espace libre.

#### Interprétation

Pour un disque dur, une fragmentation supérieure à 10 % justifie une optimisation. Pour un SSD, l'analyse indique souvent « fragmentation » faible ou non applicable : il est inutile et nuisible à la longévité de défragmenter un SSD de façon répétée.

#### Précautions

Ne défragmentez pas un SSD avec `/d` de façon répétée. Fermez les programmes lourds pendant l'opération. Sur un portable, branchez le secteur.

#### Commandes associées

`Optimize-Volume`, `dfrgui`, `cleanmgr`.

#### Référence

Microsoft Learn : « defrag ».

---

### Autres outils de stockage

| Outil | Usage |
|---|---|
| `diskmgmt.msc` | Gestion des disques (interface graphique) |
| `fsutil` | Informations de volume, fichiers, liens, quotas (voir la catégorie [Fichiers et traitement de texte avec CMD](#fichiers-et-traitement-de-texte-avec-cmd)) |
| `cleanmgr` | Nettoyage de disque (`cleanmgr /sageset:1` puis `/sagerun:1`) |
| `compact` | Compression NTFS (`compact /c /s dossier`, `compact /u`, `compact /compactos:query`) |
| `makecab`, `expand` | Création et extraction d'archives CAB |
| `vssadmin` | Clichés instantanés (`vssadmin list shadows`) |
| `wbadmin` | Sauvegarde Windows en ligne de commande |
| `Get-Disk`, `Get-Partition`, `Get-Volume`, `Get-PhysicalDisk`, `Repair-Volume`, `Optimize-Volume` | Équivalents PowerShell |
| `manage-bde` | BitLocker |

#### Exemples de `compact`

```bat
compact C:\Archives
compact /c /s:C:\Archives /i
compact /u /s:C:\Archives /i
compact /compactos:query
```

# Sécurité, registre, diagnostic et outils avancés avec CMD

Cette catégorie réunit la sécurité, le registre Windows, le diagnostic et la réparation du système, l'installation et la gestion des logiciels, puis les outils avancés et les commandes spécialisées. Elle distingue clairement les outils natifs, les fonctionnalités facultatives et les outils externes. Les équivalents PowerShell seront développés dans les chapitres PowerShell.

## CMD : la sécurité

### Objectifs d'apprentissage

- Comprendre les couches de sécurité de Windows : comptes, UAC, permissions, stratégies, chiffrement, antivirus.
- Chiffrer et gérer un volume avec BitLocker en ligne de commande.
- Appliquer et lire les stratégies de groupe locales ou de domaine.
- Auditer les événements de sécurité et lire la configuration de démarrage.
- Utiliser Microsoft Defender en ligne de commande.

### Notions de base

| Notion | Explication |
|---|---|
| UAC | Contrôle de compte d'utilisateur : un administrateur s'exécute par défaut avec un jeton réduit ; l'élévation demande une confirmation. Ne pas désactiver |
| Jeton d'accès | Ensemble d'informations d'identité (SID, groupes, privilèges) attaché à un processus |
| Niveau d'intégrité | Faible, moyen, élevé, système : un processus ne peut pas écrire dans un objet de niveau supérieur |
| ACL, DACL | Listes de contrôle d'accès (voir `icacls`, la catégorie [Administration du système avec CMD](#administration-du-système-avec-cmd)) |
| Stratégie de groupe (GPO) | Ensemble de paramètres de configuration appliqués aux ordinateurs et utilisateurs d'un domaine ; la stratégie locale s'applique à un poste isolé |
| Stratégie de sécurité locale | Droits des utilisateurs, options de sécurité, stratégies de mot de passe, d'audit |
| Audit | Journalisation des événements de sécurité (connexions, accès aux fichiers) dans le journal Sécurité |
| BitLocker | Chiffrement de volume intégral ; protecteurs : TPM, code PIN, mot de passe, clé de récupération |
| TPM | Puce de sécurité qui stocke les clés et vérifie l'intégrité du démarrage |
| Secure Boot | Fonction UEFI qui n'autorise que les chargeurs signés |
| Microsoft Defender | Antivirus et protections intégrés à Windows 10 et 11 |
| Protection contre les falsifications | Empêche la modification des paramètres de Defender par des programmes ou des commandes non autorisés |

Éditions : BitLocker (gestion complète) est disponible dans Windows Pro, Entreprise et Éducation. L'édition Famille propose un « chiffrement de l'appareil » plus simple sur du matériel compatible. `gpedit.msc` et `secpol.msc` sont absents de l'édition Famille.

---

### `manage-bde` (BitLocker)

#### Définition

Configure et gère le chiffrement de lecteur BitLocker : activation, protecteurs, verrouillage, état, récupération.

#### Disponibilité

CMD et PowerShell. Externe (`manage-bde.exe`). Droits administrateur. BitLocker complet : Pro, Entreprise, Éducation. Un TPM est recommandé pour le lecteur système ; sans TPM, il faut autoriser une stratégie qui accepte un mot de passe ou une clé USB. PowerShell propose `Get-BitLockerVolume`, `Enable-BitLocker`, `Disable-BitLocker`, `Add-BitLockerKeyProtector`.

#### Syntaxe générale

```bat
manage-bde -status [<volume>]
manage-bde -on <volume> [-RecoveryPassword] [-RecoveryKey <chemin>] [-StartupKey <chemin>] [-Password] [-UsedSpaceOnly] [-EncryptionMethod {aes128 | aes256 | xts_aes128 | xts_aes256}] [-SkipHardwareTest]
manage-bde -off <volume>
manage-bde -pause | -resume <volume>
manage-bde -protectors {-add | -delete | -get | -enable | -disable | -adbackup} <volume> [<options>]
manage-bde -lock | -unlock <volume> [-RecoveryPassword <mot_de_passe>] [-Password]
manage-bde -changepin | -changepassword <volume>
manage-bde -forcerecovery <volume>
manage-bde -autounlock {-enable | -disable | -clearallkeys} <volume>
manage-bde -wipefreespace <volume>
```

#### Protecteurs

| Protecteur | Option | Usage |
|---|---|---|
| TPM | `-tpm` | Déverrouillage automatique au démarrage si l'intégrité est valide |
| TPM et PIN | `-TPMAndPIN` | Ajout d'un code à saisir au démarrage |
| Mot de passe | `-Password` | Volumes de données |
| Mot de passe de récupération | `-RecoveryPassword` | 48 chiffres, à conserver hors de la machine |
| Clé de récupération (fichier) | `-RecoveryKey <dossier>` | Fichier `.bek` |
| Clé de démarrage | `-StartupKey <dossier>` | Clé USB |

#### Exemples simples

```bat
manage-bde -status
manage-bde -status C:
manage-bde -protectors -get C:
```

#### Exemples intermédiaires

Chiffrer le lecteur système avec un mot de passe de récupération :

```bat
manage-bde -protectors -add C: -RecoveryPassword
manage-bde -protectors -get C:
manage-bde -on C: -UsedSpaceOnly -EncryptionMethod xts_aes256
```

`-UsedSpaceOnly` chiffre seulement l'espace utilisé (plus rapide) ; recommandé pour un disque neuf. Pour un disque ayant déjà contenu des données sensibles, chiffrer tout le volume (sans cette option).

Chiffrer un volume de données avec un mot de passe :

```bat
manage-bde -on D: -Password
manage-bde -autounlock -enable D:
```

#### Exemples avancés

```bat
manage-bde -lock D:
manage-bde -unlock D: -Password
manage-bde -unlock D: -RecoveryPassword 111111-222222-333333-444444-555555-666666-777777-888888
manage-bde -pause C:
manage-bde -resume C:
manage-bde -off C:
manage-bde -status C: | findstr /i "Pourcentage Protection Conversion"
```

Les libellés de sortie dépendent de la langue.

#### Résultats attendus

`manage-bde -status` affiche : système de fichiers, taille, état de conversion (« Chiffré totalement », « Chiffrement en cours »), pourcentage chiffré, méthode de chiffrement, état de la protection (« Protection activée » ou « Protection désactivée »), protecteurs de clés.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Un périphérique TPM compatible est introuvable » | Pas de TPM ou désactivé | Activer le TPM dans le BIOS ou la stratégie de groupe « Exiger une authentification supplémentaire au démarrage » |
| « Cette commande nécessite des privilèges élevés » | Console non élevée | Console administrateur |
| « La partition système est trop petite » | Partition de démarrage insuffisante | Préparer le lecteur (outil de préparation BitLocker) |
| « Protection suspendue » après une mise à jour | Mise à jour du micrologiciel ou de Windows | `manage-bde -protectors -enable C:` ou `-resume` |
| Demande de clé de récupération au démarrage | Changement du matériel, du BIOS ou du chargeur | Saisir la clé de récupération de 48 chiffres |

#### Précautions

Conservez la clé de récupération hors de l'ordinateur (compte Microsoft, impression, coffre-fort numérique, support externe). Sans elle, les données sont définitivement perdues si le TPM ou la carte mère changent. Suspendez la protection (`manage-bde -protectors -disable C:`) avant une mise à jour du micrologiciel, puis réactivez-la. Ne désactivez le chiffrement qu'en connaissance de cause : le déchiffrement peut durer plusieurs heures.

#### Commandes associées

`Get-BitLockerVolume`, `cipher` (EFS), `diskpart`, `bcdedit`.

#### Référence

Microsoft Learn : « manage-bde ».

---

### `gpupdate` et `gpresult`

#### Définition

`gpupdate` force l'application des stratégies de groupe. `gpresult` affiche l'ensemble résultant de stratégie : quelles GPO s'appliquent à l'ordinateur et à l'utilisateur.

#### Disponibilité

CMD et PowerShell. Externes (`gpupdate.exe`, `gpresult.exe`). Utiles surtout sur un poste de domaine ; sur un poste hors domaine, seule la stratégie locale s'applique. `gpresult /scope computer` exige les droits administrateur.

#### Syntaxe

```bat
gpupdate [/target:{computer | user}] [/force] [/wait:<secondes>] [/logoff] [/boot] [/sync]
gpresult [/s <ordinateur> [/u <utilisateur> [/p <mot de passe>]]] [/scope {user | computer}] [/user <nom>] [/r | /v | /z] [/x <fichier> | /h <fichier>] [/f]
```

#### Paramètres principaux

| Option | Effet |
|---|---|
| `/target:{computer\|user}` | Actualise seulement ce volet |
| `/force` | Réapplique tous les paramètres, y compris inchangés |
| `/logoff` | Ferme la session après l'actualisation si nécessaire |
| `/boot` | Redémarre si nécessaire |
| `/r` | Résumé |
| `/v` | Détail |
| `/z` | Très détaillé |
| `/scope` | Ordinateur ou utilisateur |
| `/h <fichier>` | Rapport HTML |
| `/x <fichier>` | Rapport XML |
| `/f` | Écrase un fichier existant |

#### Exemples

```bat
gpupdate
gpupdate /force
gpupdate /target:computer /force
gpresult /r
gpresult /r /scope computer
gpresult /h "%USERPROFILE%\Desktop\gpo.html" /f
gpresult /v > gpo_detail.txt
```

#### Résultats attendus

`gpupdate` : « L'actualisation de la stratégie ordinateur s'est terminée sans erreur. » `gpresult /r` : nom du site, contrôleur de domaine, liste des GPO appliquées et refusées (avec le motif : filtrage de sécurité, filtre WMI, désactivée), membre de groupes de sécurité.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « INFO : aucune donnée n'est disponible pour l'utilisateur » | Utilisateur local ou session non ouverte | Se connecter avec un compte de domaine |
| Échec de l'actualisation, erreur de contact avec le domaine | DNS, réseau ou contrôleur de domaine injoignable | Tester `nslookup` du domaine, `nltest /dsgetdc:<domaine>` |
| Paramètre non appliqué | GPO refusée, filtrage, priorité (la dernière GPO appliquée l'emporte) | Examiner `gpresult /h` |

#### Précautions

`/force` ré-applique tout et peut déclencher des fermetures de session ou des redémarrages avec `/logoff` et `/boot`. Les stratégies de groupe ne s'appliquent qu'après un délai (90 minutes par défaut sur un poste, avec décalage aléatoire de 0 à 30 minutes) si elles ne sont pas forcées.

#### Commandes associées

`secedit`, `gpedit.msc`, `rsop.msc`, `Get-GPResultantSetOfPolicy` (RSAT).

#### Référence

Microsoft Learn : « gpupdate », « gpresult ».

---

### `secedit`

#### Définition

Analyse, exporte, configure et valide les paramètres de sécurité locaux (droits des utilisateurs, stratégies de mot de passe, options de sécurité) à partir de modèles `.inf` et de bases `.sdb`.

#### Disponibilité

CMD et PowerShell. Externe (`secedit.exe`). Droits administrateur.

#### Syntaxe

```bat
secedit /export /cfg <fichier.inf> [/areas {SECURITYPOLICY | GROUP_MGMT | USER_RIGHTS | REGKEYS | FILESTORE | SERVICES}] [/log <fichier>] [/quiet]
secedit /analyze /db <base.sdb> [/cfg <modèle.inf>] [/log <fichier>] [/areas ...] [/quiet]
secedit /configure /db <base.sdb> [/cfg <modèle.inf>] [/overwrite] [/areas ...] [/log <fichier>] [/quiet]
secedit /validate <modèle.inf>
secedit /generaterollback /db <base.sdb> /cfg <modèle.inf> /rbk <fichier.inf>
```

#### Exemples

```bat
secedit /export /cfg "%TEMP%\securite_actuelle.inf"
secedit /export /cfg "%TEMP%\securite_politique.inf" /areas SECURITYPOLICY
secedit /analyze /db "%TEMP%\analyse.sdb" /cfg "%TEMP%\modele.inf" /log "%TEMP%\analyse.log"
secedit /configure /db "%windir%\security\local.sdb" /cfg "%TEMP%\modele.inf" /areas SECURITYPOLICY
```

La commande `secedit /export` produit un fichier texte lisible, utile pour documenter la configuration d'un poste (longueur minimale de mot de passe, verrouillage, droits « Arrêter le système », etc.).

#### Erreurs fréquentes

« Accès refusé » (console non élevée) ; « Le fichier de modèle est introuvable » ; erreur de syntaxe dans un `.inf`.

#### Précautions

`/configure` applique immédiatement un modèle : un modèle erroné peut retirer des droits indispensables ou verrouiller des comptes. Générez d'abord une annulation (`/generaterollback`) ou testez avec `/analyze`. Sur un poste en domaine, les GPO réécrivent les paramètres à leur prochaine application.

#### Commandes associées

`gpresult`, `net accounts`, `auditpol`, `secpol.msc`.

#### Référence

Microsoft Learn : « secedit ».

---

### `auditpol`

#### Définition

Affiche et modifie la stratégie d'audit de sécurité : quels événements sont enregistrés dans le journal Sécurité.

#### Disponibilité

CMD et PowerShell. Externe (`auditpol.exe`). Droits administrateur.

#### Syntaxe

```bat
auditpol /get {/user[:<utilisateur>] | /category:<catégorie>[,...] | /subcategory:<sous-catégorie>[,...]} [/sd] [/r]
auditpol /set {/user[:<utilisateur>] ... | /category:<catégorie> | /subcategory:<sous-catégorie>} {/success:{enable | disable}} {/failure:{enable | disable}}
auditpol /list {/user | /category | /subcategory:<catégorie>} [/v] [/r]
auditpol /backup /file:<fichier>
auditpol /restore /file:<fichier>
auditpol /clear [/y]
auditpol /remove /user:<utilisateur> [/allusers]
```

#### Exemples

```bat
auditpol /get /category:*
auditpol /list /category
auditpol /get /subcategory:"Logon"
auditpol /set /subcategory:"Logon" /success:enable /failure:enable
auditpol /set /subcategory:"Process Creation" /success:enable
auditpol /backup /file:"%USERPROFILE%\Desktop\audit_avant.csv"
auditpol /restore /file:"%USERPROFILE%\Desktop\audit_avant.csv"
```

Les noms de catégories et de sous-catégories dépendent de la langue du système : utiliser `auditpol /list /subcategory:*` pour les connaître.

#### Résultats attendus

Pour chaque sous-catégorie : « Succès », « Échec », « Succès et échec », « Aucun audit ».

#### Événements utiles dans le journal Sécurité

| ID | Événement |
|---|---|
| 4624 | Ouverture de session réussie |
| 4625 | Échec d'ouverture de session |
| 4634 | Fermeture de session |
| 4672 | Privilèges spéciaux attribués |
| 4688 | Création de processus |
| 4720 | Compte utilisateur créé |
| 4726 | Compte utilisateur supprimé |
| 4732 | Membre ajouté à un groupe local |
| 1102 | Journal d'audit effacé |

#### Précautions

Activer l'audit d'actions très fréquentes (accès aux fichiers, création de processus) remplit rapidement le journal ; augmentez sa taille (`wevtutil sl Security /ms:<octets>`) et surveillez l'espace disque. L'audit enregistre des informations sur les utilisateurs : respectez les règles de confidentialité applicables.

#### Commandes associées

`wevtutil`, `eventvwr.msc`, `secedit`, `Get-WinEvent`.

#### Référence

Microsoft Learn : « auditpol ».

---

### `bcdedit` (aperçu sécurité et démarrage)

#### Définition

Affiche et modifie les données de configuration de démarrage (BCD) : entrées du menu de démarrage, options de démarrage, mode sans échec.

#### Disponibilité

CMD et PowerShell. Externe (`bcdedit.exe`). Droits administrateur. Dans PowerShell, les accolades doivent être protégées par des apostrophes : `bcdedit /set '{current}' ...`.

#### Syntaxe

```bat
bcdedit /enum [all | {<identifiant>}] [/v]
bcdedit /export <fichier>
bcdedit /import <fichier> [/clean]
bcdedit /set [{<identifiant>}] <option> <valeur>
bcdedit /deletevalue [{<identifiant>}] <option>
bcdedit /copy {<identifiant>} /d "<description>"
bcdedit /delete {<identifiant>} [/cleanup]
bcdedit /default {<identifiant>}
bcdedit /timeout <secondes>
bcdedit /displayorder {<identifiant>} [...] [/addfirst | /addlast | /remove]
```

#### Identifiants courants

| Identifiant | Signification |
|---|---|
| `{current}` | Entrée de démarrage en cours |
| `{default}` | Entrée de démarrage par défaut |
| `{bootmgr}` | Gestionnaire de démarrage |
| `{memdiag}` | Diagnostic de mémoire |
| `{ntldr}` | Ancien chargeur (versions précédentes) |

#### Exemples simples

```bat
bcdedit
bcdedit /enum all
bcdedit /v
```

#### Exemples intermédiaires

```bat
bcdedit /export "%USERPROFILE%\Desktop\bcd_sauvegarde"
bcdedit /timeout 10
bcdedit /set {current} description "Windows 11 Professionnel"
```

Redémarrer en mode sans échec au prochain démarrage :

```bat
bcdedit /set {current} safeboot minimal
bcdedit /set {current} safeboot network
bcdedit /deletevalue {current} safeboot
```

La dernière commande est indispensable pour revenir au démarrage normal.

#### Exemples avancés

```bat
bcdedit /copy {current} /d "Windows (essai)"
bcdedit /set {current} bootmenupolicy legacy
bcdedit /set {current} recoveryenabled no
bcdedit /import "%USERPROFILE%\Desktop\bcd_sauvegarde"
```

#### Résultats attendus

La liste « Gestionnaire de démarrage Windows » (`{bootmgr}`, chemin `\EFI\Microsoft\Boot\bootmgfw.efi`) et « Chargeur de démarrage Windows » (`{current}`, `winload.efi`, `systemroot \Windows`).

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Le magasin de données de configuration de démarrage est introuvable » | Mode BIOS ou partition EFI non accessible | Console administrateur ; réparer avec `bcdboot` depuis WinRE |
| « Le paramètre est incorrect » dans PowerShell | Accolades interprétées | Utiliser `'{current}'` |
| « Accès refusé » | Console non élevée | Administrateur |
| Le système redémarre toujours en sans échec | `safeboot` toujours défini | `bcdedit /deletevalue {current} safeboot` |

#### Précautions

Exportez toujours la configuration (`bcdedit /export`) avant de modifier. Une modification erronée peut empêcher Windows de démarrer. Ne supprimez pas `{current}` ou `{bootmgr}`. Certaines options (`nointegritychecks`, `testsigning`, `debug on`) réduisent la sécurité et sont à n'utiliser que pour des tests.

#### Commandes associées

`bcdboot`, `bootrec`, `msconfig`, `reagentc`, `diskpart`.

#### Référence

Microsoft Learn : « bcdedit ».

---

### Microsoft Defender en ligne de commande

Microsoft Defender s'administre surtout avec PowerShell. Un utilitaire CMD, `MpCmdRun.exe`, existe aussi.

#### `MpCmdRun.exe`

Emplacements : `%ProgramFiles%\Windows Defender\MpCmdRun.exe` ou le dossier `%ProgramData%\Microsoft\Windows Defender\Platform\<version>\MpCmdRun.exe` (version la plus récente).

| Besoin | Commande |
|---|---|
| Analyse rapide | `MpCmdRun.exe -Scan -ScanType 1` |
| Analyse complète | `MpCmdRun.exe -Scan -ScanType 2` |
| Analyse personnalisée | `MpCmdRun.exe -Scan -ScanType 3 -File "C:\Dossier"` |
| Mise à jour des signatures | `MpCmdRun.exe -SignatureUpdate` |
| Liste des éléments en quarantaine | `MpCmdRun.exe -Restore -ListAll` |
| Collecte des journaux de diagnostic | `MpCmdRun.exe -GetFiles` |

Dans CMD, il faut se placer dans le dossier ou citer le chemin complet entre guillemets :

```bat
"%ProgramFiles%\Windows Defender\MpCmdRun.exe" -Scan -ScanType 1
```

#### Cmdlets PowerShell

| Besoin | Commande PowerShell |
|---|---|
| État de Defender | `Get-MpComputerStatus` |
| Menaces détectées | `Get-MpThreat`, `Get-MpThreatDetection` |
| Préférences | `Get-MpPreference` |
| Modifier les préférences | `Set-MpPreference -DisableRealtimeMonitoring $false` |
| Analyse rapide | `Start-MpScan -ScanType QuickScan` |
| Mise à jour des signatures | `Update-MpSignature` |
| Ajouter une exclusion | `Add-MpPreference -ExclusionPath "C:\Outils"` |

Appel depuis CMD :

```bat
powershell -NoProfile -Command "Get-MpComputerStatus | Select-Object AMServiceEnabled,AntivirusEnabled,RealTimeProtectionEnabled,AntivirusSignatureLastUpdated | Format-List"
powershell -NoProfile -Command "Start-MpScan -ScanType QuickScan"
```

#### Précautions

La protection contre les falsifications (Tamper Protection) empêche la modification de plusieurs paramètres de Defender en ligne de commande. N'ajoutez des exclusions qu'avec prudence : une exclusion de dossier est un angle mort pour l'antivirus. Ne désactivez pas la protection en temps réel pour « faire marcher » un programme sans en avoir vérifié l'origine.

#### Référence

Microsoft Learn : « Microsoft Defender Antivirus command-line », « Defender cmdlets ».

---

### Bonnes pratiques de sécurité en ligne de commande

1. Travailler avec un compte standard, élever seulement pour une tâche (UAC activé).
2. Ne jamais passer un mot de passe en argument ; préférer `*`, `Read-Host -AsSecureString` ou un gestionnaire d'identifiants.
3. Appliquer le principe du moindre privilège pour les groupes (Administrateurs) et les permissions NTFS.
4. Exporter avant de modifier : `reg export`, `bcdedit /export`, `icacls /save`, `netsh advfirewall export`, `auditpol /backup`.
5. Garder BitLocker activé sur les portables, et sauvegarder la clé de récupération hors de la machine.
6. Maintenir Windows et Defender à jour ; activer le pare-feu sur les trois profils.
7. Désactiver les protocoles obsolètes (SMB1, NetBIOS, Telnet) quand ils ne sont pas nécessaires.
8. Journaliser et conserver les journaux de sécurité ; surveiller 4625, 4672, 4720, 4732, 1102.
9. Vérifier la provenance de tout script avant exécution ; ne pas contourner la stratégie d'exécution sans raison.
10. Tester les changements sur une machine virtuelle ou un poste pilote avant de les déployer.

## CMD : le registre Windows

### Objectifs d'apprentissage

- Comprendre la structure du registre : ruches, clés, valeurs, types.
- Lire, créer, modifier, supprimer, exporter et importer des clés avec `reg`.
- Sauvegarder et restaurer le registre ; charger la ruche d'un autre utilisateur ou d'un autre système.
- Mesurer les risques et appliquer les précautions.

### Structure du registre

Le registre est une base de données hiérarchique qui contient la configuration de Windows, des pilotes, des programmes et des utilisateurs.

| Ruche (abréviation) | Nom complet | Contenu |
|---|---|---|
| `HKLM` | `HKEY_LOCAL_MACHINE` | Configuration de l'ordinateur (matériel, système, logiciels) |
| `HKCU` | `HKEY_CURRENT_USER` | Paramètres de l'utilisateur connecté (lien vers `HKU\<SID>`) |
| `HKCR` | `HKEY_CLASSES_ROOT` | Associations de fichiers, objets COM (fusion de `HKLM\SOFTWARE\Classes` et `HKCU\SOFTWARE\Classes`) |
| `HKU` | `HKEY_USERS` | Profils de tous les utilisateurs chargés |
| `HKCC` | `HKEY_CURRENT_CONFIG` | Profil matériel courant |

#### Emplacement des fichiers de ruche

| Ruche | Fichier |
|---|---|
| `HKLM\SYSTEM` | `%SystemRoot%\System32\config\SYSTEM` |
| `HKLM\SOFTWARE` | `%SystemRoot%\System32\config\SOFTWARE` |
| `HKLM\SAM` | `%SystemRoot%\System32\config\SAM` |
| `HKLM\SECURITY` | `%SystemRoot%\System32\config\SECURITY` |
| `HKCU` d'un utilisateur | `C:\Users\<nom>\NTUSER.DAT` |
| Classes de l'utilisateur | `C:\Users\<nom>\AppData\Local\Microsoft\Windows\UsrClass.dat` |

#### Types de valeurs

| Type | Contenu |
|---|---|
| `REG_SZ` | Chaîne de caractères |
| `REG_EXPAND_SZ` | Chaîne avec variables d'environnement (`%SystemRoot%`) |
| `REG_MULTI_SZ` | Liste de chaînes |
| `REG_DWORD` | Entier 32 bits |
| `REG_QWORD` | Entier 64 bits |
| `REG_BINARY` | Données binaires |
| `REG_NONE` | Sans type |

#### Clés couramment consultées

| Chemin | Usage |
|---|---|
| `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion` | Version et édition de Windows |
| `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` | Programmes lancés à l'ouverture de session de l'utilisateur |
| `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run` | Programmes lancés pour tous les utilisateurs |
| `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall` | Logiciels installés (désinstallation) |
| `HKLM\SYSTEM\CurrentControlSet\Services` | Configuration des services et pilotes |
| `HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment` | Variables d'environnement système |
| `HKCU\Environment` | Variables d'environnement de l'utilisateur |
| `HKLM\SOFTWARE\Policies` et `HKCU\SOFTWARE\Policies` | Paramètres imposés par stratégie |

#### Affichage 32 et 64 bits

Sur Windows 64 bits, les applications 32 bits voient `HKLM\SOFTWARE\WOW6432Node` en lieu et place de `HKLM\SOFTWARE`. `reg` accepte `/reg:32` et `/reg:64` pour choisir la vue.

---

### `reg query`

#### Définition

Affiche les clés et valeurs du registre ; recherche dans le registre.

#### Disponibilité

CMD et PowerShell. Externe (`reg.exe`). Lecture : droits standards pour la plupart des clés ; certaines clés exigent les droits administrateur ou SYSTEM.

#### Syntaxe

```bat
reg query <clé> [/v <valeur> | /ve] [/s] [/se <séparateur>] [/f <donnée>] [/k] [/d] [/c] [/e] [/t <type>] [/z] [/reg:32 | /reg:64]
```

#### Paramètres

| Option | Effet |
|---|---|
| `/v <valeur>` | Valeur précise |
| `/ve` | Valeur par défaut de la clé (sans nom) |
| `/s` | Récursif (sous-clés) |
| `/f <motif>` | Recherche (jokers `*` et `?`) |
| `/k` | Recherche dans les noms de clés seulement |
| `/d` | Recherche dans les données seulement |
| `/c` | Respecte la casse |
| `/e` | Correspondance exacte |
| `/t <type>` | Filtre par type (`REG_SZ`, `REG_DWORD`...) |
| `/z` | Affiche le type numérique |

#### Exemples simples

```bat
reg query HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion
reg query "HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion" /v ProductName
reg query HKCU\Environment
```

#### Exemples intermédiaires

```bat
reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run"
reg query "HKCU\Software\Microsoft\Windows\CurrentVersion\Run"
reg query "HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion" /v CurrentBuild /v DisplayVersion
```

#### Exemples avancés

```bat
reg query HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall /s /v DisplayName
reg query HKLM\SOFTWARE /f "Chrome" /s /k
reg query HKCU /f "motdepasse" /s /d
reg query HKLM\SYSTEM\CurrentControlSet\Services\Spooler /v Start
```

#### Résultats attendus

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion
    ProductName    REG_SZ    Windows 10 Pro
```

Pour `Start` d'un service : `0x2` (automatique), `0x3` (manuel), `0x4` (désactivé).

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « ERREUR : le système n'a pas pu trouver la clé ou la valeur spécifiée » | Chemin ou nom incorrect | Vérifier avec `reg query` du parent |
| « Accès refusé » | Droits insuffisants | Console administrateur |
| Recherche très lente | `/s` sur `HKLM` entier | Restreindre la clé de départ |

#### Précautions

Aucune pour la lecture, mais une recherche dans toute la ruche peut être longue et générer des gigaoctets de sortie : rediriger vers un fichier.

#### Commandes associées

`Get-ItemProperty`, `Get-ChildItem HKLM:\`, `regedit`.

#### Référence

Microsoft Learn : « reg query ».

---

### `reg add`

#### Définition

Ajoute une clé ou une valeur ; modifie une valeur existante.

#### Disponibilité

CMD et PowerShell. Externe (`reg.exe`). `HKCU` : droits standards ; `HKLM` : droits administrateur.

#### Syntaxe

```bat
reg add <clé> [/v <valeur> | /ve] [/t <type>] [/s <séparateur>] [/d <données>] [/f] [/reg:32 | /reg:64]
```

#### Paramètres

| Option | Effet |
|---|---|
| `/v <nom>` | Nom de la valeur |
| `/ve` | Valeur par défaut (sans nom) |
| `/t <type>` | Type : `REG_SZ`, `REG_DWORD`, `REG_EXPAND_SZ`, `REG_MULTI_SZ`, `REG_BINARY`, `REG_QWORD`, `REG_NONE` |
| `/d <données>` | Données |
| `/s <car>` | Séparateur pour `REG_MULTI_SZ` (par défaut `\0`) |
| `/f` | Écrase sans confirmation |

#### Exemples simples

```bat
reg add "HKCU\Software\MonAppli" /v Theme /t REG_SZ /d "sombre"
reg add "HKCU\Software\MonAppli" /v Taille /t REG_DWORD /d 14
reg add "HKCU\Software\MonAppli"
```

#### Exemples intermédiaires

```bat
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v MonScript /t REG_SZ /d "\"C:\Scripts\demarrage.cmd\"" /f
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v HideFileExt /t REG_DWORD /d 0 /f
reg add "HKCU\Environment" /v PROJET /t REG_SZ /d "D:\Projets" /f
```

La deuxième commande affiche les extensions des fichiers connus dans l'Explorateur de fichiers (l'effet est visible après actualisation de l'Explorateur).

#### Exemples avancés

```bat
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate\AU" /v NoAutoUpdate /t REG_DWORD /d 1 /f
reg add "HKCU\Software\MonAppli" /v Liste /t REG_MULTI_SZ /s "|" /d "un|deux|trois"
reg add "HKCU\Software\MonAppli" /v Donnees /t REG_BINARY /d 0a1b2c3d
reg add "HKLM\SOFTWARE\MonLogiciel" /v Cle /t REG_SZ /d "valeur" /reg:64 /f
```

#### Résultats attendus

`L'opération a réussi.`

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Accès refusé » | `HKLM` sans élévation | Console administrateur |
| « ERREUR : syntaxe incorrecte » | Guillemets mal placés | Entourer les chemins avec espaces de guillemets, échapper les guillemets internes par `\"` |
| Valeur de type incorrect | `/t` omis (défaut `REG_SZ`) | Spécifier `/t` |
| Modification sans effet | Application qui lit à son démarrage | Redémarrer l'application, la session ou Windows |

#### Précautions

`/f` écrase une valeur existante sans confirmation. Exportez la clé avant : `reg export`. Ne modifiez pas les clés dont vous ne connaissez pas l'effet : certaines modifications empêchent le démarrage. Les stratégies sous `Policies` imposent un comportement : retirez-les pour revenir à l'état par défaut.

#### Commandes associées

`Set-ItemProperty`, `New-ItemProperty`, `regedit`, `setx`.

#### Référence

Microsoft Learn : « reg add ».

---

### `reg delete`

#### Définition

Supprime une clé ou une valeur.

#### Disponibilité

CMD et PowerShell. Externe (`reg.exe`). Mêmes droits que `reg add`.

#### Syntaxe

```bat
reg delete <clé> [/v <valeur> | /ve | /va] [/f] [/reg:32 | /reg:64]
```

| Option | Effet |
|---|---|
| `/v <nom>` | Supprime cette valeur |
| `/ve` | Supprime la valeur par défaut |
| `/va` | Supprime toutes les valeurs de la clé |
| `/f` | Sans confirmation |

#### Exemples

```bat
reg delete "HKCU\Software\Cours" /v Theme
reg delete "HKCU\Software\Cours" /va /f
reg delete "HKCU\Software\Cours" /f
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v MonScript /f
```

La dernière commande retire un programme du démarrage de la session.

#### Erreurs fréquentes

« ERREUR : le système n'a pas pu trouver la clé ou la valeur spécifiée » : déjà supprimée ou nom erroné. Dans un script, ajouter `2>nul`.

#### Précautions

La suppression d'une clé supprime toutes ses sous-clés : irréversible sans sauvegarde. Exportez toujours d'abord. Ne supprimez jamais une clé de niveau supérieur (`HKLM\SOFTWARE\Microsoft`, `HKLM\SYSTEM`, etc.).

#### Commandes associées

`Remove-ItemProperty`, `Remove-Item`.

#### Référence

Microsoft Learn : « reg delete ».

---

### `reg copy`, `reg export`, `reg import`, `reg save`, `reg restore`

#### Définition

| Commande | Rôle |
|---|---|
| `reg copy` | Copie une clé vers une autre |
| `reg export` | Exporte une clé et ses sous-clés dans un fichier texte `.reg` |
| `reg import` | Importe un fichier `.reg` |
| `reg save` | Enregistre une clé dans un fichier de ruche binaire |
| `reg restore` | Écrase une clé avec le contenu d'un fichier de ruche enregistré par `reg save` |

#### Syntaxe

```bat
reg copy <clé_source> <clé_destination> [/s] [/f]
reg export <clé> <fichier.reg> [/y] [/reg:32 | /reg:64]
reg import <fichier.reg> [/reg:32 | /reg:64]
reg save <clé> <fichier> [/y] [/reg:32 | /reg:64]
reg restore <clé> <fichier>
```

#### Exemples

```bat
reg copy "HKCU\Software\Cours" "HKCU\Software\Cours_copie" /s /f
reg export "HKCU\Software\Cours" "%USERPROFILE%\Desktop\cours.reg" /y
reg import "%USERPROFILE%\Desktop\cours.reg"
reg save HKCU\Software\Cours "%USERPROFILE%\Desktop\cours.hiv" /y
reg restore HKCU\Software\Cours "%USERPROFILE%\Desktop\cours.hiv"
```

#### Format d'un fichier `.reg`

```
Windows Registry Editor Version 5.00

[HKEY_CURRENT_USER\Software\Cours]
"Theme"="sombre"
"Taille"=dword:0000000e
"Liste"=hex(7):75,00,6e,00,00,00,00,00

[-HKEY_CURRENT_USER\Software\Ancien]
"ValeurASupprimer"=-
```

`[-clé]` supprime la clé à l'importation ; `"valeur"=-` supprime une valeur. Un double-clic sur un fichier `.reg` (ou `regedit /s fichier.reg`) l'importe : n'importez jamais un `.reg` d'origine inconnue.

#### Différences

`reg export` produit un fichier texte lisible et modifiable ; `reg save` produit un fichier binaire qui ne conserve pas toujours les permissions de la même façon, et `reg restore` remplace la clé (supprime les valeurs absentes du fichier), nécessite des droits élevés, et ne peut pas écraser une clé en cours d'utilisation.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Accès refusé » en importation | Droits | Console administrateur |
| « Impossible d'importer : le fichier spécifié n'est pas un script de Registre » | En-tête incorrect ou mauvais encodage | Ligne `Windows Registry Editor Version 5.00` et encodage UTF-16 LE (par défaut pour `reg export`) |
| `reg restore` échoue (« le processus ne peut pas accéder au fichier ») | Clé en cours d'utilisation | Redémarrer ou charger en `reg load` depuis un autre système |

#### Précautions

Importer un `.reg` modifie le registre immédiatement et sans confirmation en mode silencieux. Avant d'appliquer une modification, exportez la clé : l'import du fichier d'origine la rétablit.

#### Commandes associées

`regedit /e`, `Export-Clixml`, point de restauration (`Checkpoint-Computer`).

#### Référence

Microsoft Learn : « reg export », « reg import », « reg copy », « reg save », « reg restore ».

---

### `reg compare`

#### Définition

Compare deux clés ou deux valeurs du registre.

#### Syntaxe

```bat
reg compare <clé1> <clé2> [/v <valeur> | /ve] [{/oa | /od | /os | /on}] [/s]
```

| Option | Effet |
|---|---|
| `/oa` | Affiche toutes les différences et correspondances |
| `/od` | Affiche seulement les différences (par défaut) |
| `/os` | Affiche seulement les correspondances |
| `/on` | N'affiche rien |
| `/s` | Compare récursivement |

Les codes de retour : 0 identiques, 1 erreur, 2 différences.

#### Exemples

```bat
reg compare "HKCU\Software\Cours" "HKCU\Software\Cours_copie" /s /oa
reg compare HKLM\SOFTWARE\MonLogiciel HKCU\Software\MonLogiciel /s /od
reg compare "HKCU\Software\Cours" "HKCU\Software\Cours_copie" /s /on && echo Identiques
```

#### Référence

Microsoft Learn : « reg compare ».

---

### `reg load` et `reg unload`

#### Définition

`reg load` charge un fichier de ruche (par exemple `NTUSER.DAT` d'un utilisateur hors session, ou la ruche d'un système hors ligne) sous une clé temporaire de `HKLM` ou `HKU`. `reg unload` la décharge.

#### Disponibilité

CMD et PowerShell. Externe (`reg.exe`). Droits administrateur.

#### Syntaxe

```bat
reg load <HKLM\<nom> | HKU\<nom>> <fichier>
reg unload <HKLM\<nom> | HKU\<nom>>
```

#### Exemples

Modifier le profil d'un utilisateur qui n'est pas connecté :

```bat
reg load HKU\Temp "C:\Users\alice\NTUSER.DAT"
reg query HKU\Temp\Software\Microsoft\Windows\CurrentVersion\Run
reg add HKU\Temp\Software\Cours /v Valeur /t REG_SZ /d "test" /f
reg unload HKU\Temp
```

Lire le registre d'un Windows hors ligne (disque monté en `E:`) :

```bat
reg load HKLM\Hors_SYSTEM E:\Windows\System32\config\SYSTEM
reg query HKLM\Hors_SYSTEM\Select
reg unload HKLM\Hors_SYSTEM
```

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Le processus ne peut pas accéder au fichier car il est utilisé » | L'utilisateur est connecté | Fermer sa session |
| `reg unload` échoue (« Accès refusé ») | Un handle reste ouvert (console positionnée dans la clé, regedit ouvert) | Fermer `regedit`, quitter la clé ; `gc` ou redémarrer l'invite |
| Ruche qui reste chargée | Oubli de `reg unload` | Décharger avant de quitter |

#### Précautions

Toujours décharger la ruche après modification : une ruche chargée verrouille le fichier et empêche l'utilisateur de se connecter correctement. Faire une copie de `NTUSER.DAT` avant toute modification.

#### Commandes associées

`regedit` (menu Fichier, Charger la ruche), `diskpart`.

#### Référence

Microsoft Learn : « reg load », « reg unload ».

---

### `reg flags`, `regedit` et autres outils

| Outil | Usage |
|---|---|
| `reg flags` | Affiche ou définit les indicateurs de redirection WOW64 d'une clé |
| `regedit` | Éditeur graphique du registre |
| `regedit /s <fichier.reg>` | Importe en mode silencieux |
| `regedit /e <fichier> [<clé>]` | Exporte (ancienne syntaxe) |
| `regedt32` | Redirige vers `regedit` |
| `reg.exe` | Outil CLI utilisé dans tout ce chapitre |
| PowerShell | Lecteurs `HKLM:` et `HKCU:` : `Get-ItemProperty`, `Set-ItemProperty`, `New-Item` |

#### Raccourcis de `regedit`

`Ctrl + F` recherche ; `F3` suivant ; `Ctrl + C` copie le nom de clé (clic droit, « Copier le nom de la clé ») ; la barre d'adresse accepte un chemin complet.

#### Bonnes pratiques de modification du registre

1. Créer un point de restauration (`Checkpoint-Computer` en PowerShell administrateur) avant une modification importante.
2. Exporter la clé concernée avec `reg export`.
3. Modifier une seule valeur à la fois et tester.
4. Documenter la modification (clé, valeur, ancienne et nouvelle donnée).
5. Préférer les outils officiels (stratégie de groupe, paramètres, commandes dédiées) quand ils existent.
6. Ne jamais appliquer un `.reg` trouvé sur Internet sans le lire.
7. Ne jamais supprimer des clés de niveau supérieur.

## CMD : diagnostic et réparation

### Objectifs d'apprentissage

- Identifier les composants et les informations système.
- Vérifier et réparer les fichiers système avec `sfc` et `DISM`.
- Analyser les journaux d'événements.
- Gérer l'alimentation et les pilotes.
- Diagnostiquer et réparer le démarrage.
- Gérer les sauvegardes et les points de restauration.

### Démarche de dépannage

| Étape | Action |
|---|---|
| 1. Décrire | Quel symptôme ? Depuis quand ? Qu'est-ce qui a changé (mise à jour, pilote, logiciel) ? |
| 2. Reproduire | Le problème est-il reproductible ? Affecte-t-il un seul utilisateur ou tous ? |
| 3. Consulter les journaux | `wevtutil`, `eventvwr.msc`, `CBS.log`, `dism.log` |
| 4. Isoler | Mode sans échec, démarrage minimal (`msconfig`), nouveau profil, autre machine |
| 5. Hypothèse et test | Modifier une seule chose à la fois |
| 6. Réparer | Du moins intrusif au plus intrusif : redémarrer, arrêter un service, réparer les fichiers système, restaurer, réinitialiser |
| 7. Documenter | Noter la cause et la solution |

### Ordre recommandé pour réparer Windows

```bat
DISM /Online /Cleanup-Image /RestoreHealth
sfc /scannow
chkdsk C: /scan
```

On exécute `DISM` d'abord pour réparer le magasin de composants dont `sfc` se sert comme source, puis `sfc`, puis un contrôle du volume. Redémarrer après chaque étape qui l'exige.

---

### `sfc`

#### Définition

System File Checker : vérifie l'intégrité des fichiers système protégés et remplace les fichiers corrompus par la version du magasin de composants.

#### Disponibilité

CMD et PowerShell. Externe (`sfc.exe`). Droits administrateur.

#### Syntaxe

```bat
sfc [/scannow] [/verifyonly] [/scanfile=<fichier>] [/verifyfile=<fichier>] [/offbootdir=<dossier_racine>] [/offwindir=<dossier_windows>] [/offlogfile=<fichier>]
```

#### Paramètres

| Option | Effet |
|---|---|
| `/scannow` | Analyse tous les fichiers protégés et répare |
| `/verifyonly` | Analyse sans réparer |
| `/scanfile=<fichier>` | Analyse et répare un fichier |
| `/verifyfile=<fichier>` | Vérifie un fichier sans le réparer |
| `/offbootdir`, `/offwindir` | Répare une installation hors ligne (depuis WinRE) |
| `/offlogfile` | Journal pour la réparation hors ligne |

#### Exemples

```bat
sfc /scannow
sfc /verifyonly
sfc /scanfile=C:\Windows\System32\kernel32.dll
sfc /scannow /offbootdir=C:\ /offwindir=C:\Windows
```

#### Résultats attendus

| Message | Signification |
|---|---|
| « La protection des ressources Windows n'a trouvé aucune violation d'intégrité. » | Aucun fichier corrompu |
| « La protection des ressources Windows a trouvé des fichiers endommagés et les a correctement réparés. » | Réparation réussie |
| « La protection des ressources Windows a trouvé des fichiers endommagés mais n'a pas pu en réparer certains. » | Réparation impossible : exécuter `DISM /RestoreHealth` puis relancer `sfc` |
| « La protection des ressources Windows n'a pas pu effectuer l'opération demandée. » | Service non démarré, droits, ou besoin d'exécuter en mode sans échec |

#### Journal

Les détails figurent dans `%windir%\Logs\CBS\CBS.log`. Pour extraire les lignes de `sfc` :

```bat
findstr /c:"[SR]" "%windir%\Logs\CBS\CBS.log" > "%USERPROFILE%\Desktop\sfc_details.txt"
```

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Vous devez être administrateur » | Console non élevée | Console administrateur |
| Analyse bloquée à un pourcentage | Disque lent ou défaillant | Patienter ; vérifier le disque avec `chkdsk` |
| Échec répété | Magasin de composants endommagé | `DISM /Online /Cleanup-Image /RestoreHealth` |

#### Précautions

L'analyse dure plusieurs minutes ; ne l'interrompez pas. `sfc` ne répare que les fichiers protégés de Windows, pas les fichiers personnels ni ceux des applications.

#### Commandes associées

`DISM`, `chkdsk`, `Repair-WindowsImage`.

#### Référence

Microsoft Learn : « sfc ».

---

### `DISM`

#### Définition

Deployment Image Servicing and Management : gère les images Windows (en ligne ou hors ligne) ; répare le magasin de composants, active ou désactive des fonctionnalités, ajoute des pilotes, gère les packages.

#### Disponibilité

CMD et PowerShell. Externe (`dism.exe`). Droits administrateur. Les cmdlets PowerShell correspondantes : `Repair-WindowsImage`, `Get-WindowsOptionalFeature`, `Enable-WindowsOptionalFeature`.

#### Syntaxe générale

```bat
DISM /Online | /Image:<chemin> <commande> [<options>]
```

`/Online` agit sur le système en cours ; `/Image:<dossier>` sur une image montée.

#### Commandes principales (en ligne)

| Commande | Effet |
|---|---|
| `/Online /Cleanup-Image /CheckHealth` | Vérifie rapidement si une corruption est signalée |
| `/Online /Cleanup-Image /ScanHealth` | Analyse approfondie du magasin de composants (sans réparer) |
| `/Online /Cleanup-Image /RestoreHealth` | Analyse et répare ; télécharge les fichiers depuis Windows Update ou une source |
| `/Online /Cleanup-Image /RestoreHealth /Source:<source> /LimitAccess` | Répare depuis une source locale (`WIM:` ou `ESD:`), sans Windows Update |
| `/Online /Cleanup-Image /AnalyzeComponentStore` | Taille et état du magasin de composants |
| `/Online /Cleanup-Image /StartComponentCleanup` | Nettoie les anciennes versions de composants |
| `/Online /Cleanup-Image /StartComponentCleanup /ResetBase` | Nettoyage plus agressif (les mises à jour installées ne pourront plus être désinstallées) |
| `/Online /Get-Features [/Format:Table]` | Liste des fonctionnalités Windows |
| `/Online /Enable-Feature /FeatureName:<nom> [/All] [/NoRestart]` | Active une fonctionnalité |
| `/Online /Disable-Feature /FeatureName:<nom>` | Désactive |
| `/Online /Get-Packages` | Packages installés |
| `/Online /Get-Drivers [/All]` | Pilotes tiers (ou tous) |
| `/Online /Add-Driver /Driver:<chemin> [/Recurse]` | Ajoute un pilote |
| `/Online /Get-CurrentEdition`, `/Get-TargetEditions`, `/Set-Edition:<édition>` | Édition de Windows |
| `/Get-WimInfo /WimFile:<fichier>` | Informations sur une image WIM |
| `/Mount-Image`, `/Unmount-Image`, `/Capture-Image`, `/Apply-Image` | Gestion d'images (déploiement) |

#### Exemples simples

```bat
DISM /Online /Cleanup-Image /CheckHealth
DISM /Online /Cleanup-Image /ScanHealth
DISM /Online /Cleanup-Image /RestoreHealth
```

#### Exemples intermédiaires

```bat
DISM /Online /Cleanup-Image /AnalyzeComponentStore
DISM /Online /Cleanup-Image /StartComponentCleanup
DISM /Online /Get-Features /Format:Table
DISM /Online /Enable-Feature /FeatureName:NetFx3 /All
DISM /Online /Enable-Feature /FeatureName:Microsoft-Windows-Subsystem-Linux /All /NoRestart
```

#### Exemples avancés

Réparation depuis une image Windows (ISO montée en lecteur `E:`) sans accès à Windows Update :

```bat
DISM /Get-WimInfo /WimFile:E:\sources\install.wim
DISM /Online /Cleanup-Image /RestoreHealth /Source:WIM:E:\sources\install.wim:1 /LimitAccess
```

Si le fichier est `install.esd`, utiliser `/Source:ESD:E:\sources\install.esd:1`. L'indice (`:1`) doit correspondre à l'édition installée (voir `Get-WimInfo`).

```bat
DISM /Online /Get-Drivers /All /Format:Table > pilotes.txt
DISM /Online /Cleanup-Image /StartComponentCleanup /ResetBase
```

#### Résultats attendus

`[===== 100.0% =====] ... L'opération de restauration a réussi. L'opération a réussi.` `CheckHealth` : « Aucune altération du magasin de composants détectée » ou « Le magasin de composants est réparable ».

#### Journal

`%windir%\Logs\DISM\dism.log`.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Erreur 87 : le paramètre est incorrect | Syntaxe erronée | Vérifier `/Online /Cleanup-Image /...` |
| Erreur 740 : élévation requise | Console non élevée | Administrateur |
| Erreur 0x800f081f : les fichiers sources introuvables | Pas d'accès à Windows Update ou source invalide | Utiliser `/Source` avec une ISO de la même version et la même édition, `/LimitAccess` |
| Erreur 0x800f0906 | Téléchargement impossible | Vérifier connexion, proxy, ou utiliser une source locale |
| Blocage à 20 % ou 62,3 % | Normal : l'étape peut paraître gelée | Patienter, ne pas interrompre |
| Erreur 50 : DISM ne prend pas en charge cette opération | Utilisé depuis WinPE ou avec une cible hors ligne | Adapter les paramètres |

#### Précautions

`/ResetBase` est irréversible pour les mises à jour installées. L'image source doit correspondre à la version, la langue et l'édition de Windows. Ne coupez pas l'alimentation pendant l'opération.

#### Commandes associées

`sfc`, `Repair-WindowsImage`, `winget`, `Get-WindowsOptionalFeature`.

#### Référence

Microsoft Learn : « DISM », « DISM image management command-line options ».

---

### `powercfg`

#### Définition

Gère les paramètres d'alimentation : modes, veille, hibernation, batterie, diagnostics énergétiques.

#### Disponibilité

CMD et PowerShell. Externe (`powercfg.exe`). Rapports `/energy`, `/sleepstudy` : droits administrateur.

#### Syntaxe et commandes principales

| Commande | Effet |
|---|---|
| `powercfg /list` | Liste les modes d'alimentation (GUID) |
| `powercfg /getactivescheme` | Mode actif |
| `powercfg /setactive <GUID>` | Active un mode |
| `powercfg /query [<GUID>]` | Détail des paramètres |
| `powercfg /change <paramètre> <minutes>` | Réglage rapide (`monitor-timeout-ac`, `standby-timeout-dc`, `disk-timeout-ac`, `hibernate-timeout-ac`) |
| `powercfg /duplicatescheme <GUID>` | Duplique un mode |
| `powercfg /hibernate on` ou `/h off` | Active ou désactive l'hibernation et le fichier `hiberfil.sys` |
| `powercfg /a` | États de veille disponibles et raisons d'indisponibilité |
| `powercfg /energy [/output <fichier>] [/duration <s>]` | Rapport d'efficacité énergétique (60 secondes par défaut) |
| `powercfg /batteryreport [/output <fichier>]` | Rapport de batterie HTML |
| `powercfg /sleepstudy [/output <fichier>]` | Rapport de veille moderne |
| `powercfg /requests` | Programmes et pilotes qui empêchent la veille |
| `powercfg /lastwake` | Dernier événement de réveil |
| `powercfg /devicequery wake_armed` | Périphériques pouvant réveiller le poste |
| `powercfg /deviceenablewake <périphérique>`, `/devicedisablewake` | Autorise ou interdit un réveil |
| `powercfg /restoredefaultschemes` | Restaure les modes par défaut |

#### Exemples

```bat
powercfg /list
powercfg /getactivescheme
powercfg /a
powercfg /requests
powercfg /change standby-timeout-ac 30
powercfg /change monitor-timeout-dc 5
powercfg /h off
powercfg /batteryreport /output "%USERPROFILE%\Desktop\batterie.html"
powercfg /energy /output "%USERPROFILE%\Desktop\energie.html"
powercfg /devicequery wake_armed
```

Pour mettre le mode « Performances élevées » (GUID classique) :

```bat
powercfg /setactive 8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c
```

Si ce mode est masqué, le recréer : `powercfg /duplicatescheme 8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c`.

#### Interprétation

Le rapport de batterie indique la capacité d'origine (« Design capacity ») et la capacité actuelle à pleine charge (« Full charge capacity ») ; un écart important traduit l'usure. `powercfg /requests` aide à comprendre pourquoi un PC ne se met pas en veille.

#### Erreurs fréquentes

« L'hibernation n'est pas disponible » : désactivée (`/h on` pour l'activer), micrologiciel ou pilote graphique incompatible ; vérifier `powercfg /a`.

#### Précautions

Désactiver l'hibernation désactive aussi le démarrage rapide. Garder le mode d'alimentation équilibré sur un portable.

#### Commandes associées

`shutdown /h`, `msconfig`, `Get-CimInstance Win32_Battery`.

#### Référence

Microsoft Learn : « powercfg command-line options ».

---

### `wevtutil`

#### Définition

Interroge, exporte, archive, efface et configure les journaux d'événements Windows.

#### Disponibilité

CMD et PowerShell. Externe (`wevtutil.exe`). Lecture du journal Sécurité et effacement : droits administrateur. PowerShell : `Get-WinEvent`, `Get-EventLog` (ancien), `Clear-EventLog`.

#### Syntaxe

```bat
wevtutil el
wevtutil gl <journal>
wevtutil qe <journal> [/c:<nombre>] [/rd:{true | false}] [/f:{xml | text | renderedxml}] [/q:<requête XPath>] [/e:<racine>]
wevtutil epl <journal> <fichier.evtx> [/q:<requête>]
wevtutil sl <journal> [/ms:<octets>] [/e:{true | false}] [/rt:{true | false}]
wevtutil cl <journal> [/bu:<fichier.evtx>]
wevtutil gli <journal>
```

#### Journaux courants

`Application`, `System`, `Security`, `Setup`, `Microsoft-Windows-PowerShell/Operational`, `Microsoft-Windows-TaskScheduler/Operational`, `Microsoft-Windows-WindowsUpdateClient/Operational`.

#### Exemples simples

```bat
wevtutil el
wevtutil qe System /c:10 /rd:true /f:text
wevtutil qe Application /c:5 /rd:true /f:text
```

`/rd:true` renvoie les événements les plus récents en premier.

#### Exemples intermédiaires

```bat
wevtutil qe System /q:"*[System[(Level=1 or Level=2)]]" /c:20 /rd:true /f:text
wevtutil qe System /q:"*[System[Provider[@Name='Microsoft-Windows-Kernel-Power'] and (EventID=41)]]" /c:5 /rd:true /f:text
wevtutil qe Security /q:"*[System[(EventID=4625)]]" /c:10 /rd:true /f:text
```

Niveaux : 1 critique, 2 erreur, 3 avertissement, 4 information.

#### Exemples avancés

```bat
wevtutil qe System /q:"*[System[TimeCreated[timediff(@SystemTime) <= 86400000]]]" /rd:true /f:text > erreurs_24h.txt
wevtutil epl System "%USERPROFILE%\Desktop\System_sauvegarde.evtx"
wevtutil sl Security /ms:268435456
wevtutil gli System
wevtutil cl Application /bu:"%USERPROFILE%\Desktop\Application_avant_effacement.evtx"
```

La valeur `86400000` correspond à 24 heures en millisecondes ; `/ms:268435456` fixe la taille maximale à 256 Mo.

#### Événements fréquents

| Journal | ID | Signification |
|---|---|---|
| System | 41 | Kernel-Power : arrêt inattendu (coupure, plantage, bouton) |
| System | 1001 | Rapport d'erreur / BugCheck (écran bleu) |
| System | 6005, 6006 | Démarrage et arrêt du journal d'événements |
| System | 6008 | Arrêt inattendu précédent |
| System | 7000, 7001, 7009, 7031, 7034 | Problèmes de démarrage ou plantage d'un service |
| System | 7036 | Un service est passé à l'état « en cours » ou « arrêté » |
| System | 1074 | Arrêt ou redémarrage initié par un processus ou un utilisateur |
| System | 55, 98, 129, 153 | Erreurs de disque, de système de fichiers ou de contrôleur |
| Application | 1000, 1001 | Plantage d'application |
| Security | 4624, 4625 | Ouvertures de session réussies, échecs |
| Security | 1102 | Journal d'audit effacé |

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Accès refusé » | Journal Sécurité sans droits | Console administrateur |
| « La requête n'est pas valide » | XPath mal formé | Respecter la syntaxe `*[System[...]]` ; guillemets |
| Sortie illisible | Format XML par défaut | Ajouter `/f:text` |

#### Précautions

`wevtutil cl` efface les événements : sauvegardez d'abord (`/bu`). L'effacement du journal Sécurité est lui-même enregistré (événement 1102) et peut être interprété comme une tentative de dissimulation.

#### Commandes associées

`Get-WinEvent`, `eventvwr.msc`, `auditpol`, `logman`.

#### Référence

Microsoft Learn : « wevtutil ».

---

### `driverquery` et `pnputil`

#### `driverquery`

Affiche la liste des pilotes de périphériques installés.

```bat
driverquery [/s <ordinateur>] [/fo {TABLE | LIST | CSV}] [/nh] [/si] [/v]
```

| Option | Effet |
|---|---|
| `/v` | Détaillé (état, type de démarrage, chemin) |
| `/si` | Informations de signature (signé ou non) |
| `/fo csv` | Format CSV |
| `/nh` | Sans en-tête |

```bat
driverquery
driverquery /v /fo csv > pilotes.csv
driverquery /si | findstr /i "FALSE"
```

La dernière commande liste les pilotes non signés, un signal à examiner.

#### `pnputil`

Gère les packages de pilotes du magasin et les périphériques Plug and Play. Droits administrateur.

| Besoin | Commande |
|---|---|
| Lister les pilotes tiers | `pnputil /enum-drivers` |
| Lister les périphériques | `pnputil /enum-devices /connected` |
| Ajouter et installer un pilote | `pnputil /add-driver "C:\Pilotes\carte.inf" /install` |
| Ajouter récursivement | `pnputil /add-driver "C:\Pilotes\*.inf" /subdirs /install` |
| Supprimer un pilote du magasin | `pnputil /delete-driver oem12.inf /uninstall` |
| Forcer la suppression | `pnputil /delete-driver oem12.inf /uninstall /force` |
| Exporter un pilote | `pnputil /export-driver oem12.inf "C:\Sauvegarde"` |
| Exporter tous les pilotes tiers | `pnputil /export-driver * "C:\Sauvegarde"` |
| Détecter les nouveaux matériels | `pnputil /scan-devices` |
| Désactiver, activer un périphérique | `pnputil /disable-device "<ID>"`, `/enable-device "<ID>"` |
| Redémarrer un périphérique | `pnputil /restart-device "<ID>"` |

Les options `-a`, `-d`, `-e` des anciennes versions sont remplacées par les formes ci-dessus.

#### Précautions

Supprimer un pilote de carte réseau ou de stockage sans disposer d'un pilote de remplacement peut couper l'accès au réseau ou au disque. `/force` supprime même un pilote en cours d'utilisation.

#### Outils associés

`devcon` n'est pas natif : il fait partie du Windows Driver Kit (WDK). `sigverif` vérifie la signature des fichiers. `msinfo32` affiche aussi les pilotes. `PowerShell` : `Get-WindowsDriver -Online`, `Get-PnpDevice`.

#### Référence

Microsoft Learn : « driverquery », « pnputil ».

---

### `bcdboot`, `bootrec`, `reagentc` : démarrage et environnement de récupération

#### `bcdboot`

Crée ou répare les fichiers de démarrage système à partir d'une installation Windows.

```bat
bcdboot <source_windows> [/s <lettre_partition_système>] [/f {UEFI | BIOS | ALL}] [/l <langue>] [/v] [/m [<identifiant>]]
```

```bat
bcdboot C:\Windows
bcdboot C:\Windows /s S: /f UEFI
```

Depuis WinRE ou un support d'installation : attribuer une lettre à la partition système EFI avec `diskpart` (`select disk 0`, `list volume`, `select volume <n>` de la partition EFI en FAT32, `assign letter=S`), puis `bcdboot C:\Windows /s S: /f UEFI`.

#### `bootrec`

Répare l'enregistrement de démarrage. Disponible uniquement dans l'environnement de récupération Windows (WinRE) ou depuis un support d'installation (Dépannage, Options avancées, Invite de commandes).

| Commande | Effet |
|---|---|
| `bootrec /scanos` | Recherche les installations Windows |
| `bootrec /rebuildbcd` | Reconstruit la BCD |
| `bootrec /fixmbr` | Écrit un nouveau secteur de démarrage principal (disques MBR) |
| `bootrec /fixboot` | Écrit un nouveau secteur de démarrage système (peut échouer sur disque UEFI : voir `bcdboot`) |

Séquence usuelle pour un disque MBR :

```bat
bootrec /fixmbr
bootrec /fixboot
bootrec /scanos
bootrec /rebuildbcd
```

Pour un disque GPT en UEFI, privilégier la recréation des fichiers de démarrage avec `bcdboot` sur la partition EFI.

#### `reagentc`

Configure l'environnement de récupération Windows (WinRE).

```bat
reagentc /info
reagentc /enable
reagentc /disable
reagentc /setreimage /path <chemin>
reagentc /boottore
```

`reagentc /info` indique si WinRE est activé et l'emplacement de l'image `winre.wim`. `reagentc /boottore` fait redémarrer l'ordinateur dans WinRE au prochain démarrage.

#### Précautions

Les outils de démarrage agissent sur la partition système : identifiez le bon disque avant, et sauvegardez la BCD (`bcdedit /export`). Sur un disque chiffré par BitLocker, la clé de récupération est nécessaire pour accéder au volume depuis WinRE.

#### Référence

Microsoft Learn : « bcdboot », « bootrec », « reagentc ».

---

### Sauvegarde et restauration : `wbadmin`, `vssadmin`, `diskshadow`

#### `wbadmin`

Sauvegarde et restauration en ligne de commande (fonctionnalité Sauvegarde Windows héritée ; présente sur Windows Server et sur les postes Windows 10 et 11 dans leur version « Sauvegarde et restauration (Windows 7) »).

```bat
wbadmin get versions
wbadmin get items -version:<version>
wbadmin start backup -backupTarget:E: -include:C: -allCritical -quiet
wbadmin start backup -backupTarget:\\SERVEUR\Sauvegardes -include:C:,D: -quiet
wbadmin start systemstatebackup -backupTarget:E:
wbadmin start recovery -version:<version> -itemType:File -items:C:\Donnees -recoveryTarget:D:\Restauration -recursive
wbadmin delete backup -keepVersions:3
```

#### `vssadmin`

Gère le service de clichés instantanés (VSS) : points de restauration, versions précédentes.

```bat
vssadmin list shadows
vssadmin list shadowstorage
vssadmin list writers
vssadmin list providers
vssadmin resize shadowstorage /for=C: /on=C: /maxsize=10GB
vssadmin delete shadows /for=C: /oldest
```

`vssadmin create shadow /for=C:` n'est disponible que sur Windows Server ; sur un poste, créer un point de restauration avec PowerShell (`Checkpoint-Computer`).

#### `diskshadow`

Outil avancé de gestion des clichés instantanés (scripts de sauvegarde, exposition de clichés). Natif sur Windows Server ; absent d'un poste client standard.

#### Précautions

`vssadmin delete shadows /all` supprime tous les points de restauration : à ne pas faire sans raison ; de nombreux logiciels malveillants (rançongiciels) emploient cette commande pour empêcher la récupération, ce qui en fait un indicateur d'alerte dans les journaux. Testez toujours une restauration avant d'en avoir besoin.

#### Références

Microsoft Learn : « wbadmin », « vssadmin », « diskshadow ».

---

### Outils d'information et de maintenance

| Outil | Usage | Exemple |
|---|---|---|
| `winver` | Fenêtre de version de Windows | `winver` |
| `msinfo32` | Informations système (matériel, logiciels, pilotes) | `msinfo32 /report "%USERPROFILE%\Desktop\msinfo.txt"` ; `msinfo32 /nfo fichier.nfo` |
| `dxdiag` | Diagnostic DirectX, graphique, audio | `dxdiag /t "%USERPROFILE%\Desktop\dxdiag.txt"` |
| `systeminfo` | Configuration (la catégorie [Administration du système avec CMD](#administration-du-système-avec-cmd)) | `systeminfo > systeme.txt` |
| `perfmon` | Moniteur de performances | `perfmon /report` (rapport de diagnostic système de 60 secondes) |
| `resmon` | Moniteur de ressources | `resmon` |
| `taskmgr` | Gestionnaire des tâches | `taskmgr` |
| `lodctr` | Compteurs de performance | `lodctr /R` reconstruit les compteurs corrompus ; `lodctr /Q` liste |
| `relodctr` | Recharge les compteurs | `relodctr <fichier>` |
| `wsreset` | Réinitialise le cache du Microsoft Store | `wsreset` |
| `cleanmgr` | Nettoyage de disque | `cleanmgr /d C:` ; `cleanmgr /sageset:1` puis `cleanmgr /sagerun:1` ; `cleanmgr /verylowdisk` |
| `msconfig` | Configuration du système (démarrage sélectif, mode sans échec) | `msconfig` |
| `sigverif` | Vérification de la signature des fichiers | `sigverif` |
| `mdsched` | Diagnostic de la mémoire | `mdsched` (redémarre pour tester) |
| `Windows Terminal` | Terminal moderne multi-onglets | `wt`, `wt -p "PowerShell"`, `wt new-tab cmd ; split-pane powershell` |

#### `perfmon /report`

Produit un rapport de 60 secondes sur l'état du système : ressources, matériel, configuration. Droits administrateur.

#### Windows Terminal

`wt` est un terminal installé par défaut avec Windows 11 (version 22H2 et suivantes) ; il peut être installé avec `winget install Microsoft.WindowsTerminal`. Raccourcis courants : `Ctrl + Maj + T` nouvel onglet, `Ctrl + Maj + P` palette de commandes, `Alt + Maj + +` division verticale.

## CMD : installation, mises à jour et gestion des logiciels

### Objectifs d'apprentissage

- Distinguer les gestionnaires de paquets natifs et externes.
- Installer, mettre à jour, désinstaller et inventorier des logiciels avec `winget`.
- Utiliser `msiexec` pour les installations MSI, en mode silencieux et journalisé.
- Connaître les options de silence des installateurs `.exe` courants.
- Automatiser le déploiement d'un poste avec des scripts.

### Panorama des méthodes d'installation

| Méthode | Origine | Remarques |
|---|---|---|
| `winget` | Natif (composant « Programme d'installation d'application ») | Windows 10 1809 et suivants, Windows 11, Windows Server 2025 ; peut manquer sur une installation neuve non mise à jour du Store |
| `msiexec` | Natif | Packages MSI ; installation silencieuse et journalisée |
| Installateurs `.exe` | Fournis par l'éditeur | Options de silence variables selon le moteur (Inno Setup, NSIS, InstallShield, WiX Burn) |
| MSIX et AppX | Natif | `Add-AppxPackage`, `Get-AppxPackage` (PowerShell) |
| Microsoft Store | Natif | Passe par `winget` avec la source `msstore` |
| Chocolatey (`choco`) | Externe, communautaire | À installer ; sources et paquets tiers |
| Scoop (`scoop`) | Externe, communautaire | À installer ; installe sans droits administrateur dans le profil utilisateur |
| `DISM` | Natif | Fonctionnalités Windows, pilotes, packages système (la catégorie [Sécurité, registre, diagnostic et outils avancés avec CMD](#sécurité-registre-diagnostic-et-outils-avancés-avec-cmd)) |
| Applets du Panneau de configuration | Natif | `appwiz.cpl` (programmes et fonctionnalités), `optionalfeatures` (fonctionnalités Windows) |

### Vérifier la présence de `winget`

```bat
where winget
winget --version
winget --info
```

Si `winget` est introuvable : installer ou mettre à jour « Programme d'installation d'application » (App Installer) depuis le Microsoft Store, ou télécharger le paquet depuis la page officielle du projet `microsoft/winget-cli` sur GitHub.

---

### `winget`

#### Définition

Gestionnaire de paquets en ligne de commande de Microsoft : recherche, installe, met à jour, désinstalle et inventorie des applications, à partir de dépôts (sources).

#### Disponibilité

CMD et PowerShell. Natif sur les versions récentes de Windows 10 et 11 (App Installer) ; non disponible dans le contexte du compte SYSTEM sans précautions. Droits administrateur nécessaires pour les paquets installés pour tous les utilisateurs ; une confirmation UAC peut apparaître. Certaines fonctions (`configure`, `repair`, `download`) dépendent de la version de `winget` (vérifier `winget --version` et `winget --help`).

#### Sources par défaut

| Source | Contenu |
|---|---|
| `winget` | Dépôt communautaire de paquets (manifestes vérifiés) |
| `msstore` | Applications du Microsoft Store |

#### Syntaxe générale

```bat
winget <commande> [<options>]
```

#### Commandes

| Commande | Alias | Rôle |
|---|---|---|
| `search <requête>` | `find` | Recherche un paquet |
| `show <paquet>` | `view` | Affiche les informations d'un paquet |
| `install <paquet>` | `add` | Installe |
| `uninstall <paquet>` | `remove`, `rm` | Désinstalle |
| `upgrade [<paquet>]` | `update` | Met à jour un paquet, ou liste les mises à jour disponibles |
| `list [<requête>]` | `ls` | Liste les paquets installés (y compris hors `winget`) |
| `export` | | Exporte la liste des paquets installés au format JSON |
| `import` | | Installe les paquets d'un fichier JSON |
| `source` | | Gère les sources (`add`, `list`, `update`, `remove`, `reset`, `export`) |
| `pin` | | Épingle un paquet pour bloquer ou limiter ses mises à jour (`add`, `list`, `remove`, `reset`) |
| `settings` | `config` | Ouvre ou exporte les paramètres |
| `features` | | Fonctionnalités expérimentales |
| `hash` | | Calcule l'empreinte SHA256 d'un fichier d'installation |
| `validate` | | Valide un manifeste |
| `download` | | Télécharge le programme d'installation sans l'installer |
| `repair` | | Répare un paquet installé (selon version) |
| `configure` | | Applique une configuration déclarative (fichier DSC `.winget` ou YAML), selon version |

#### Options communes

| Option | Effet |
|---|---|
| `--id <id>` | Identifiant du paquet (`Microsoft.PowerShell`) |
| `--name <nom>` | Nom du paquet |
| `-e`, `--exact` | Correspondance exacte (sensible à la casse pour l'id) |
| `-s`, `--source <source>` | Source (`winget`, `msstore`) |
| `-v`, `--version <version>` | Version précise |
| `-h`, `--silent` | Installation silencieuse |
| `-i`, `--interactive` | Installation interactive |
| `--accept-package-agreements` | Accepte les licences du paquet |
| `--accept-source-agreements` | Accepte les conditions de la source |
| `--scope {user\|machine}` | Portée de l'installation |
| `-a`, `--architecture {x86\|x64\|arm64}` | Architecture |
| `-l`, `--location <dossier>` | Dossier d'installation (si pris en charge) |
| `--override <arguments>` | Remplace les arguments de l'installateur |
| `-o`, `--log <fichier>` | Fichier journal |
| `--force` | Force l'opération malgré certaines vérifications |
| `--uninstall-previous` | Désinstalle la version précédente à la mise à jour |
| `-r`, `--all` | (`upgrade`) toutes les mises à jour disponibles |
| `-u`, `--include-unknown` | (`upgrade`) inclut les paquets dont la version est inconnue |
| `--disable-interactivity` | Pas d'invites |

#### Exemples simples

```bat
winget search vscode
winget show Microsoft.VisualStudioCode
winget install --id Microsoft.VisualStudioCode -e
```

#### Exemples intermédiaires

```bat
winget list
winget list --name "Git"
winget upgrade
winget upgrade --id Git.Git -e
winget uninstall --id Git.Git -e
```

#### Exemples avancés

```bat
winget install --id 7zip.7zip -e --silent --accept-package-agreements --accept-source-agreements
winget install --id Mozilla.Firefox -e --scope machine --silent --log "%TEMP%\firefox_install.log"
winget install --id Python.Python.3.12 -e --version 3.12.4 --override "/quiet InstallAllUsers=1 PrependPath=1"
winget upgrade --all --silent --accept-package-agreements --accept-source-agreements
winget upgrade --all --include-unknown
winget pin add --id Git.Git --version 2.45.* 
winget pin list
winget source list
winget source update
winget export -o "%USERPROFILE%\Desktop\paquets.json" --include-versions
winget import -i "%USERPROFILE%\Desktop\paquets.json" --accept-package-agreements --accept-source-agreements --ignore-unavailable
```

La commande `pin add` avec `--version 2.45.*` autorise les mises à jour de correctifs mais empêche de passer à une autre version mineure ; l'option `--blocking` interdit toute mise à jour par `winget` ; `--installed` applique l'épinglage à la version déjà installée.

#### Résultats attendus

`winget search` : tableau (nom, identifiant, version, correspondance, source). `winget install` : étapes « Trouvé », « Téléchargement », « Hachage de l'installateur vérifié », « Installation », « Installé correctement ». `winget upgrade` sans argument : liste des paquets pour lesquels une version plus récente existe, avec les colonnes Disponible et Source.

#### Codes de retour

0 pour la réussite ; une valeur négative ou élevée (par exemple `0x8A150014` « aucun paquet ne correspond ») pour une erreur. Dans un script, tester `if errorlevel 1`.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « winget n'est pas reconnu » | App Installer absent ou chemin d'alias | Installer App Installer ; ouvrir une nouvelle console |
| « Aucun paquet ne correspond aux critères » | Id erroné | `winget search` puis `--id` exact |
| « Plusieurs paquets correspondent » | Requête trop large | Utiliser `--id` avec `-e` |
| Échec de l'installation avec le code de l'installateur | Programme en cours, droits ou conflit | Fermer l'application, relancer en administrateur, consulter le journal |
| « Les conditions de la source doivent être acceptées » | Première utilisation | `--accept-source-agreements` |
| Source indisponible, erreur 0x8a15000f ou 0x8a15003b | Proxy, réseau, cache corrompu | `winget source reset --force`, `winget source update` |
| La mise à jour échoue « version inconnue » | Application installée hors `winget` | `--include-unknown` ou réinstaller via `winget` |
| Impossible de lancer depuis un compte SYSTEM ou une tâche planifiée | Alias d'exécution propre à l'utilisateur | Utiliser le chemin complet du `winget.exe` dans le dossier `WindowsApps` ou le module PowerShell `Microsoft.WinGet.Client` |

#### Précautions

Vérifiez l'identifiant (éditeur) avant d'installer : deux paquets peuvent avoir des noms proches. `winget upgrade --all` met à jour d'un seul coup des logiciels que vous n'avez peut-être pas testés avec leurs nouvelles versions ; utilisez `pin` pour figer les logiciels critiques. L'option `--force` contourne des contrôles de sécurité : à éviter. Les paquets de la source `winget` sont soumis à validation automatique et manuelle, mais ne remplacent pas une vérification de l'éditeur.

#### Commandes associées

`msiexec`, `choco`, `scoop`, `Get-Package`, `Install-Package`, `Add-AppxPackage`, module `Microsoft.WinGet.Client` (PowerShell : `Find-WinGetPackage`, `Install-WinGetPackage`, `Update-WinGetPackage`).

#### Référence

Microsoft Learn : « Use WinGet to install and manage applications ».

---

### `msiexec`

#### Définition

Programme d'installation Windows : installe, répare, met à jour ou désinstalle des packages MSI et MSP.

#### Disponibilité

CMD et PowerShell. Natif (`msiexec.exe`). Droits administrateur pour les installations pour tous les utilisateurs.

#### Syntaxe

```bat
msiexec /i <package.msi | {GUID}> [PROPRIETE=valeur ...] [/qn | /qb | /qr | /passive] [/norestart | /forcerestart | /promptrestart] [/l*v <journal>]
msiexec /x <package.msi | {GUID}> [/qn] [/norestart]
msiexec /f[p|o|e|d|c|a|u|m|s|v] <package.msi | {GUID}>
msiexec /p <patch.msp> [/n {GUID}] [/qn]
msiexec /a <package.msi> TARGETDIR=<dossier>
```

#### Options principales

| Option | Effet |
|---|---|
| `/i` | Installe ou configure |
| `/x` | Désinstalle |
| `/f` | Répare (`/fa` réinstalle tout ; `/fu` les clés de registre utilisateur ; `/fm` les clés machine) |
| `/p` | Applique un correctif |
| `/a` | Installation administrative (extraction vers un dossier réseau) |
| `/qn` | Aucune interface (silencieux complet) |
| `/qb` | Interface de base (barre de progression) |
| `/qr` | Interface réduite |
| `/passive` | Progression sans interaction |
| `/norestart` | Ne redémarre pas |
| `/forcerestart` | Force le redémarrage |
| `/promptrestart` | Demande avant de redémarrer |
| `/l*v <fichier>` | Journal complet, détaillé |
| `/log <fichier>` | Journal simple |
| `PROPRIETE=valeur` | Propriété du package : `INSTALLDIR="C:\App"`, `ALLUSERS=1`, `ADDLOCAL=ALL`, `REBOOT=ReallySuppress` |

#### Exemples simples

```bat
msiexec /i "C:\Installs\application.msi"
msiexec /i "C:\Installs\application.msi" /qb
msiexec /x "C:\Installs\application.msi"
```

#### Exemples intermédiaires

```bat
msiexec /i "C:\Installs\application.msi" /qn /norestart /l*v "%TEMP%\application_install.log"
msiexec /x {12345678-ABCD-1234-ABCD-1234567890AB} /qn /norestart
msiexec /i "\\SERVEUR\Logiciels\application.msi" /qn INSTALLDIR="D:\Application" ALLUSERS=1
```

#### Exemples avancés

```bat
msiexec /fa "C:\Installs\application.msi" /qn
msiexec /p "C:\Installs\correctif.msp" /qn /norestart
msiexec /a "C:\Installs\application.msi" /qb TARGETDIR="D:\Extraction"
msiexec /i "C:\Installs\application.msi" TRANSFORMS="entreprise.mst" /qn
```

Un fichier `.mst` (transformation) personnalise l'installation (paramètres, composants).

Trouver le code produit (GUID) d'un logiciel installé :

```bat
reg query HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall /s /f "NomDuLogiciel" /d
reg query HKLM\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall /s /f "NomDuLogiciel" /d
```

Le nom de la clé est le GUID pour les logiciels MSI.

#### Codes de retour fréquents

| Code | Signification |
|---|---|
| 0 | Réussite |
| 1602 | Annulé par l'utilisateur |
| 1603 | Erreur fatale pendant l'installation (consulter le journal) |
| 1605 | Produit inconnu (désinstallation impossible, déjà désinstallé) |
| 1618 | Une autre installation est en cours |
| 1619 | Package introuvable ou illisible |
| 1620 | Package invalide |
| 1633 | Plateforme non prise en charge (32 ou 64 bits) |
| 1638 | Une autre version est déjà installée |
| 1641 | Installation réussie, redémarrage initié |
| 3010 | Installation réussie, redémarrage requis |

#### Lecture du journal

Rechercher `Return value 3` dans le journal, qui précède l'erreur :

```bat
findstr /n /c:"Return value 3" "%TEMP%\application_install.log"
```

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Code 1603 | Droits, fichier en cours d'utilisation, dépendance absente | Lire le journal, console administrateur, fermer l'application |
| Code 1618 | Autre installation en cours (Windows Update inclus) | Attendre ou redémarrer le service `msiserver` |
| « Ce package d'installation ne peut pas être ouvert » | Fichier corrompu ou chemin inaccessible | Vérifier le fichier et les droits d'accès réseau |
| Interface qui s'affiche malgré `/qn` | Installateur `.exe` qui encapsule le MSI | Utiliser les options de l'installateur parent |

#### Précautions

Le mode `/qn` masque les messages d'erreur : toujours le coupler à `/l*v`. Une désinstallation silencieuse supprime le logiciel sans confirmation. Les installations depuis un partage réseau doivent utiliser un chemin accessible au compte qui exécute l'installation (le compte SYSTEM d'une tâche planifiée n'a pas vos lecteurs mappés : utilisez un chemin UNC).

#### Commandes associées

`winget`, `Get-Package`, `Get-WmiObject Win32_Product` (déconseillé : déclenche des réparations MSI), `appwiz.cpl`, `DISM`.

#### Référence

Microsoft Learn : « msiexec ».

---

### Installateurs `.exe` : options de silence courantes

Les options dépendent du moteur d'installation. Pour les découvrir : `installateur.exe /?`, `/help`, ou analyser avec un outil d'identification de moteur.

| Moteur | Installation silencieuse | Remarques |
|---|---|---|
| Inno Setup | `setup.exe /VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP-` | `/DIR="C:\App"` définit le dossier ; `/LOG="fichier"` |
| NSIS | `setup.exe /S` | `/D=C:\App` doit être le dernier argument et sans guillemets |
| InstallShield (assistants) | `setup.exe /s /v"/qn"` | Transmet `/qn` au MSI interne ; `/f1fichier.iss` pour une réponse enregistrée |
| WiX Burn (Bundle) | `setup.exe /quiet /norestart` | `/log fichier` |
| MSI emballé dans un `.exe` | `setup.exe /s /v"/qn REBOOT=ReallySuppress"` | Dépend de l'éditeur |
| Autres | `/quiet`, `/silent`, `/q`, `-s`, `--silent` | Lire la documentation de l'éditeur |

Exemple :

```bat
start /wait "" "C:\Installs\programme_setup.exe" /VERYSILENT /SUPPRESSMSGBOXES /NORESTART /LOG="%TEMP%\programme.log"
echo Code de retour : %errorlevel%
```

`start /wait` attend la fin de l'installation avant de lire le code de retour ; sans lui, certains installateurs rendent la main immédiatement.

---

### Panneau de configuration et paramètres : ouvrir les écrans d'administration

| Besoin | Commande |
|---|---|
| Programmes et fonctionnalités | `appwiz.cpl` |
| Fonctionnalités Windows (activer ou désactiver) | `optionalfeatures` |
| Applications installées (Paramètres) | `start ms-settings:appsfeatures` |
| Applications par défaut | `start ms-settings:defaultapps` |
| Applications de démarrage | `start ms-settings:startupapps` |
| Windows Update | `start ms-settings:windowsupdate` |
| À propos de Windows | `start ms-settings:about` |
| Réseau | `start ms-settings:network` |
| Variables d'environnement | `rundll32 sysdm.cpl,EditEnvironmentVariables` |
| Propriétés système | `sysdm.cpl` |

---

### Outils externes : Chocolatey et Scoop

Ces outils ne font pas partie de Windows. Ils exigent une installation et proviennent de communautés ; l'origine et la fiabilité des paquets dépendent de leurs dépôts.

#### Chocolatey (`choco`)

Installation : suivre la documentation officielle du projet (script PowerShell en administrateur). Vérifier le script avant de l'exécuter.

| Besoin | Commande |
|---|---|
| Rechercher | `choco search git` |
| Installer | `choco install git -y` |
| Lister les paquets locaux | `choco list` (anciennes versions : `choco list --local-only`) |
| Paquets obsolètes | `choco outdated` |
| Mettre à jour | `choco upgrade git -y` ; `choco upgrade all -y` |
| Désinstaller | `choco uninstall git -y` |
| Épingler | `choco pin add --name=git` |
| Sources | `choco source list` |

#### Scoop (`scoop`)

Installe dans le profil de l'utilisateur, sans droits administrateur pour la plupart des programmes.

| Besoin | Commande |
|---|---|
| Rechercher | `scoop search git` |
| Installer | `scoop install git` |
| Ajouter un dépôt (bucket) | `scoop bucket add extras` |
| Lister | `scoop list` |
| Mettre à jour | `scoop update` ; `scoop update *` |
| Désinstaller | `scoop uninstall git` |
| Nettoyer | `scoop cleanup *` |

#### Comparaison

| Critère | `winget` | `choco` | `scoop` |
|---|---|---|---|
| Natif | Oui | Non | Non |
| Droits administrateur | Selon le paquet | Habituellement requis | Rarement |
| Source principale | Dépôt Microsoft (manifestes) | Dépôt communautaire | Dépôts GitHub (buckets) |
| Public visé | Tous | Administrateurs, entreprises | Développeurs, outils en ligne de commande |

#### Précaution

Mélanger plusieurs gestionnaires de paquets sur la même machine complique les mises à jour (un même logiciel peut être installé deux fois). Choisissez un gestionnaire principal pour chaque catégorie de logiciels.

## CMD : outils avancés et commandes spécialisées

### Objectifs d'apprentissage

- Utiliser les outils de certificats, d'accès distant, de compression et de chargement de bibliothèques.
- Piloter WSL (sous-système Windows pour Linux) en ligne de commande.
- Ouvrir rapidement les consoles d'administration et les panneaux de configuration.
- Distinguer les outils natifs, facultatifs, issus de RSAT et externes.

### Classification des outils de ce chapitre

| Catégorie | Outils |
|---|---|
| Natifs | `certutil`, `certreq`, `mmc`, `mstsc`, `rasdial`, `rasphone`, `rundll32`, `regsvr32`, `control`, `explorer`, `notepad`, `calc`, `mspaint`, `tar`, `makecab`, `expand`, `compact`, `assoc`, `ftype`, `printui` |
| Facultatifs ou à activer | `wsl` (fonctionnalité Windows), `telnet`, `tftp`, client OpenSSH (selon version), Hyper-V, Bac à sable Windows |
| Selon l'édition | `gpedit.msc`, `secpol.msc`, `lusrmgr.msc`, Hôte Bureau à distance (`mstsc` client toujours présent) |
| Outils d'administration de serveur distants (RSAT) | `netdom`, `nltest`, `dcdiag`, `repadmin`, `adsiedit.msc`, `dsquery` |
| Installés par l'éditeur | `regasm` (avec .NET Framework) |
| Externes | `docker`, `7z`, `choco`, `scoop`, `devcon` (WDK) |

---

### `certutil`

#### Définition

Outil de gestion des certificats, des autorités de certification et de cryptographie : listage des magasins, import, export, vérification, empreintes, encodage.

#### Disponibilité

CMD et PowerShell. Natif (`certutil.exe`). Droits administrateur pour modifier le magasin de l'ordinateur ; magasin utilisateur : droits standards avec `-user`.

#### Syntaxe générale

```bat
certutil [<options>] -<verbe> [<arguments>]
```

#### Verbes courants

| Verbe | Rôle |
|---|---|
| `-hashfile <fichier> [<algorithme>]` | Empreinte d'un fichier (`MD5`, `SHA1`, `SHA256`, `SHA384`, `SHA512`) |
| `-encode <entrée> <sortie>` | Encode en Base64 |
| `-decode <entrée> <sortie>` | Décode du Base64 |
| `-encodehex`, `-decodehex` | Encodage hexadécimal |
| `-store [<magasin>]` | Liste le contenu d'un magasin (`My`, `Root`, `CA`, `TrustedPublisher`) |
| `-user -store My` | Magasin de l'utilisateur |
| `-viewstore <magasin>` | Affiche dans une fenêtre |
| `-addstore <magasin> <fichier>` | Ajoute un certificat |
| `-delstore <magasin> <série ou nom>` | Supprime |
| `-dump <fichier>` | Affiche le contenu détaillé d'un certificat ou d'une liste |
| `-verify <certificat>` | Vérifie la chaîne de confiance |
| `-importpfx`, `-exportpfx` | Importe ou exporte un certificat avec sa clé privée (PFX) |
| `-ping <autorité>` | Teste la connexion à une autorité de certification |
| `-urlcache` | Cache d'URL (voir précaution) |

#### Exemples simples

```bat
certutil -hashfile fichier.iso SHA256
certutil -store My
certutil -user -store My
```

#### Exemples intermédiaires

```bat
certutil -encode fichier.bin fichier.b64
certutil -decode fichier.b64 fichier_decode.bin
certutil -dump certificat.cer
certutil -verify -urlfetch certificat.cer
```

Comparer l'empreinte d'un téléchargement avec celle publiée par l'éditeur :

```bat
certutil -hashfile setup.exe SHA256
```

#### Exemples avancés

```bat
certutil -addstore -f Root "C:\Certificats\autorite.cer"
certutil -delstore Root "1a2b3c4d5e6f..."
certutil -user -importpfx "C:\Certificats\poste.pfx"
certutil -store Root | findstr /i "Subject"
```

#### Résultats attendus

`-hashfile` affiche l'empreinte hexadécimale sur une ligne, puis `CertUtil: -hashfile La commande s'est terminée correctement.`

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Accès refusé | Magasin machine sans droits | Console administrateur |
| « Ce certificat est introuvable » | Mauvais magasin ou numéro de série | `certutil -store <magasin>` |
| Empreinte différente de celle publiée | Fichier corrompu ou altéré, ou algorithme différent | Retélécharger depuis la source officielle, utiliser le même algorithme |

#### Précautions

L'ajout d'un certificat au magasin « Autorités de certification racines de confiance » (`Root`) permet à l'émetteur d'authentifier n'importe quel site pour cet ordinateur : n'installez que des autorités que vous maîtrisez. Le verbe `-urlcache -split -f <URL> <fichier>` télécharge un fichier mais est massivement détourné par les logiciels malveillants : privilégiez `curl.exe` ou `Invoke-WebRequest` dans vos scripts, et sachez qu'il est surveillé par les solutions de sécurité.

#### Commandes associées

`Get-FileHash`, `certreq`, `certmgr.msc`, `Get-ChildItem Cert:\`.

#### Référence

Microsoft Learn : « certutil ».

---

### `certreq` et `certmgr`

#### `certreq`

Demande, accepte et gère des certificats auprès d'une autorité de certification (Active Directory Certificate Services, notamment).

```bat
certreq -new demande.inf demande.req
certreq -submit -config "SERVEUR\Autorité" demande.req certificat.cer
certreq -accept certificat.cer
certreq -retrieve <ID_requête> certificat.cer
```

Le fichier `.inf` décrit le sujet, la taille de clé, l'usage. Utilisé surtout dans les environnements à autorité de certification interne.

#### Consoles de certificats

| Console | Contenu |
|---|---|
| `certmgr.msc` | Certificats de l'utilisateur actuel |
| `certlm.msc` | Certificats de l'ordinateur local |

Ces consoles permettent d'importer, exporter, supprimer ou examiner les certificats, et de vérifier leur chaîne et leur date d'expiration.

#### Référence

Microsoft Learn : « certreq ».

---

### `mmc` et les consoles `.msc`

#### Définition

`mmc.exe` est l'hôte des consoles d'administration (snap-ins). Chaque fichier `.msc` ouvre une console préconfigurée.

#### Consoles usuelles

| Fichier | Console | Disponibilité |
|---|---|---|
| `compmgmt.msc` | Gestion de l'ordinateur | Toutes |
| `devmgmt.msc` | Gestionnaire de périphériques | Toutes |
| `diskmgmt.msc` | Gestion des disques | Toutes |
| `services.msc` | Services | Toutes |
| `eventvwr.msc` | Observateur d'événements | Toutes |
| `taskschd.msc` | Planificateur de tâches | Toutes |
| `perfmon.msc` | Moniteur de performances | Toutes |
| `wf.msc` | Pare-feu Windows avec fonctions avancées | Toutes |
| `certmgr.msc`, `certlm.msc` | Certificats | Toutes |
| `lusrmgr.msc` | Utilisateurs et groupes locaux | Pro et supérieur |
| `gpedit.msc` | Éditeur de stratégie de groupe locale | Pro et supérieur |
| `secpol.msc` | Stratégie de sécurité locale | Pro et supérieur |
| `fsmgmt.msc` | Dossiers partagés | Pro et supérieur |
| `printmanagement.msc` | Gestion de l'impression | Serveur ou RSAT |
| `dsa.msc`, `dnsmgmt.msc`, `dhcpmgmt.msc`, `gpmc.msc`, `adsiedit.msc` | Active Directory, DNS, DHCP, stratégies de groupe, ADSI | Serveur ou RSAT |

#### Syntaxe

```bat
mmc [<fichier.msc>] [/a] [/64] [/32]
```

`mmc` seul ouvre une console vide : « Fichier, Ajouter/supprimer un composant logiciel enfichable » pour composer sa propre console ; `/a` ouvre en mode création.

#### Exemples

```bat
compmgmt.msc
mmc services.msc
mmc devmgmt.msc /a
runas /user:DOMAINE\admin "mmc dsa.msc"
```

#### Précautions

Les consoles agissent avec les droits de l'utilisateur qui les lance : pour une action d'administration, lancer la console en administrateur.

---

### `mstsc` (Bureau à distance)

#### Définition

Client Bureau à distance : ouvre une session graphique sur un autre ordinateur.

#### Disponibilité

CMD et PowerShell. Natif (`mstsc.exe`) sur toutes les éditions. L'ordinateur distant doit accepter le Bureau à distance : édition Pro, Entreprise, Éducation ou Server (l'édition Famille ne peut pas être hôte), service activé et port TCP 3389 autorisé.

#### Syntaxe

```bat
mstsc [<fichier.rdp>] [/v:<serveur>[:<port>]] [/admin] [/f] [/w:<largeur>] [/h:<hauteur>] [/span] [/multimon] [/public] [/restrictedAdmin] [/remoteGuard] [/prompt] [/edit <fichier.rdp>]
```

#### Options

| Option | Effet |
|---|---|
| `/v:<serveur>[:<port>]` | Ordinateur distant |
| `/f` | Plein écran |
| `/w:`, `/h:` | Dimensions de la fenêtre |
| `/admin` | Connexion en mode administration (session de console sur Windows Server) |
| `/multimon` | Utilise plusieurs moniteurs |
| `/span` | Étend sur plusieurs moniteurs |
| `/public` | Mode public : n'enregistre pas les informations d'identification |
| `/prompt` | Demande les informations d'identification |
| `/edit` | Modifie un fichier `.rdp` |
| `/restrictedAdmin`, `/remoteGuard` | Protection des informations d'identification |

#### Exemples

```bat
mstsc
mstsc /v:SERVEUR
mstsc /v:192.168.1.50:3390 /f
mstsc "C:\Connexions\serveur.rdp"
mstsc /v:SERVEUR /w:1280 /h:720 /prompt
```

#### Vérification préalable

```bat
powershell -NoProfile -Command "Test-NetConnection SERVEUR -Port 3389"
```

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Cet ordinateur ne peut pas se connecter à l'ordinateur distant » | Bureau à distance désactivé, pare-feu, port, réseau | Activer dans les paramètres de l'hôte, ouvrir 3389, tester avec `Test-NetConnection` |
| « Votre ordinateur n'a pas pu vérifier l'identité » | Certificat non approuvé ou nom incorrect | Vérifier le nom ; ne pas ignorer l'avertissement sans raison |
| « Une erreur d'authentification s'est produite » (CredSSP) | Différence de correctifs de sécurité | Mettre à jour les deux machines |
| « Le compte utilisé n'est pas autorisé » | Utilisateur absent du groupe « Utilisateurs du Bureau à distance » | `net localgroup "Utilisateurs du Bureau à distance" alice /add` sur l'hôte |

#### Précautions

N'exposez jamais le port 3389 directement sur Internet : passez par un VPN ou une passerelle (Bureau à distance, Azure Bastion, etc.) avec authentification forte. Activez l'authentification au niveau du réseau (NLA).

#### Commandes associées

`query user`, `logoff`, `ssh`, `Enter-PSSession`.

#### Référence

Microsoft Learn : « mstsc ».

---

### `rasdial` et `rasphone`

#### Définition

`rasdial` établit ou coupe une connexion d'accès à distance ou VPN existante. `rasphone` ouvre l'interface d'accès à distance.

#### Disponibilité

CMD et PowerShell. Natifs. Le profil de connexion doit exister (Paramètres, Réseau et Internet, VPN) ; PowerShell propose `Add-VpnConnection`, `Get-VpnConnection`, `Remove-VpnConnection`.

#### Syntaxe

```bat
rasdial [<nom_entrée> [<utilisateur> [<mot de passe> | *]]] [/domain:<domaine>] [/phone:<numéro>] [/callback:<numéro>] [/phonebook:<chemin>] [/prefixsuffix]
rasdial [<nom_entrée>] /disconnect
rasphone [-d <entrée>] [-h <entrée>] [-a] [-e] [-r <entrée>] [-f <fichier>]
```

#### Exemples

```bat
rasdial
rasdial "VPN Entreprise"
rasdial "VPN Entreprise" alice *
rasdial "VPN Entreprise" /disconnect
rasdial /disconnect
rasphone -d "VPN Entreprise"
rasphone -h "VPN Entreprise"
```

`rasdial` sans argument liste les connexions actives. Le mot de passe saisi avec `*` n'apparaît pas.

#### Codes d'erreur fréquents

| Erreur | Signification |
|---|---|
| 691 | Accès refusé : identifiants invalides |
| 720 | Aucun protocole de contrôle de connexion configuré |
| 789, 809 | Tentative L2TP : échec ou pare-feu (ports UDP 500, 4500) |
| 800 | Impossible d'établir la connexion VPN (serveur, pare-feu, protocole) |
| 868 | Échec de résolution du nom du serveur |

#### Précautions

Ne passez pas le mot de passe en clair dans la ligne de commande ou un script : il resterait visible. Utilisez `*` ou l'enregistrement sécurisé des informations d'identification du profil.

#### Référence

Microsoft Learn : « rasdial », « rasphone ».

---

### `rundll32` et `regsvr32`

#### `rundll32`

Exécute une fonction exportée par une bibliothèque DLL. Beaucoup de fenêtres de configuration de Windows s'ouvrent ainsi.

```bat
rundll32 <dll>,<fonction> [<arguments>]
```

| Exemple | Effet |
|---|---|
| `rundll32 user32.dll,LockWorkStation` | Verrouille la session |
| `rundll32 sysdm.cpl,EditEnvironmentVariables` | Ouvre l'éditeur de variables d'environnement |
| `rundll32 shell32.dll,Control_RunDLL desk.cpl` | Ouvre un élément du Panneau de configuration |
| `rundll32 printui.dll,PrintUIEntry /s /t2` | Propriétés du serveur d'impression |
| `rundll32 url.dll,FileProtocolHandler https://exemple.org` | Ouvre une URL avec le navigateur par défaut |
| `rundll32 keymgr.dll,KRShowKeyMgr` | Gestionnaire d'informations d'identification (anciennes versions) |

Précaution : ne jamais exécuter une fonction de DLL d'origine inconnue ; `rundll32` est un vecteur classique d'exécution de code malveillant.

#### `regsvr32`

Enregistre ou supprime les composants COM (DLL, OCX) dans le registre.

```bat
regsvr32 [/s] [/u] [/n] [/i[:<paramètre>]] <fichier.dll>
```

| Option | Effet |
|---|---|
| `/s` | Silencieux (pas de message de confirmation) |
| `/u` | Désenregistre |
| `/i` | Appelle `DllInstall` |
| `/n` | Ne pas appeler `DllRegisterServer` (avec `/i`) |

```bat
regsvr32 composant.ocx
regsvr32 /s "C:\Outils\composant.dll"
regsvr32 /u composant.ocx
%windir%\SysWOW64\regsvr32.exe ancien32bits.dll
```

Les composants 32 bits sur un Windows 64 bits s'enregistrent avec la version de `SysWOW64`.

Erreurs fréquentes : `0x80070005` (accès refusé : console administrateur), `0x8002801c` (droits d'écriture du registre), `0x8007007e` (module ou dépendance introuvable). Ne chargez jamais une DLL ou une URL inconnue avec `/i` ; cette combinaison est détournée par les attaquants.

#### `regasm`

Enregistre des assemblages .NET Framework pour COM : `%windir%\Microsoft.NET\Framework64\v4.0.30319\regasm.exe /codebase composant.dll /tlb`. Disponible avec .NET Framework 4.x installé ; `/u` désenregistre.

---

### `control`, `explorer`, applications intégrées

#### `control`

```bat
control
control <élément>.cpl
control /name <nom_canonique>
```

| Commande | Ouvre |
|---|---|
| `control appwiz.cpl` | Programmes et fonctionnalités |
| `control ncpa.cpl` | Connexions réseau |
| `control sysdm.cpl` | Propriétés système |
| `control inetcpl.cpl` | Options Internet |
| `control timedate.cpl` | Date et heure |
| `control intl.cpl` | Région |
| `control powercfg.cpl` | Options d'alimentation |
| `control mmsys.cpl` | Son |
| `control firewall.cpl` | Pare-feu Windows Defender |
| `control userpasswords2` | Comptes d'utilisateurs avancés (équivaut à `netplwiz`) |
| `control printers` | Périphériques et imprimantes |
| `control folders` | Options de l'Explorateur de fichiers |
| `control admintools` | Outils d'administration |
| `control /name Microsoft.NetworkAndSharingCenter` | Centre Réseau et partage |

#### `explorer`

```bat
explorer
explorer .
explorer C:\Windows
explorer /e,C:\Users
explorer /select,"C:\Windows\notepad.exe"
explorer shell:startup
explorer shell:AppData
explorer shell:Downloads
explorer shell:RecycleBinFolder
```

Les dossiers `shell:` permettent d'ouvrir des emplacements spéciaux ; `shell:startup` est le dossier de démarrage de l'utilisateur, `shell:common startup` celui de tous les utilisateurs.

#### Applications intégrées

| Commande | Programme |
|---|---|
| `notepad`, `notepad fichier.txt` | Bloc-notes |
| `calc` | Calculatrice |
| `mspaint` | Paint |
| `snippingtool` | Outil Capture d'écran (lanceur de l'application ; la combinaison Windows + Maj + S démarre la capture) |
| `write` | WordPad (retiré de Windows 11 dans les versions récentes) |
| `charmap` | Table des caractères |
| `osk` | Clavier visuel |
| `magnify` | Loupe |
| `narrator` | Narrateur |
| `taskmgr` | Gestionnaire des tâches |
| `msconfig` | Configuration du système |
| `msinfo32` | Informations système |
| `winver` | Version de Windows |
| `wt` | Windows Terminal |

La disponibilité de certaines applications dépend de la version de Windows (WordPad est retiré de Windows 11 24H2 ; `snippingtool` redirige vers l'application moderne).

---

### `wsl` (sous-système Windows pour Linux)

#### Définition

Exécute un environnement Linux (distributions comme Ubuntu, Debian) dans Windows, sans machine virtuelle classique : WSL 2 s'appuie sur une machine virtuelle légère et un noyau Linux fourni par Microsoft.

#### Disponibilité

CMD et PowerShell. Fonctionnalité Windows : `wsl --install` l'active sur Windows 10 (version 2004, build 19041 et suivantes) et Windows 11. Nécessite la virtualisation activée dans le BIOS. Droits administrateur pour l'installation ; redémarrage possible.

#### Commandes principales

| Besoin | Commande |
|---|---|
| Installer WSL et une distribution par défaut | `wsl --install` |
| Installer une distribution précise | `wsl --install -d Ubuntu` |
| Lister les distributions disponibles en ligne | `wsl --list --online` (ou `-l -o`) |
| Lister les distributions installées | `wsl --list --verbose` (ou `-l -v`) |
| État de WSL | `wsl --status` |
| Version de WSL | `wsl --version` |
| Mettre à jour WSL | `wsl --update` |
| Arrêter toutes les distributions et la VM | `wsl --shutdown` |
| Arrêter une distribution | `wsl --terminate <distribution>` (ou `-t`) |
| Définir la distribution par défaut | `wsl --set-default <distribution>` (ou `-s`) |
| Définir la version par défaut | `wsl --set-default-version 2` |
| Changer la version d'une distribution | `wsl --set-version <distribution> 2` |
| Exporter | `wsl --export <distribution> <fichier.tar>` |
| Importer | `wsl --import <nom> <dossier> <fichier.tar> [--version 2]` |
| Désinscrire (supprimer) | `wsl --unregister <distribution>` |
| Monter un disque | `wsl --mount <disque>` |

#### Exécuter des commandes Linux

| Besoin | Commande |
|---|---|
| Ouvrir la distribution par défaut | `wsl` |
| Ouvrir une distribution précise | `wsl -d Ubuntu` |
| En tant qu'un autre utilisateur | `wsl -d Ubuntu -u root` |
| Commande unique | `wsl ls -la` |
| Commande unique avec l'interpréteur | `wsl -e bash -c "echo $HOME"` |
| Dans le répertoire courant Windows | `wsl ~` (répertoire personnel Linux) |

Le répertoire courant de Windows est accessible dans la distribution à l'emplacement `/mnt/c/...`. Les fichiers Linux sont accessibles depuis Windows par `\\wsl$\Ubuntu` ou `\\wsl.localhost\Ubuntu`.

#### Exemples

```bat
wsl --install
wsl --list --online
wsl --install -d Debian
wsl -l -v
wsl --set-default Ubuntu
wsl --update
wsl --shutdown
wsl --export Ubuntu D:\Sauvegardes\ubuntu.tar
wsl --import Ubuntu-Test D:\WSL\Ubuntu-Test D:\Sauvegardes\ubuntu.tar --version 2
wsl --unregister Ubuntu-Test
```

Interopérabilité :

```bat
dir | wsl grep -i "txt"
wsl uname -a
wsl cat /etc/os-release
```

#### Configuration globale (`.wslconfig`)

Fichier `%USERPROFILE%\.wslconfig` : limiter la mémoire et les processeurs de la machine virtuelle WSL 2.

```
[wsl2]
memory=6GB
processors=4
swap=2GB
```

Appliquer en arrêtant WSL : `wsl --shutdown`. Les paramètres propres à chaque distribution se trouvent dans `/etc/wsl.conf` à l'intérieur de la distribution.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Erreur `0x80370102` ou « virtualisation désactivée » | Virtualisation désactivée dans le BIOS ou la plateforme de machine virtuelle absente | Activer la virtualisation ; activer « Plateforme de machine virtuelle » (`dism /online /enable-feature /featurename:VirtualMachinePlatform /all`) |
| Erreur `0x8007019e` | Sous-système Windows pour Linux non activé | `wsl --install` ou activer la fonctionnalité |
| `wsl --install` affiche l'aide seulement | Version de Windows trop ancienne | Mettre à jour Windows |
| Réseau ou DNS défectueux dans la distribution | VPN, résolveur | Vérifier `/etc/resolv.conf`, `wsl --shutdown`, options de mise en réseau |
| Disque virtuel qui grossit | Les `.vhdx` ne rétrécissent pas automatiquement | Compactage avec `diskpart` (`compact vdisk`) après `wsl --shutdown` |

#### Précautions

`wsl --unregister` supprime définitivement la distribution et toutes ses données : exportez d'abord avec `wsl --export`. Les fichiers Windows modifiés à travers `/mnt/c` sont plus lents que ceux du système de fichiers Linux ; travaillez de préférence dans le répertoire personnel Linux. Les permissions Linux ne s'appliquent pas toujours comme prévu sur `/mnt/c`.

#### Commandes associées

`docker`, `ssh`, `Hyper-V` (`Get-VM`), `dism`.

#### Référence

Microsoft Learn : « Comment installer Linux sur Windows avec WSL », « Commandes de base pour WSL ».

---

### `docker` (outil externe)

#### Disponibilité

Non natif. Nécessite l'installation de Docker Desktop (soumis à une licence pour les grandes entreprises) ou de Docker Engine dans WSL 2. Requiert la virtualisation.

#### Commandes essentielles

```bat
docker version
docker info
docker run --rm hello-world
docker run -it --rm ubuntu bash
docker ps
docker ps -a
docker images
docker pull nginx
docker run -d --name web -p 8080:80 nginx
docker logs web
docker exec -it web sh
docker stop web
docker rm web
docker compose up -d
docker compose down
```

#### Précautions

Les conteneurs partagent le noyau de l'hôte : ne lancez pas d'images non vérifiées ; ne montez pas de dossiers sensibles ; supprimez les images et volumes inutilisés (`docker system prune`) avec précaution.

---

### `tar`, `makecab`, `expand`, `compact`, `7z`

#### `tar`

Archive et extrait des fichiers (bsdtar, natif depuis Windows 10 version 1803). Prend en charge les formats tar, tar.gz, zip et autres.

```bat
tar -cf archive.tar dossier
tar -czf archive.tar.gz dossier
tar -a -cf archive.zip dossier
tar -tf archive.tar.gz
tar -xf archive.tar.gz
tar -xf archive.zip -C C:\Extraction
```

| Option | Effet |
|---|---|
| `-c` | Crée |
| `-x` | Extrait |
| `-t` | Liste |
| `-f <fichier>` | Fichier d'archive |
| `-z` | Compression gzip |
| `-j` | Compression bzip2 |
| `-a` | Choix automatique du format d'après l'extension |
| `-C <dossier>` | Dossier de destination ou de départ |
| `-v` | Détail |

#### `makecab` et `expand`

```bat
makecab fichier.txt fichier.cab
makecab /f directives.ddf
expand fichier.cab -F:* C:\Extraction
expand -D fichier.cab
expand -r fichier.cab
```

Format CAB : utilisé par les installateurs Windows et les mises à jour.

#### `compact`

Compression NTFS transparente.

```bat
compact
compact /c /s:C:\Archives /i
compact /u /s:C:\Archives /i
compact /compactos:query
compact /exe:lzx C:\Programme\*.exe
```

| Option | Effet |
|---|---|
| `/c`, `/u` | Compresse, décompresse |
| `/s[:dossier]` | Applique aux sous-dossiers |
| `/i` | Continue malgré les erreurs |
| `/a` | Affiche aussi les fichiers cachés et système |
| `/exe:{xpress4k\|xpress8k\|xpress16k\|lzx}` | Algorithme de compression d'exécutables |
| `/compactos:{always\|never\|query}` | Compression du système d'exploitation |

Précaution : la compression NTFS est incompatible avec le chiffrement EFS pour un même fichier, et elle ralentit les écritures fréquentes.

#### `7z` (outil externe)

7-Zip n'est pas natif. Installation : `winget install 7zip.7zip -e`. Il n'est pas dans le `PATH` par défaut : utiliser le chemin complet (`"%ProgramFiles%\7-Zip\7z.exe"`).

```bat
"%ProgramFiles%\7-Zip\7z.exe" a archive.7z dossier
"%ProgramFiles%\7-Zip\7z.exe" a -tzip archive.zip dossier -mx=9
"%ProgramFiles%\7-Zip\7z.exe" x archive.7z -oC:\Extraction
"%ProgramFiles%\7-Zip\7z.exe" l archive.7z
"%ProgramFiles%\7-Zip\7z.exe" t archive.7z
```

Précaution : `-p<mot de passe>` placé dans la ligne de commande reste visible dans l'historique et la liste des processus.

#### Références

Microsoft Learn : « tar », « makecab », « expand », « compact ».

---

### Outils de domaine Active Directory (RSAT)

Ces outils ne sont pas présents sur un poste standard : ils font partie du rôle serveur AD DS ou des outils d'administration de serveur distants (RSAT), installés comme fonctionnalités facultatives (`Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0`).

| Outil | Usage | Exemples |
|---|---|---|
| `nltest` | Tests de canal sécurisé, localisation de contrôleur de domaine | `nltest /dsgetdc:domaine.local`, `nltest /sc_query:domaine.local`, `nltest /domain_trusts` |
| `netdom` | Gestion des domaines, approbations, jointure | `netdom query dc`, `netdom verify POSTE01`, `netdom resetpwd /s:DC01 /ud:domaine\admin /pd:*` |
| `dcdiag` | Diagnostic de contrôleur de domaine | `dcdiag /v`, `dcdiag /test:dns` |
| `repadmin` | Réplication Active Directory | `repadmin /replsummary`, `repadmin /showrepl` |
| `dsquery`, `dsget`, `dsmod`, `dsadd`, `dsrm` | Requêtes et gestion d'objets AD | `dsquery user -name "alice*"`, `dsget user "<DN>" -memberof` |
| `adsiedit.msc` | Éditeur de bas niveau de l'annuaire | Modification avancée des attributs |
| `gpmc.msc` | Console de gestion des stratégies de groupe | |
| `klist` | Tickets Kerberos du compte courant | `klist`, `klist purge` |
| `setspn` | Noms de principal de service | `setspn -L SERVICE`, `setspn -Q HTTP/serveur` |

Précaution : sur un domaine de production, les modifications d'objets AD (suppression, réinitialisation d'approbation) sont difficiles à annuler ; utilisez la corbeille Active Directory et testez en laboratoire. PowerShell (module `ActiveDirectory`) remplace avantageusement `ds*`.

---

### Autres utilitaires natifs utiles

| Outil | Usage | Exemple |
|---|---|---|
| `assoc` | Associe une extension à un type de fichier | `assoc .txt` ; `assoc .log=txtfile` (administrateur) |
| `ftype` | Définit la commande ouverte pour un type | `ftype txtfile` |
| `bitsadmin` | Transferts en arrière-plan (obsolète ; préférer `Start-BitsTransfer`) | `bitsadmin /transfer job https://exemple.org/f.zip C:\f.zip` |
| `waitfor` | Signaux et attentes entre machines | `waitfor /t 30 MonSignal` |
| `openfiles` | Fichiers ouverts (nécessite `openfiles /local on` et un redémarrage) | `openfiles /query` |
| `tzutil` | Fuseau horaire | `tzutil /g`, `tzutil /s "Romance Standard Time"` |
| `w32tm` | Synchronisation de l'heure | `w32tm /query /status`, `w32tm /resync` |
| `fltmc` | Pilotes de filtre du système de fichiers | `fltmc` |
| `logman`, `tracerpt` | Collecteurs de performances et traces | `logman query` |
| `schtasks`, `sc`, `reg`, `icacls` | Voir les parties précédentes | |
| `clip` | Presse-papiers | `dir | clip` |
| `where` | Localise des commandes | `where winget` |
| `curl`, `ssh`, `scp` | Voir la catégorie [Réseau et stockage avec CMD](#réseau-et-stockage-avec-cmd) | |
| `telnet`, `tftp` | Fonctionnalités facultatives | `dism /online /enable-feature /featurename:TelnetClient` |
| `printui` | Gestion des imprimantes (par `rundll32 printui.dll,PrintUIEntry`) | `rundll32 printui.dll,PrintUIEntry /in /n "\\SERVEUR\Imprimante"` |

#### Gestion des imprimantes via `printui`

| Option | Effet |
|---|---|
| `/in /n "<nom>"` | Ajoute une connexion à une imprimante réseau |
| `/dn /n "<nom>"` | Supprime la connexion à une imprimante |
| `/y /n "<nom>"` | Définit l'imprimante par défaut |
| `/s /t2` | Propriétés du serveur d'impression (pilotes) |
| `/Ss /n "<nom>" /a "<fichier>"` | Enregistre les paramètres d'une imprimante |
| `/q` | Mode silencieux |

PowerShell propose des cmdlets plus claires : `Get-Printer`, `Add-Printer`, `Remove-Printer`, `Set-PrintConfiguration` (module PrintManagement).

# Prise en main de PowerShell : fichiers, objets et pipelines

Cette catégorie ouvre la section PowerShell : introduction complète à PowerShell, navigation et gestion de fichiers, objets et pipelines (`Select-Object`, `Where-Object`, `ForEach-Object`, `Sort-Object`, `Group-Object`, `Measure-Object`, `Format-*`, `Tee-Object`), puis recherche et filtrage (`Select-String`, expressions régulières, filtrage à la source). Les blocs `powershell` s'exécutent dans Windows PowerShell 5.1 comme dans PowerShell 7, sauf mention contraire. Les commandes qui n'existent que dans une version sont signalées.

## Introduction complète à PowerShell

### Objectifs d'apprentissage

- Comprendre la philosophie de PowerShell : objets, pipeline, cmdlets verbe-nom, fournisseurs.
- Distinguer Windows PowerShell 5.1 et PowerShell 7.
- Utiliser le système d'aide et la découverte de commandes.
- Configurer la stratégie d'exécution et le profil.
- Utiliser les flux de sortie (`Write-Output`, `Write-Host`, `Write-Verbose`, etc.).
- Lancer des scripts et des programmes externes.

### La philosophie de PowerShell

| Principe | Explication |
|---|---|
| Tout est objet | Les commandes renvoient des objets .NET (avec propriétés et méthodes), pas du texte brut |
| Pipeline d'objets | `commande1 \| commande2` transmet des objets ; `commande2` agit sur leurs propriétés, sans analyse de texte |
| Verbe-Nom | Les cmdlets suivent la forme `Verbe-Nom` (`Get-Process`, `Set-Location`) ; verbes approuvés (`Get-Verb`) |
| Découvrable | `Get-Command`, `Get-Help`, `Get-Member` permettent de découvrir sans documentation externe |
| Cohérent | Paramètres communs (`-WhatIf`, `-Confirm`, `-Verbose`, `-ErrorAction`) identiques d'une cmdlet à l'autre |
| Fournisseurs | Un même ensemble de commandes accède à des « lecteurs » différents : fichiers, registre, variables, certificats |
| Extensible | Modules (`Import-Module`), fonctions, scripts, accès complet à .NET et COM |

Comparaison de base avec CMD :

| Besoin | CMD | PowerShell |
|---|---|---|
| Lister des fichiers | `dir` (texte) | `Get-ChildItem` (objets `FileInfo`, `DirectoryInfo`) |
| Filtrer par taille | Analyse de texte avec `find` | `Where-Object Length -gt 1MB` |
| Trier par date | `dir /o:d` | `Sort-Object LastWriteTime` |
| Variables | `%VAR%` (texte) | `$var` (objets de tout type) |
| Valeur de retour | `errorlevel` | Objets, `$?`, `$LASTEXITCODE`, exceptions |
| Compter | `find /c /v ""` | `Measure-Object` ou `.Count` |

### Versions de PowerShell

| Caractéristique | Windows PowerShell 5.1 | PowerShell 7.x |
|---|---|---|
| Exécutable | `powershell.exe` | `pwsh.exe` |
| Plateforme | Windows uniquement | Windows, Linux, macOS |
| Base | .NET Framework 4.x | .NET moderne |
| Installation | Intégré à Windows 10, 11, Server | À installer (côte à côte avec 5.1) |
| Évolution | Maintenance (correctifs de sécurité) | Développement actif |
| Modules Windows historiques | Tous | La plupart via compatibilité (`-UseWindowsPowerShell`) |
| Encodage par défaut des fichiers | ANSI (`Set-Content`), UTF-16 (`Out-File`) | UTF-8 sans BOM |
| ISE | Disponible (obsolète) | Non |

Installer PowerShell 7 :

```powershell
winget install --id Microsoft.PowerShell -e
```

Vérifier la version :

```powershell
$PSVersionTable
$PSVersionTable.PSVersion
$PSVersionTable.PSEdition   # Desktop (5.1) ou Core (7.x)
```

Quand utiliser quoi : PowerShell 5.1 est présent partout et suffit pour l'administration classique de Windows ; PowerShell 7 est préférable pour les nouveaux scripts (performances, opérateurs supplémentaires, multiplateforme). Certains modules anciens (par exemple des modules propres à Windows Server) ne fonctionnent qu'en 5.1.

### Lancer PowerShell

| Méthode | Action |
|---|---|
| Menu Démarrer | Taper `PowerShell` ou `pwsh`, clic droit, « Exécuter en tant qu'administrateur » |
| Windows + R | `powershell` ou `pwsh` |
| Windows Terminal | Onglet PowerShell |
| Depuis CMD | `powershell` ou `pwsh` |
| Dans l'Explorateur | Maj + clic droit dans un dossier, « Ouvrir dans le terminal » |
| Visual Studio Code | Extension PowerShell (éditeur recommandé en remplacement de l'ISE) |

Vérifier l'élévation :

```powershell
([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
```

#### `powershell.exe` et `pwsh.exe` : paramètres principaux

```text
powershell [-NoProfile] [-NoLogo] [-NonInteractive] [-NoExit] [-ExecutionPolicy <stratégie>] [-WindowStyle <style>] [-File <fichier> [<arguments>]] [-Command <commande>] [-EncodedCommand <base64>] [-Version <version>]
```

| Paramètre | Effet |
|---|---|
| `-NoProfile` | Ne charge pas les profils (démarrage plus rapide, comportement reproductible) |
| `-NoLogo` | Masque la bannière |
| `-NonInteractive` | Pas d'invite interactive : une commande qui demande une saisie échoue |
| `-NoExit` | Reste ouvert après l'exécution |
| `-ExecutionPolicy <p>` | Stratégie d'exécution pour ce processus |
| `-WindowStyle Hidden` | Fenêtre masquée (usage prudent) |
| `-File <script.ps1>` | Exécute un script ; le code de sortie est celui du script |
| `-Command <texte>` | Exécute une commande ; `-Command -` lit l'entrée standard |
| `-EncodedCommand` | Commande encodée en Base64 (UTF-16LE), pour éviter les problèmes de guillemets |
| `-Version 2.0` | Moteur PowerShell 2.0 (fonctionnalité retirée dans les versions récentes de Windows) |

Exemples depuis CMD :

```bat
powershell -NoProfile -Command "Get-Date"
powershell -NoProfile -ExecutionPolicy Bypass -File "C:\Scripts\tache.ps1" -Dossier "D:\Donnees"
pwsh -NoProfile -Command "$PSVersionTable.PSVersion"
```

Entre `-File` et `-Command` : `-File` est plus sûr pour exécuter un script (les arguments sont traités comme des chaînes, le code de retour est celui de `exit`) ; `-Command` évalue du texte comme du code PowerShell (les caractères spéciaux de CMD, comme `|` ou `>`, doivent être protégés).

### Anatomie d'une commande

```powershell
Get-ChildItem -Path C:\Windows -Filter *.exe -File -Recurse
```

| Élément | Rôle |
|---|---|
| `Get-ChildItem` | Cmdlet : `Verbe-Nom` |
| `-Path` | Paramètre nommé, précédé d'un tiret |
| `C:\Windows` | Argument du paramètre |
| `-File`, `-Recurse` | Paramètres de commutation (`switch`) : sans valeur, présents ou absents |

Concepts importants :

- Les noms de cmdlets et de paramètres ne sont pas sensibles à la casse.
- Un paramètre peut être abrégé s'il reste non ambigu (`-Rec` pour `-Recurse`) ; en script, écrire les noms complets.
- Les paramètres positionnels permettent d'omettre le nom : `Get-ChildItem C:\Windows`.
- Les alias sont des noms courts : `gci`, `ls`, `dir` sont des alias de `Get-ChildItem`.
- Les paramètres communs : `-Verbose`, `-Debug`, `-ErrorAction`, `-WarningAction`, `-InformationAction`, `-ErrorVariable`, `-OutVariable`, `-OutBuffer`, `-PipelineVariable`, et pour les cmdlets qui modifient l'état `-WhatIf` et `-Confirm`.

### Découvrir et apprendre : `Get-Command`, `Get-Help`, `Update-Help`, `Get-Member`

#### `Get-Command`

##### Définition

Liste les commandes disponibles (cmdlets, fonctions, alias, applications, scripts) et en donne les informations.

##### Syntaxe

```powershell
Get-Command [[-Name] <noms>] [-Verb <verbes>] [-Noun <noms>] [-Module <modules>] [-CommandType <types>] [-All] [-Syntax] [-ParameterName <noms>]
```

##### Paramètres principaux

| Paramètre | Effet |
|---|---|
| `-Name` | Nom ou motif avec jokers |
| `-Verb`, `-Noun` | Filtre sur le verbe ou le nom |
| `-Module` | Commandes d'un module |
| `-CommandType` | `Cmdlet`, `Function`, `Alias`, `Application`, `ExternalScript` |
| `-Syntax` | Affiche la syntaxe |
| `-ParameterName` | Commandes qui acceptent ce paramètre |
| `-All` | Toutes les occurrences (y compris masquées) |

##### Exemples

```powershell
Get-Command
Get-Command Get-Process
Get-Command -Verb Get -Noun *Net*
Get-Command *service*
Get-Command -Module NetTCPIP
Get-Command -CommandType Application ping*
Get-Command -ParameterName ComputerName
Get-Command Get-ChildItem -Syntax
(Get-Command).Count
```

#### `Get-Help`

##### Définition

Affiche l'aide d'une commande ou d'un sujet conceptuel.

##### Syntaxe

```powershell
Get-Help [[-Name] <nom>] [-Examples] [-Detailed] [-Full] [-Parameter <nom>] [-Online] [-ShowWindow] [-Category <catégorie>]
```

##### Paramètres

| Paramètre | Effet |
|---|---|
| (aucun) | Synopsis, syntaxe, description |
| `-Examples` | Exemples |
| `-Detailed` | Description et exemples |
| `-Full` | Aide complète (paramètres, entrées, sorties, notes) |
| `-Parameter <nom>` | Aide d'un paramètre précis (jokers acceptés) |
| `-Online` | Ouvre la documentation en ligne |
| `-ShowWindow` | Ouvre dans une fenêtre (Windows PowerShell 5.1) |
| `about_*` | Rubriques conceptuelles |

##### Exemples

```powershell
Get-Help Get-Process
Get-Help Get-Process -Examples
Get-Help Get-Process -Parameter Name
Get-Help Get-ChildItem -Full
Get-Help about_Operators
Get-Help about_*
help Get-Service          # fonction `help` : paginée
Get-Help *process*        # recherche
```

##### Lire la syntaxe d'aide

| Notation | Signification |
|---|---|
| `[-Path] <String[]>` | Paramètre positionnel ; `[]` indique qu'il accepte plusieurs valeurs |
| `[-Recurse]` | Paramètre facultatif de commutation |
| `-Name <String>` (sans crochets autour) | Obligatoire |
| `<CommonParameters>` | Paramètres communs |

##### Précautions

Sur une installation neuve, l'aide peut être minimale : exécuter `Update-Help`.

#### `Update-Help`

##### Définition

Télécharge et installe les fichiers d'aide les plus récents pour les modules installés.

##### Disponibilité

Droits administrateur pour les modules système (Windows PowerShell 5.1). Connexion Internet. Dans PowerShell 7, `-Scope CurrentUser` permet une installation sans administrateur.

##### Syntaxe

```powershell
Update-Help [[-Module] <noms>] [-SourcePath <chemin>] [-UICulture <cultures>] [-Force] [-Scope {CurrentUser | AllUsers}]
Save-Help -DestinationPath <chemin> [-Module <noms>]
```

##### Exemples

```powershell
Update-Help
Update-Help -Force
Update-Help -Module Microsoft.PowerShell.* -UICulture fr-FR,en-US
Save-Help -DestinationPath D:\AideHorsLigne
Update-Help -SourcePath D:\AideHorsLigne
```

##### Erreurs fréquentes

Certains modules affichent des erreurs « impossible de mettre à jour l'aide » : sans gravité si l'aide de ces modules n'est pas publiée dans la culture demandée. `-Force` contourne la limite d'une mise à jour par 24 heures.

#### `Get-Member`

##### Définition

Affiche les propriétés, méthodes et événements des objets reçus.

##### Exemples

```powershell
Get-Process | Get-Member
Get-Process | Get-Member -MemberType Property
Get-Date | Get-Member -MemberType Method
"texte" | Get-Member
(Get-Item C:\Windows\notepad.exe) | Get-Member -MemberType Property
```

Ce couple `Get-Command`, `Get-Help`, `Get-Member` est la démarche d'apprentissage de PowerShell : que puis-je faire (`Get-Command`), comment (`Get-Help`), et que contient le résultat (`Get-Member`).

### Alias : `Get-Alias`, `Set-Alias`, `New-Alias`

| Commande | Effet |
|---|---|
| `Get-Alias` | Liste les alias |
| `Get-Alias ls` | Cmdlet associée à un alias |
| `Get-Alias -Definition Get-ChildItem` | Alias d'une cmdlet |
| `New-Alias -Name np -Value notepad` | Crée un alias (erreur s'il existe) |
| `Set-Alias -Name np -Value notepad.exe` | Crée ou modifie un alias |
| `Remove-Alias np` | Supprime (PowerShell 7 ; en 5.1 : `Remove-Item Alias:\np`) |
| `Export-Alias`, `Import-Alias` | Sauvegarde, restaure |

```powershell
Get-Alias ls, dir, cd, cat, cp, mv, rm, cls, echo, type, where, sc
Set-Alias -Name g -Value git
```

Un alias ne peut pas contenir de paramètres : pour cela, créer une fonction. Les alias créés sont limités à la session ; les mettre dans le profil pour les conserver.

Pièges : `sc` est l'alias de `Set-Content` (utiliser `sc.exe` pour le service control), `where` est l'alias de `Where-Object` (utiliser `where.exe`), `curl` et `wget` sont des alias de `Invoke-WebRequest` dans Windows PowerShell 5.1 (utiliser `curl.exe`).

Tableau des alias courants de fichiers et de navigation :

| CMD | PowerShell (alias) | Cmdlet |
|---|---|---|
| `dir` | `dir`, `ls`, `gci` | `Get-ChildItem` |
| `cd`, `chdir` | `cd`, `sl`, `chdir` | `Set-Location` |
| `pwd` | `pwd`, `gl` | `Get-Location` |
| `md` | `md` (fonction), `mkdir` | `New-Item -ItemType Directory` |
| `rd` | `rd`, `rmdir`, `ri`, `rm`, `del`, `erase` | `Remove-Item` |
| `copy` | `copy`, `cp`, `cpi` | `Copy-Item` |
| `move` | `move`, `mv`, `mi` | `Move-Item` |
| `ren` | `ren`, `rni` | `Rename-Item` |
| `type` | `type`, `cat`, `gc` | `Get-Content` |
| `cls` | `cls`, `clear` | `Clear-Host` |
| `echo` | `echo`, `write` | `Write-Output` |
| `tasklist` | `ps`, `gps` | `Get-Process` |
| `taskkill` | `kill`, `spps` | `Stop-Process` |
| `set` | `gv`, `sv`, `$var` | `Get-Variable`, `Set-Variable` |

### Modules

Un module est un ensemble de cmdlets, fonctions et ressources que l'on charge à la demande.

| Commande | Effet |
|---|---|
| `Get-Module` | Modules chargés dans la session |
| `Get-Module -ListAvailable` | Modules installés et disponibles |
| `Import-Module <nom>` | Charge un module (chargement automatique à la première utilisation de l'une de ses commandes) |
| `Remove-Module <nom>` | Décharge |
| `Find-Module <nom>` | Cherche dans PowerShell Gallery |
| `Install-Module <nom> [-Scope CurrentUser]` | Installe depuis la PowerShell Gallery |
| `Update-Module <nom>` | Met à jour |
| `Uninstall-Module <nom>` | Désinstalle |
| `Get-InstalledModule` | Modules installés depuis la Gallery |
| `$env:PSModulePath` | Dossiers où PowerShell cherche les modules |

```powershell
Get-Module -ListAvailable | Select-Object Name, Version | Sort-Object Name
Import-Module NetTCPIP
Get-Command -Module NetTCPIP | Measure-Object
Find-Module -Name PSReadLine
Install-Module -Name Pester -Scope CurrentUser
$env:PSModulePath -split ';'
```

Les modules les plus utiles pour l'administration de Windows 10 et 11, présents d'origine : `Microsoft.PowerShell.Management`, `Microsoft.PowerShell.Utility`, `Microsoft.PowerShell.Security`, `NetTCPIP`, `NetSecurity`, `NetAdapter`, `Storage`, `ScheduledTasks`, `SmbShare`, `DnsClient`, `Defender`, `BitLocker`, `Appx`, `PrintManagement`, `LocalAccounts`, `CimCmdlets`.

Précautions : `Install-Module` télécharge du code depuis Internet et l'exécute : vérifiez l'éditeur et le nombre de téléchargements ; la première utilisation peut demander de faire confiance à la source `PSGallery` et d'installer le fournisseur NuGet. Pour une utilisation en entreprise, utilisez un dépôt interne. Le module `Microsoft.PowerShell.PSResourceGet` (cmdlets `Install-PSResource`, `Find-PSResource`) remplace progressivement `PowerShellGet`.

### Fournisseurs et lecteurs (PSDrive)

Un fournisseur (provider) expose un magasin de données comme un lecteur navigable avec les mêmes commandes que pour les fichiers.

| Lecteur | Fournisseur | Contenu |
|---|---|---|
| `C:`, `D:` | FileSystem | Systèmes de fichiers |
| `HKLM:`, `HKCU:` | Registry | Registre |
| `Env:` | Environment | Variables d'environnement |
| `Variable:` | Variable | Variables PowerShell |
| `Alias:` | Alias | Alias |
| `Function:` | Function | Fonctions |
| `Cert:` | Certificate | Magasins de certificats |
| `WSMan:` | WSMan | Configuration WS-Management (remoting) |

```powershell
Get-PSProvider
Get-PSDrive
Set-Location HKLM:\SOFTWARE\Microsoft
Get-ChildItem Env:
Get-ChildItem Cert:\CurrentUser\My
Get-ChildItem Alias: | Where-Object Definition -like "Get-*"
New-PSDrive -Name Projets -PSProvider FileSystem -Root D:\Projets
Set-Location Projets:
Remove-PSDrive -Name Projets
```

`New-PSDrive` crée un lecteur limité à la session PowerShell ; avec `-Persist`, un lecteur réseau mappé (`-PSProvider FileSystem` et un chemin UNC) est visible dans Windows.

### Stratégie d'exécution (`Get-ExecutionPolicy`, `Set-ExecutionPolicy`)

#### Définition

La stratégie d'exécution détermine quels scripts PowerShell peuvent s'exécuter. Ce n'est pas une frontière de sécurité (elle empêche l'exécution involontaire, pas une attaque délibérée) : un utilisateur peut la contourner.

#### Stratégies

| Stratégie | Effet |
|---|---|
| `Restricted` | Aucun script ; seules les commandes interactives sont autorisées (valeur usuelle par défaut sur les postes clients Windows avec Windows PowerShell 5.1) |
| `AllSigned` | Tous les scripts doivent être signés par un éditeur de confiance |
| `RemoteSigned` | Les scripts locaux s'exécutent ; ceux qui viennent d'Internet ou d'un courriel doivent être signés (valeur par défaut sur Windows Server) |
| `Unrestricted` | Tous les scripts s'exécutent ; avertissement pour ceux qui viennent d'Internet |
| `Bypass` | Rien n'est bloqué, aucun avertissement |
| `Undefined` | Aucune stratégie définie dans cette portée |

#### Portées

| Portée | Effet |
|---|---|
| `MachinePolicy` | Définie par stratégie de groupe pour l'ordinateur (prioritaire) |
| `UserPolicy` | Définie par stratégie de groupe pour l'utilisateur |
| `Process` | Session PowerShell courante seulement |
| `CurrentUser` | Utilisateur courant (registre `HKCU`) |
| `LocalMachine` | Tous les utilisateurs (droits administrateur) |

L'ordre de précédence va de `MachinePolicy` à `LocalMachine`.

#### Exemples

```powershell
Get-ExecutionPolicy
Get-ExecutionPolicy -List
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
Set-ExecutionPolicy Bypass -Scope Process -Force
Unblock-File -Path .\script_telecharge.ps1
Get-Item .\script_telecharge.ps1 -Stream Zone.Identifier -ErrorAction SilentlyContinue
```

`Unblock-File` retire la marque d'origine Internet (flux `Zone.Identifier`) d'un fichier téléchargé.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « L'exécution de scripts est désactivée sur ce système » | Stratégie `Restricted` | `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser` |
| « n'est pas signé numériquement » | `AllSigned` ou `RemoteSigned` avec un script téléchargé | Signer, ou `Unblock-File` après vérification |
| « Le paramètre ne peut pas être modifié : une stratégie de groupe le remplace » | `MachinePolicy` ou `UserPolicy` définie | Contacter l'administrateur du domaine |

#### Précautions

Ne passez pas en `Bypass` ou `Unrestricted` de façon permanente. Préférez `RemoteSigned` pour `CurrentUser`, ou `-ExecutionPolicy Bypass` ponctuellement pour une commande, avec un script dont vous avez vérifié le contenu.

### Profils PowerShell

Un profil est un script exécuté au démarrage de chaque session pour configurer l'environnement (alias, fonctions, invite, modules).

| Variable | Profil |
|---|---|
| `$PROFILE` | Utilisateur courant, hôte courant |
| `$PROFILE.CurrentUserAllHosts` | Utilisateur courant, tous les hôtes |
| `$PROFILE.AllUsersCurrentHost` | Tous les utilisateurs, hôte courant |
| `$PROFILE.AllUsersAllHosts` | Tous les utilisateurs, tous les hôtes |

Emplacements usuels : `Documents\WindowsPowerShell\Microsoft.PowerShell_profile.ps1` (5.1) et `Documents\PowerShell\Microsoft.PowerShell_profile.ps1` (7.x).

```powershell
$PROFILE
Test-Path $PROFILE
New-Item -Path $PROFILE -ItemType File -Force
notepad $PROFILE
```

Exemple de contenu :

```powershell
Set-Alias -Name np -Value notepad
function ll { Get-ChildItem -Force @args }
function prompt { "PS $($PWD.Path)`n> " }
$env:PROJETS = "D:\Projets"
```

Pour charger le profil sans redémarrer : `. $PROFILE`. Pour démarrer sans profil (diagnostic) : `pwsh -NoProfile`. Les profils s'exécutent à chaque démarrage : un profil lent ralentit la console ; un profil modifié par un tiers peut exécuter du code à votre insu (protégez les droits d'écriture du fichier).

### Les flux de sortie et les commandes `Write-*`

PowerShell dispose de six flux de sortie numérotés.

| Numéro | Flux | Cmdlet | Affichage par défaut |
|---|---|---|---|
| 1 | Success (sortie) | `Write-Output` | Oui, et c'est ce qui passe dans le pipeline |
| 2 | Error | `Write-Error` | Oui |
| 3 | Warning | `Write-Warning` | Oui |
| 4 | Verbose | `Write-Verbose` | Non (si `-Verbose` ou `$VerbosePreference = 'Continue'`) |
| 5 | Debug | `Write-Debug` | Non (si `-Debug` ou `$DebugPreference`) |
| 6 | Information | `Write-Information` | Non (sauf `-InformationAction Continue` ; `Write-Host` y écrit aussi) |

#### Cmdlets

| Cmdlet | Usage |
|---|---|
| `Write-Output` | Envoie des objets dans le pipeline (équivaut à simplement écrire la valeur) |
| `Write-Host` | Affiche à l'écran, avec couleurs (`-ForegroundColor`, `-BackgroundColor`, `-NoNewline`) ; n'est pas destiné au pipeline |
| `Write-Verbose` | Messages de suivi détaillé |
| `Write-Debug` | Messages de débogage |
| `Write-Warning` | Avertissements |
| `Write-Error` | Erreur non fatale ; `-ErrorAction Stop` ou `throw` pour une erreur qui interrompt |
| `Write-Information` | Messages structurés, avec marqueurs (`-Tags`) |
| `Write-Progress` | Barre de progression |

```powershell
Write-Output "Bonjour"
Write-Host "Succès" -ForegroundColor Green
Write-Warning "Espace disque faible"
Write-Verbose "Détail du traitement" -Verbose
Write-Error "Fichier introuvable"
Write-Information "Étape 1 terminée" -InformationAction Continue
Write-Progress -Activity "Traitement" -Status "En cours" -PercentComplete 40
```

#### Variables de préférence

| Variable | Valeurs usuelles |
|---|---|
| `$ErrorActionPreference` | `Continue` (défaut), `Stop`, `SilentlyContinue`, `Inquire`, `Ignore` |
| `$WarningPreference`, `$VerbosePreference`, `$DebugPreference`, `$InformationPreference` | `SilentlyContinue`, `Continue`, `Stop`, `Inquire` |
| `$ProgressPreference` | `Continue`, `SilentlyContinue` (désactiver accélère certains téléchargements en 5.1) |
| `$ConfirmPreference`, `$WhatIfPreference` | Confirmation et simulation globales |

#### Redirection de flux

| Syntaxe | Effet |
|---|---|
| `commande > fichier` | Flux 1 vers un fichier (écrase) |
| `commande >> fichier` | Ajoute |
| `commande 2> erreurs.txt` | Flux 2 (erreurs) |
| `commande 2>&1` | Erreurs dans la sortie |
| `commande 3>&1`, `4>&1`, `5>&1`, `6>&1` | Redirige ces flux vers la sortie |
| `commande *> tout.txt` | Tous les flux |
| `commande > $null` | Supprime la sortie |
| `commande 2> $null` | Supprime les erreurs |

Attention à l'encodage de `>` : en Windows PowerShell 5.1, `>` écrit en UTF-16 ; PowerShell 7 écrit en UTF-8 sans BOM. Pour maîtriser l'encodage, utiliser `Out-File -Encoding` ou `Set-Content -Encoding`.

#### Différence entre `Write-Output` et `Write-Host`

```powershell
function Test-Sortie {
    Write-Host "Message pour l'écran"
    Write-Output "Valeur pour le pipeline"
}
$resultat = Test-Sortie
$resultat   # contient seulement « Valeur pour le pipeline »
```

Règle : utiliser `Write-Output` (ou simplement la valeur) pour les données, `Write-Host` pour un message destiné à l'utilisateur, `Write-Verbose` pour le suivi détaillé.

### Exécuter des scripts et des programmes externes

#### Scripts

```powershell
.\script.ps1                       # le dossier courant n'est pas dans le chemin de recherche : .\ est obligatoire
.\script.ps1 -Dossier D:\Donnees
& "C:\Mes Scripts\script.ps1"      # opérateur d'appel : chemins avec espaces
. .\fonctions.ps1                  # « dot-sourcing » : charge les fonctions dans la session courante
```

#### Programmes et commandes CMD

```powershell
ping 8.8.8.8
ipconfig /all
cmd /c "dir /b & echo fin"
& "C:\Program Files\Mon Appli\appli.exe" --option
$LASTEXITCODE        # code de sortie du dernier programme externe
$?                   # True si la dernière commande a réussi
```

Pour passer des arguments avec beaucoup de caractères spéciaux à un programme externe : `--%` (arrêt de l'analyse) :

```powershell
icacls --% "C:\Partage" /grant Comptabilite:(OI)(CI)M
```

Les commandes internes de CMD (`dir /b`, `copy`) ne sont pas disponibles directement ; utilisez `cmd /c "..."` ou les cmdlets équivalentes.

#### Commandes qui échouent à cause de conflits d'alias

```powershell
sc.exe query Spooler
where.exe notepad
curl.exe -I https://exemple.org
```

### Bases de la syntaxe

| Élément | Syntaxe | Exemple |
|---|---|---|
| Commentaire sur une ligne | `#` | `# commentaire` |
| Commentaire de bloc | `<# ... #>` | `<# plusieurs lignes #>` |
| Continuation de ligne | Accent grave `` ` `` en fin de ligne, ou lignes qui se terminent par un opérateur, `|`, `,`, `(`, `{` | `Get-Process \| Where-Object CPU -gt 10` |
| Séparateur d'instructions | `;` | `$a = 1; $b = 2` |
| Chaîne littérale | `'texte $non-evalué'` | `'C:\Utilisateurs\$nom'` |
| Chaîne avec expansion | `"texte $variable"` | `"Bonjour $nom"` |
| Expression dans une chaîne | `"$(commande)"` | `"Il y a $((Get-Process).Count) processus"` |
| Échappement | Accent grave `` ` `` | `` "Une `"citation`"" `` ; `` `n `` saut de ligne, `` `t `` tabulation |
| Bloc de script | `{ ... }` | `{ $_ * 2 }` |
| Variable | `$nom` | `$prenom = "Alice"` |
| Variable d'environnement | `$env:NOM` | `$env:USERNAME` |
| Variable automatique | `$_`, `$PSItem`, `$?`, `$PWD`, `$HOME`, `$PSScriptRoot`, `$args`, `$null`, `$true`, `$false` | |
| Opérateur de sous-expression | `$( )` | `"$(Get-Date)"` |
| Opérateur de groupe | `( )` | `(Get-Date).Year` |
| Opérateur de tableau | `@( )` | `@(1,2,3)` |
| Opérateur de hashtable | `@{ }` | `@{ Nom = 'Alice' }` |
| Opérateur d'appel | `&` | `& $commande` |

#### Opérateurs de comparaison (introduction)

| Opérateur | Sens |
|---|---|
| `-eq`, `-ne` | Égal, différent |
| `-gt`, `-ge`, `-lt`, `-le` | Supérieur, supérieur ou égal, inférieur, inférieur ou égal |
| `-like`, `-notlike` | Comparaison avec jokers |
| `-match`, `-notmatch` | Expression régulière |
| `-contains`, `-notcontains` | Une collection contient une valeur |
| `-in`, `-notin` | Une valeur appartient à une collection |
| `-and`, `-or`, `-not`, `!`, `-xor` | Logiques |
| `-is`, `-isnot` | Test de type |
| `-ceq`, `-clike`, `-cmatch` | Versions sensibles à la casse |

Les comparaisons sont insensibles à la casse par défaut. Ces opérateurs seront détaillés dans la section [PowerShell : conditions et boucles](#powershell--conditions-et-boucles).

### Historique, complétion et raccourcis

| Fonction | Commande ou raccourci |
|---|---|
| Complétion des commandes, paramètres, chemins | `Tab` ; `Maj + Tab` en sens inverse ; `Ctrl + Espace` affiche les choix |
| Historique de session | `Get-History`, `Invoke-History <id>`, `r <id>` |
| Historique persistant (PSReadLine) | Flèche haut, `Ctrl + R` (recherche inversée) ; fichier `(Get-PSReadLineOption).HistorySavePath` |
| Effacer l'écran | `cls` ou `Clear-Host` |
| Interrompre | `Ctrl + C` |
| Enregistrer une session | `Start-Transcript -Path .\session.txt` ... `Stop-Transcript` |
| Prédictions de saisie (PSReadLine 2.1 et suivants) | `Set-PSReadLineOption -PredictionSource History` |
| Lister les raccourcis | `Get-PSReadLineKeyHandler` |

Précaution : l'historique persistant peut contenir des mots de passe saisis en clair dans une commande ; ne passez pas de secrets en argument.

### Pièges fréquents du chapitre

- Confondre `Write-Host` (affichage) et `Write-Output` (données).
- Oublier `.\` pour exécuter un script du dossier courant.
- Utiliser un alias de CMD sans vérifier son comportement dans PowerShell (`sc`, `where`, `curl`).
- Croire que la stratégie d'exécution protège contre un script malveillant.
- Copier un script depuis Internet sans le lire.
- Ne pas distinguer `powershell.exe` et `pwsh.exe`.
- Utiliser `Install-Module` sans vérifier l'éditeur.

## PowerShell : navigation et gestion de fichiers

### Objectifs d'apprentissage

- Se déplacer et lister avec `Get-Location`, `Set-Location`, `Get-ChildItem`.
- Créer, copier, déplacer, renommer, supprimer des fichiers et dossiers.
- Lire et écrire des fichiers texte avec le bon encodage.
- Utiliser les caractères génériques, la récursivité, les filtres et les chemins.
- Simuler une action destructive avec `-WhatIf`.

### Chemins, jokers et lecteurs

| Notion | Détail |
|---|---|
| Séparateurs | `\` et `/` sont acceptés sous Windows |
| Chemins relatifs | `.` dossier courant, `..` parent, `~` dossier personnel |
| Lecteurs | `C:`, `D:`, lecteurs PSDrive |
| Chemins UNC | `\\serveur\partage\dossier` accepté directement (contrairement à `cd` de CMD) |
| Variables utiles | `$PWD`, `$HOME`, `$env:USERPROFILE`, `$env:TEMP`, `$env:APPDATA`, `$PSScriptRoot` |
| `-Path` | Accepte les jokers `*`, `?`, `[a-c]` |
| `-LiteralPath` | Chemin pris tel quel (obligatoire si le nom contient `[` ou `]`) |
| Espaces | Entourer de guillemets : `"C:\Program Files"` |

```powershell
$PWD
$HOME
$env:TEMP
Join-Path $HOME "Documents"
Split-Path "C:\Windows\System32\notepad.exe" -Parent
Split-Path "C:\Windows\System32\notepad.exe" -Leaf
Resolve-Path ..\Documents
Test-Path C:\Windows
Test-Path C:\Windows\notepad.exe -PathType Leaf
Test-Path C:\Windows -PathType Container
```

Fonctions de la classe .NET `System.IO.Path` (utiles quand les cmdlets ne suffisent pas) :

```powershell
[System.IO.Path]::GetExtension("rapport.final.pdf")
[System.IO.Path]::GetFileNameWithoutExtension("rapport.final.pdf")
[System.IO.Path]::GetTempFileName()
```

### `Get-Location`, `Set-Location`, `Push-Location`, `Pop-Location`

#### Définition

`Get-Location` renvoie le dossier courant ; `Set-Location` change de dossier ; `Push-Location` mémorise le dossier courant dans une pile avant de changer ; `Pop-Location` revient.

#### Disponibilité

PowerShell 5.1 et 7. Aucun privilège particulier. Alias : `pwd` et `gl` ; `cd`, `chdir` et `sl` ; `pushd` ; `popd`.

#### Syntaxe

```powershell
Get-Location [-PSDrive <noms>] [-PSProvider <noms>] [-Stack]
Set-Location [-Path] <chemin> [-PassThru]
Set-Location -LiteralPath <chemin>
Push-Location [[-Path] <chemin>] [-StackName <nom>] [-PassThru]
Pop-Location [-StackName <nom>] [-PassThru]
```

#### Exemples simples

```powershell
Get-Location
Set-Location C:\Windows
cd ..
cd ~
```

#### Exemples intermédiaires

```powershell
Push-Location C:\Windows\System32
Get-Location
Pop-Location
Set-Location D:            # change de lecteur sans /d
Set-Location HKCU:\Software
Set-Location \\serveur\partage
```

#### Exemples avancés

```powershell
Push-Location $PSScriptRoot
try {
    # travail dans le dossier du script
} finally {
    Pop-Location
}
Get-Location -Stack
cd -    # retour au dossier précédent (PowerShell 6.2 et suivants)
cd +    # avance dans l'historique de dossiers
```

#### Résultats attendus

`Get-Location` renvoie un objet `PathInfo` avec les propriétés `Path`, `Drive`, `Provider`. L'invite affiche le chemin.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Impossible de trouver le chemin ... car il n'existe pas » | Chemin erroné | `Test-Path`, `Get-ChildItem` |
| Nom avec crochets mal interprété | Jokers de `-Path` | `-LiteralPath` |
| `cd` avec espaces | Chemin non entouré de guillemets | `cd "C:\Program Files"` |

#### Précautions

Un script qui change de dossier doit le restaurer (`try/finally`) pour ne pas perturber l'appelant.

#### Commandes associées

`pushd`, `popd`, `cd`, `Get-PSDrive`.

### `Get-ChildItem`

#### Définition

Liste les éléments enfants d'un emplacement : fichiers et dossiers du système de fichiers, mais aussi clés du registre, certificats, variables, selon le fournisseur.

#### Disponibilité

PowerShell 5.1 et 7. Aucun privilège particulier (les dossiers protégés renvoient « Accès refusé »). Alias : `dir`, `ls`, `gci`.

#### Syntaxe

```powershell
Get-ChildItem [[-Path] <chemins>] [[-Filter] <filtre>] [-Include <motifs>] [-Exclude <motifs>] [-Recurse] [-Depth <n>] [-Force] [-Name] [-Attributes <attributs>] [-Directory] [-File] [-Hidden] [-ReadOnly] [-System] [-LiteralPath <chemins>] [-FollowSymlink]
```

#### Paramètres principaux

| Paramètre | Effet |
|---|---|
| `-Path` | Chemin ou motif (jokers) |
| `-LiteralPath` | Chemin littéral |
| `-Filter` | Filtre rapide, géré par le fournisseur (un seul motif, syntaxe de jokers du système de fichiers) |
| `-Include`, `-Exclude` | Motifs multiples, filtrés par PowerShell ; `-Include` ne fonctionne qu'avec `-Recurse` ou un chemin se terminant par `*` |
| `-Recurse` | Parcourt les sous-dossiers |
| `-Depth <n>` | Limite la récursivité à n niveaux (avec `-Recurse`) |
| `-Force` | Inclut les fichiers cachés et système |
| `-File`, `-Directory` | Seulement les fichiers, seulement les dossiers |
| `-Hidden`, `-ReadOnly`, `-System` | Filtres sur les attributs |
| `-Attributes` | Expression d'attributs : `Hidden`, `!Directory`, `Directory,Hidden` |
| `-Name` | Renvoie seulement les noms (chaînes) |
| `-ErrorAction SilentlyContinue` | Ignore les erreurs d'accès |

#### Propriétés des objets renvoyés (fichiers)

`Name`, `BaseName`, `Extension`, `FullName`, `DirectoryName`, `Directory`, `Length` (octets), `LastWriteTime`, `CreationTime`, `LastAccessTime`, `Attributes`, `Mode`, `IsReadOnly`, `LinkType`, `Target`.

Colonne `Mode` : `d` dossier, `a` archive, `r` lecture seule, `h` caché, `s` système, `l` lien (point d'analyse).

#### Exemples simples

```powershell
Get-ChildItem
Get-ChildItem C:\Windows
Get-ChildItem -Force
dir *.txt
```

#### Exemples intermédiaires

```powershell
Get-ChildItem -Path C:\Windows\System32 -Filter *.dll -File
Get-ChildItem -Directory
Get-ChildItem -Recurse -Filter *.log
Get-ChildItem -Recurse -Include *.jpg, *.png
Get-ChildItem -Recurse -Depth 2
Get-ChildItem -Name
Get-ChildItem -Hidden -Force
```

#### Exemples avancés

```powershell
# Dix fichiers les plus volumineux d'un dossier
Get-ChildItem -Path C:\Users -Recurse -File -ErrorAction SilentlyContinue |
    Sort-Object Length -Descending |
    Select-Object -First 10 FullName, @{Name='Mo'; Expression={[math]::Round($_.Length / 1MB, 1)}}

# Fichiers modifiés depuis moins de 7 jours
Get-ChildItem -Recurse -File | Where-Object { $_.LastWriteTime -gt (Get-Date).AddDays(-7) }

# Taille totale d'un dossier en Mo
(Get-ChildItem -Recurse -File -ErrorAction SilentlyContinue | Measure-Object -Property Length -Sum).Sum / 1MB

# Compter les fichiers par extension
Get-ChildItem -Recurse -File | Group-Object Extension | Sort-Object Count -Descending | Select-Object Count, Name -First 10

# Liens symboliques et jonctions
Get-ChildItem -Force | Where-Object { $_.LinkType }
```

Les cmdlets `Sort-Object`, `Select-Object`, `Where-Object`, `Group-Object`, `Measure-Object` sont détaillées dans la section [PowerShell : objets et pipelines](#powershell--objets-et-pipelines). Les constantes `KB`, `MB`, `GB`, `TB` sont des multiplicateurs intégrés à la syntaxe (`1MB` = 1 048 576).

#### Différence entre `-Filter` et `-Include`

| Critère | `-Filter` | `-Include` |
|---|---|---|
| Qui filtre | Le fournisseur (plus rapide) | PowerShell, après lecture |
| Nombre de motifs | Un seul | Plusieurs |
| Condition | Aucune | Fonctionne avec `-Recurse` ou `Path` finissant par `*` |
| Usage | Un seul type de fichier sur de gros volumes | Plusieurs types |

#### Résultats attendus

Un tableau (nom, mode, dernière modification, taille, nom). Si le dossier est vide, aucune sortie.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Accès au chemin refusé » en récursif | Dossiers protégés | `-ErrorAction SilentlyContinue` |
| `-Include` ne renvoie rien | Pas de `-Recurse` ni de `*` final | `Get-ChildItem C:\Dossier\* -Include *.txt` ou `-Recurse` |
| Boucle infinie en récursif | Jonctions qui créent des cycles | Ne pas suivre les liens (comportement par défaut en 7) ; `-Depth` |
| Résultat très long | Récursion sur un lecteur entier | Limiter le dossier ou la profondeur |

#### Précautions

Une exploration récursive de `C:\` est longue : limitez-la à un dossier. Pour de très gros volumes, les cmdlets de listing de PowerShell sont plus lentes que `robocopy /l` ou `dir /s /b` ; envisagez `[System.IO.Directory]::EnumerateFiles`.

#### Commandes associées

`dir`, `Get-Item`, `Test-Path`, `Get-PSDrive`.

### `Get-Item` et `Get-ItemProperty`

| Cmdlet | Rôle | Exemple |
|---|---|---|
| `Get-Item` | Renvoie l'élément lui-même (fichier ou dossier), non son contenu | `Get-Item C:\Windows\notepad.exe` |
| `Get-ItemProperty` | Lit les propriétés d'un élément (attributs, valeurs du registre) | `Get-ItemProperty C:\Windows\notepad.exe` |
| `Set-ItemProperty` | Modifie une propriété | `Set-ItemProperty .\f.txt -Name IsReadOnly -Value $true` |
| `Get-ItemPropertyValue` | Valeur d'une propriété seule | `Get-ItemPropertyValue .\f.txt -Name LastWriteTime` |

```powershell
Get-Item C:\Windows | Select-Object FullName, CreationTime, Attributes
(Get-Item C:\Windows\notepad.exe).VersionInfo
(Get-Item C:\Windows\notepad.exe).VersionInfo.FileVersion
Get-Item .\fichier.txt -Stream *
Set-ItemProperty .\fichier.txt -Name Attributes -Value 'ReadOnly,Hidden'
(Get-Item .\fichier.txt).LastWriteTime = Get-Date
```

`Get-Item -Stream *` liste les flux de données alternatifs NTFS (par exemple `Zone.Identifier`).

### `New-Item`

#### Définition

Crée un fichier, un dossier, un lien symbolique, une jonction, un lien physique, ou un élément d'un autre fournisseur (clé de registre, variable...).

#### Syntaxe

```powershell
New-Item [-Path] <chemins> [-ItemType <type>] [-Value <objet>] [-Force] [-Name <nom>]
```

| Paramètre | Effet |
|---|---|
| `-ItemType File` ou `Directory` | Type d'élément |
| `-ItemType SymbolicLink` | Lien symbolique (droits administrateur ou mode développeur) |
| `-ItemType Junction` | Jonction (dossiers locaux) |
| `-ItemType HardLink` | Lien physique (fichier, même volume) |
| `-Value` | Contenu du fichier, ou cible d'un lien (`-Target` en alias selon version) |
| `-Force` | Crée les dossiers intermédiaires, écrase un fichier existant (le vide) |

#### Exemples simples

```powershell
New-Item -ItemType Directory -Path .\essai
New-Item -ItemType File -Path .\essai\note.txt
mkdir .\essai2
```

#### Exemples intermédiaires

```powershell
New-Item -ItemType File -Path .\essai\bonjour.txt -Value "Bonjour le monde"
New-Item -ItemType Directory -Path .\Projet\src\modules -Force
'src','docs','tests' | ForEach-Object { New-Item -ItemType Directory -Path ".\Projet\$_" -Force }
```

#### Exemples avancés

```powershell
New-Item -ItemType SymbolicLink -Path .\lien.txt -Target .\original.txt
New-Item -ItemType Junction -Path C:\Jeux -Target D:\Jeux
New-Item -ItemType HardLink -Path .\copie_dure.txt -Target .\original.txt
New-Item -Path $PROFILE -ItemType File -Force
1..12 | ForEach-Object { New-Item -ItemType Directory -Path ("Compta\2026\{0:00}" -f $_) -Force }
```

#### Précautions

`New-Item -ItemType File -Force` sur un fichier existant le vide sans avertissement. Pour créer sans risque : `if (-not (Test-Path $chemin)) { New-Item ... }`.

#### Commandes associées

`mkdir`, `md`, `Set-Content`, `mklink`.

### `Copy-Item`

#### Définition

Copie des fichiers et des dossiers.

#### Syntaxe

```powershell
Copy-Item [-Path] <chemins> [[-Destination] <chemin>] [-Recurse] [-Force] [-Container] [-Filter <f>] [-Include <m>] [-Exclude <m>] [-PassThru] [-LiteralPath <chemins>] [-FromSession <s>] [-ToSession <s>]
```

#### Paramètres

| Paramètre | Effet |
|---|---|
| `-Recurse` | Copie aussi le contenu des dossiers (obligatoire pour une arborescence) |
| `-Force` | Écrase les fichiers en lecture seule et crée les dossiers manquants |
| `-Exclude`, `-Include`, `-Filter` | Filtres |
| `-PassThru` | Renvoie les éléments copiés |
| `-FromSession`, `-ToSession` | Copie vers ou depuis une session distante (remoting) |
| `-WhatIf`, `-Confirm` | Simulation, confirmation |

#### Exemples simples

```powershell
Copy-Item .\rapport.txt .\sauvegarde.txt
Copy-Item *.txt D:\Copies
Copy-Item .\rapport.txt -Destination D:\Copies\
```

#### Exemples intermédiaires

```powershell
Copy-Item -Path C:\Donnees -Destination D:\Sauvegarde -Recurse
Copy-Item -Path C:\Donnees\* -Destination D:\Sauvegarde -Recurse -Force
Copy-Item C:\Donnees\* D:\Sauvegarde -Recurse -Exclude *.tmp, *.log
Copy-Item .\rapport.txt D:\Copies -WhatIf
```

Subtilité : `Copy-Item C:\Src D:\Dst -Recurse` crée `D:\Dst` s'il n'existe pas (copie du contenu) ; s'il existe, crée `D:\Dst\Src`. L'écriture `C:\Src\*` copie uniquement le contenu dans le dossier de destination.

#### Exemples avancés

```powershell
$destination = "D:\Sauvegarde\$(Get-Date -Format 'yyyy-MM-dd')"
New-Item -ItemType Directory -Path $destination -Force | Out-Null
Copy-Item -Path C:\Donnees\* -Destination $destination -Recurse -Force -PassThru |
    Measure-Object | Select-Object -ExpandProperty Count
```

Pour copier en conservant les ACL et les horodatages, ou pour de gros volumes : `robocopy` reste plus adapté.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Le dossier de destination n'est pas créé | `-Force` absent pour des niveaux manquants | `New-Item -Force` avant, ou `-Force` |
| Dossier copié vide | Absence de `-Recurse` | Ajouter `-Recurse` |
| « Le fichier existe déjà » | Écrasement sans `-Force` pour fichier en lecture seule | `-Force` |
| Arborescence imbriquée en double | Destination existante | Voir subtilité ci-dessus |

#### Précautions

`-Force` écrase sans confirmation. Faites un `-WhatIf` d'abord. `Copy-Item` ne copie pas les ACL de manière fiable et ne gère pas les chemins très longs aussi bien que `robocopy`.

#### Commandes associées

`robocopy`, `xcopy`, `Move-Item`.

### `Move-Item` et `Rename-Item`

#### `Move-Item`

```powershell
Move-Item [-Path] <chemins> [[-Destination] <chemin>] [-Force] [-Filter <f>] [-Include <m>] [-Exclude <m>] [-PassThru]
```

```powershell
Move-Item .\rapport.txt D:\Archives\
Move-Item *.log .\Logs\
Move-Item .\ancien .\nouveau              # renomme si la destination n'existe pas
Move-Item -Path .\*.tmp -Destination C:\Corbeille -Force -WhatIf
```

`Move-Item` peut déplacer entre lecteurs ; `-Force` écrase les fichiers existants.

#### `Rename-Item`

```powershell
Rename-Item [-Path] <chemin> [-NewName] <nom> [-Force] [-PassThru]
```

Le nouveau nom ne contient pas de chemin.

```powershell
Rename-Item .\ancien.txt nouveau.txt
Get-ChildItem *.jpeg | Rename-Item -NewName { $_.Name -replace '\.jpeg$', '.jpg' }
Get-ChildItem *.txt | Rename-Item -NewName { $_.BaseName + '_v2' + $_.Extension }

# Numérotation
$i = 1
Get-ChildItem *.jpg | Sort-Object Name | ForEach-Object {
    Rename-Item $_.FullName -NewName ("voyage_{0:000}.jpg" -f $i)
    $i++
}
```

Précaution : le renommage en masse échoue si deux fichiers ont le même nouveau nom ; simulez avec `-WhatIf`.

### `Remove-Item`

#### Définition

Supprime des fichiers, des dossiers et d'autres éléments (clés de registre, variables, alias).

#### Syntaxe

```powershell
Remove-Item [-Path] <chemins> [-Recurse] [-Force] [-Filter <f>] [-Include <m>] [-Exclude <m>] [-LiteralPath <chemins>] [-WhatIf] [-Confirm]
```

| Paramètre | Effet |
|---|---|
| `-Recurse` | Supprime le contenu des dossiers sans demander de confirmation pour les éléments enfants |
| `-Force` | Supprime aussi les fichiers cachés, système, en lecture seule |
| `-WhatIf` | Simule |
| `-Confirm` | Demande confirmation pour chaque élément |

#### Exemples

```powershell
Remove-Item .\fichier.txt
Remove-Item .\*.tmp
Remove-Item .\dossier -Recurse
Remove-Item .\dossier -Recurse -Force
Remove-Item .\dossier -Recurse -WhatIf
Get-ChildItem C:\Temp -Recurse -File | Where-Object LastWriteTime -lt (Get-Date).AddDays(-30) | Remove-Item -WhatIf
```

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Invite de confirmation pour un dossier non vide | `-Recurse` absent | Ajouter `-Recurse` (après `-WhatIf`) |
| « L'accès est refusé » | Fichier utilisé ou droits | Fermer l'application, console administrateur, `takeown` |
| Nom avec `[` | Jokers | `-LiteralPath` |

#### Précautions

La suppression est définitive : pas de Corbeille. Commandes dangereuses : `Remove-Item * -Recurse -Force` dans le mauvais dossier. Procédure : vérifier `Get-Location`, remplacer la suppression par `Get-ChildItem` pour voir ce qui serait concerné, ajouter `-WhatIf`, puis exécuter. Pour envoyer vers la Corbeille : module tiers ou API Visual Basic (`Add-Type -AssemblyName Microsoft.VisualBasic`; `[Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile($chemin,'OnlyErrorDialogs','SendToRecycleBin')`).

#### Commandes associées

`Clear-Item`, `del`, `rd`.

### `Set-Item` et `Clear-Item`

Ces cmdlets s'appliquent aux éléments de fournisseurs qui gèrent des valeurs : variables d'environnement, alias, fonctions, registre (clé par défaut), `WSMan`. Elles ne modifient pas le contenu d'un fichier (utiliser `Set-Content`).

```powershell
Set-Item -Path Env:\PROJETS -Value "D:\Projets"
Set-Item -Path Alias:\np -Value notepad
Set-Item -Path Function:\bonjour -Value { "Bonjour" }
Clear-Item -Path Env:\PROJETS
```

### `Get-Content`, `Set-Content`, `Add-Content`, `Clear-Content`

#### `Get-Content`

##### Définition

Lit le contenu d'un fichier, ligne par ligne par défaut (un tableau de chaînes).

##### Syntaxe

```powershell
Get-Content [-Path] <chemins> [-TotalCount <n>] [-Tail <n>] [-Wait] [-Raw] [-Encoding <encodage>] [-ReadCount <n>] [-Delimiter <chaîne>] [-Stream <nom>]
```

| Paramètre | Effet |
|---|---|
| `-TotalCount <n>` (alias `-Head`) | Les n premières lignes |
| `-Tail <n>` | Les n dernières lignes |
| `-Wait` | Continue à lire les lignes ajoutées (suivi de journal, comme `tail -f`) |
| `-Raw` | Renvoie un seul texte (chaîne) |
| `-Encoding` | Encodage de lecture |
| `-ReadCount <n>` | Nombre de lignes par bloc (0 = tout d'un coup : plus rapide) |

```powershell
Get-Content .\journal.txt
Get-Content .\journal.txt -TotalCount 10
Get-Content .\journal.txt -Tail 20
Get-Content .\journal.txt -Tail 10 -Wait
Get-Content .\journal.txt -Raw
Get-Content .\journal.txt | Select-String "erreur"
(Get-Content .\journal.txt).Count
(Get-Content .\journal.txt -Raw).Length
Get-Content C:\Windows\System32\drivers\etc\hosts | Where-Object { $_ -notmatch '^\s*#' -and $_.Trim() }
```

Précautions : `Get-Content` charge tout en mémoire sans `-ReadCount` approprié ; pour de très gros fichiers, utilisez `-ReadCount 1000` ou `[System.IO.File]::ReadLines()`. L'option `-Raw` est indispensable pour remplacer du texte sur plusieurs lignes.

#### `Set-Content`

Écrit (remplace) le contenu d'un fichier.

```powershell
Set-Content -Path .\note.txt -Value "Ligne 1"
Set-Content -Path .\note.txt -Value "Ligne 1","Ligne 2","Ligne 3"
Get-Content .\config.txt | ForEach-Object { $_ -replace 'ancien','nouveau' } | Set-Content .\config_modifie.txt
Set-Content .\data.txt "texte" -Encoding UTF8
```

#### `Add-Content`

Ajoute à la fin (crée le fichier s'il n'existe pas).

```powershell
Add-Content -Path .\journal.txt -Value "$(Get-Date -Format s) Début du traitement"
"Ligne ajoutée" | Add-Content .\note.txt
```

#### `Clear-Content`

Vide le contenu sans supprimer le fichier.

```powershell
Clear-Content .\journal.txt
```

#### Encodage : un point critique

| Cmdlet | Windows PowerShell 5.1 | PowerShell 7 |
|---|---|---|
| `Set-Content`, `Add-Content` | ANSI (page de codes du système, `Default`) | UTF-8 sans BOM |
| `Out-File`, `>` | UTF-16 LE avec BOM | UTF-8 sans BOM |
| `Get-Content` | Détecte le BOM ; sans BOM, ANSI | UTF-8 sans BOM par défaut |

Valeurs du paramètre `-Encoding` : `ASCII`, `UTF8` (avec BOM en 5.1, sans BOM en 7), `UTF8BOM`, `UTF8NoBOM` (PowerShell 7), `Unicode` (UTF-16 LE), `BigEndianUnicode`, `UTF32`, `Default` (ANSI, 5.1), `OEM`.

Conseil : indiquer `-Encoding` explicitement dans les scripts partagés. Pour un fichier lu par des outils en UTF-8 sans BOM en 5.1 :

```powershell
[System.IO.File]::WriteAllText("$PWD\fichier.txt", "contenu accentué", (New-Object System.Text.UTF8Encoding $false))
```

### `Out-File` et redirection

```powershell
Get-Process | Out-File .\processus.txt
Get-Process | Out-File .\processus.txt -Append -Encoding utf8
Get-ChildItem | Out-File .\liste.txt -Width 200
Get-Process > .\processus.txt
Get-Process >> .\processus.txt
```

`Out-File` écrit la représentation de l'affichage (formatée comme à l'écran) : les lignes peuvent être tronquées si la largeur est insuffisante (`-Width`). Pour écrire des données structurées, utiliser `Export-Csv` ou `ConvertTo-Json` (voir la section [PowerShell : fichiers et formats de données](#powershell--fichiers-et-formats-de-données)).

### `Test-Path`, `Get-FileHash`, `Compress-Archive`, `Expand-Archive`

#### `Test-Path`

```powershell
Test-Path .\fichier.txt
Test-Path .\dossier -PathType Container
Test-Path .\fichier.txt -PathType Leaf
Test-Path HKLM:\SOFTWARE\Microsoft
if (-not (Test-Path D:\Sauvegarde)) { New-Item -ItemType Directory D:\Sauvegarde | Out-Null }
```

#### `Get-FileHash`

```powershell
Get-FileHash .\fichier.iso
Get-FileHash .\fichier.iso -Algorithm SHA256
Get-FileHash .\fichier.iso -Algorithm MD5
(Get-FileHash .\fichier.iso).Hash -eq "ABCDEF123456..."
Get-ChildItem *.zip | Get-FileHash | Select-Object Hash, Path
```

Algorithmes : `SHA1`, `SHA256` (défaut), `SHA384`, `SHA512`, `MD5`. `MD5` et `SHA1` sont obsolètes pour la sécurité.

#### `Compress-Archive` et `Expand-Archive`

```powershell
Compress-Archive -Path .\Projet -DestinationPath .\Projet.zip
Compress-Archive -Path .\Projet\* -DestinationPath .\Projet.zip -Update
Compress-Archive -Path .\a.txt, .\b.txt -DestinationPath .\paire.zip -CompressionLevel Optimal
Expand-Archive -Path .\Projet.zip -DestinationPath D:\Extraction
Expand-Archive -Path .\Projet.zip -DestinationPath D:\Extraction -Force
```

Limites : en Windows PowerShell 5.1, `Compress-Archive` est limité à 2 Go par fichier et peut produire des chemins avec des séparateurs non standard ; pour de gros volumes ou une compatibilité maximale, utiliser `tar -a -cf` ou `7z`.

### Comparaison CMD et PowerShell pour les fichiers

| Tâche | CMD | PowerShell |
|---|---|---|
| Lister avec cachés | `dir /a` | `Get-ChildItem -Force` |
| Lister récursivement | `dir /s /b` | `Get-ChildItem -Recurse -Name` |
| Seulement les dossiers | `dir /ad` | `Get-ChildItem -Directory` |
| Créer une arborescence | `md a\b\c` | `New-Item -ItemType Directory a\b\c -Force` |
| Copier avec sous-dossiers | `xcopy /e /i` ou `robocopy /e` | `Copy-Item -Recurse` ou `robocopy` |
| Supprimer des dossiers | `rd /s /q` | `Remove-Item -Recurse -Force` |
| Afficher | `type f.txt` | `Get-Content f.txt` |
| Ajouter à un fichier | `echo x >> f.txt` | `Add-Content f.txt x` |
| Chercher un texte | `findstr /s /i` | `Select-String -Path *.txt -Pattern` (voir la section [PowerShell : recherche et filtrage](#powershell--recherche-et-filtrage)) |
| Existence | `if exist f.txt` | `Test-Path f.txt` |
| Taille | `dir` / `%~zf` | `(Get-Item f.txt).Length` |
| Attributs | `attrib +h f.txt` | `(Get-Item f.txt).Attributes += 'Hidden'` |
| Lien symbolique | `mklink` | `New-Item -ItemType SymbolicLink` |
| Dossier courant | `cd` / `%CD%` | `Get-Location` / `$PWD` |
| Dossier du script | `%~dp0` | `$PSScriptRoot` |

Différences de comportement à retenir :

- PowerShell opère sur des objets : `Get-ChildItem | Sort-Object Length` trie par taille numérique, ce que `dir /o:s` ne fait pas dans une chaîne.
- Les caractères génériques sont gérés par la cmdlet (comme `dir`), mais pas par l'interpréteur.
- `Remove-Item`, `Copy-Item`, `Move-Item` acceptent `-WhatIf` : CMD n'a pas d'équivalent.
- La syntaxe de redirection `>` est la même, mais l'encodage diffère.

### Pièges fréquents du chapitre

- Oublier `-Recurse` avec `Copy-Item` (dossier copié vide).
- Utiliser `-Include` sans `-Recurse` (aucun résultat).
- Écrire en 5.1 avec `Out-File` ou `>` sans connaître l'encodage UTF-16 produit.
- Utiliser `Remove-Item -Recurse -Force` sans `-WhatIf` préalable.
- Confondre `-Path` (jokers) et `-LiteralPath`.
- Traiter la sortie de `Get-Content` comme un seul texte alors qu'il s'agit d'un tableau de lignes (utiliser `-Raw`).
- Penser que `Get-ChildItem | ForEach { ... }` modifie les fichiers : il faut utiliser les cmdlets d'action.

## PowerShell : objets et pipelines

### Objectifs d'apprentissage

- Comprendre ce qu'est un objet : type, propriétés, méthodes.
- Explorer un objet avec `Get-Member` et `.GetType()`.
- Comprendre comment le pipeline transmet des objets (par valeur ou par nom de propriété).
- Sélectionner, filtrer, trier, regrouper, mesurer et formater des objets.
- Créer des propriétés calculées et des objets personnalisés.
- Écrire des pipelines efficaces et lisibles.

### Qu'est-ce qu'un objet ?

Un objet est une instance d'un type .NET. Il possède :

| Élément | Description | Exemple |
|---|---|---|
| Type | Classe de l'objet | `System.Diagnostics.Process` |
| Propriétés | Données de l'objet | `$p.Name`, `$p.Id`, `$p.CPU` |
| Méthodes | Actions que l'objet peut effectuer | `$p.Kill()`, `$s.ToUpper()` |
| Événements | Notifications émises par l'objet | `Exited` pour un processus |

```powershell
$p = Get-Process -Id $PID
$p.GetType().FullName          # type
$p.Name                        # propriété
$p.WorkingSet64 / 1MB          # propriété numérique
$p | Get-Member                # tous les membres
$p | Get-Member -MemberType Property
$p | Get-Member -MemberType Method

"bonjour".ToUpper()            # méthode d'une chaîne
(Get-Date).AddDays(7)          # méthode d'une date
[math]::Round(3.14159, 2)      # méthode statique
```

#### Types fréquents

| Type | Exemple |
|---|---|
| `System.String` | `"texte"` |
| `System.Int32`, `System.Int64`, `System.Double`, `System.Decimal` | `42`, `3000000000`, `3.14`, `1.5d` |
| `System.Boolean` | `$true`, `$false` |
| `System.DateTime`, `System.TimeSpan` | `Get-Date`, `New-TimeSpan -Days 3` |
| `System.IO.FileInfo`, `System.IO.DirectoryInfo` | éléments de `Get-ChildItem` |
| `System.Object[]` | tableaux |
| `System.Collections.Hashtable` | `@{ a = 1 }` |
| `System.Management.Automation.PSCustomObject` | `[pscustomobject]@{ ... }` |

#### Accéder aux propriétés et appeler les méthodes

```powershell
$fichier = Get-Item C:\Windows\notepad.exe
$fichier.Name
$fichier.Length
$fichier.LastWriteTime.Year
$fichier.FullName.ToUpper()
$fichier.VersionInfo.FileVersion
$fichier.GetType()
```

Notation : un point (`.`) donne accès aux membres ; les parenthèses sont obligatoires pour une méthode (`.ToUpper()`) et absentes pour une propriété.

#### Objet et texte

La sortie affichée à l'écran est une présentation de l'objet, pas l'objet lui-même. Dans l'exemple suivant, `Get-Process` renvoie des dizaines de propriétés, mais seules quelques-unes s'affichent par défaut.

```powershell
Get-Process -Id $PID
Get-Process -Id $PID | Format-List *
Get-Process -Id $PID | Select-Object *
```

### Le pipeline

#### Principe

L'opérateur `|` envoie chaque objet produit par la commande de gauche à la commande de droite, un à la fois (traitement en flux).

```powershell
Get-Process | Where-Object CPU -gt 10 | Sort-Object CPU -Descending | Select-Object -First 5 Name, CPU
```

Lecture : obtenir les processus, ne garder que ceux dont `CPU` dépasse 10 secondes, trier par `CPU` décroissant, garder les cinq premiers et afficher deux propriétés.

#### Comment un objet est-il lié à un paramètre ?

Deux mécanismes, essayés dans cet ordre :

| Mécanisme | Condition |
|---|---|
| Par valeur (`ByValue`) | Le type de l'objet correspond au type d'un paramètre qui accepte l'entrée du pipeline par valeur |
| Par nom de propriété (`ByPropertyName`) | L'objet possède une propriété dont le nom correspond à un paramètre qui accepte l'entrée du pipeline par nom de propriété |

Pour savoir ce qu'un paramètre accepte :

```powershell
Get-Help Stop-Process -Parameter *
Get-Help Get-Service -Parameter Name
```

Chercher la ligne « Accept pipeline input? ».

Exemples :

```powershell
# Par valeur : un objet processus est reçu par -InputObject
Get-Process notepad | Stop-Process -WhatIf

# Par valeur : des chaînes sont reçues par -Name de Get-Service
'Spooler', 'BITS' | Get-Service

# Par nom de propriété : un objet avec la propriété Name
[pscustomobject]@{ Name = 'Spooler' } | Get-Service

# Un CSV dont l'en-tête est Name
@'
Name
Spooler
BITS
'@ | ConvertFrom-Csv | Get-Service
```

#### Pipeline et variable intermédiaire

```powershell
$gros = Get-ChildItem -Recurse -File | Where-Object Length -gt 10MB
$gros | Sort-Object Length -Descending | Select-Object -First 5 FullName, Length
$gros.Count
```

Une variable conserve les objets pour plusieurs usages ; un pipeline direct économise la mémoire (les objets sont traités au fil de l'eau).

#### Variables spéciales du pipeline

| Variable | Contenu |
|---|---|
| `$_` ou `$PSItem` | Objet courant dans un bloc de script (`Where-Object`, `ForEach-Object`) |
| `$input` | Énumérateur des objets d'entrée d'une fonction |
| `-PipelineVariable <nom>` | Paramètre commun : garde l'objet courant dans une variable utilisable plus bas dans le pipeline |

```powershell
Get-Service -PipelineVariable svc |
    Where-Object Status -eq Running |
    ForEach-Object { "$($svc.Name) : $($svc.DisplayName)" } |
    Select-Object -First 3
```

#### Bonnes pratiques de pipeline

1. Filtrer le plus tôt possible : utiliser les paramètres de filtrage de la cmdlet source (`-Filter`, `-Name`) avant `Where-Object` (voir la section [PowerShell : recherche et filtrage](#powershell--recherche-et-filtrage)).
2. Mettre `Select-Object -First n` tôt si seules n valeurs sont nécessaires.
3. Placer les cmdlets `Format-*` en dernier : leurs sorties ne sont plus des objets exploitables.
4. Éviter `Write-Host` dans une chaîne de traitement de données.
5. Découper les longs pipelines sur plusieurs lignes, en terminant chaque ligne par `|`.

---

### `Select-Object`

#### Définition

Sélectionne des propriétés d'objets, limite le nombre d'objets, supprime les doublons ou crée des propriétés calculées.

#### Syntaxe

```powershell
Select-Object [[-Property] <propriétés>] [-ExcludeProperty <propriétés>] [-ExpandProperty <propriété>] [-First <n>] [-Last <n>] [-Skip <n>] [-Unique] [-Index <entiers>] [-Wait] [-InputObject <objet>]
```

#### Paramètres principaux

| Paramètre | Effet |
|---|---|
| `-Property` | Propriétés à conserver (jokers acceptés, `*` pour toutes) |
| `-ExcludeProperty` | Propriétés à exclure (avec `-Property *`) |
| `-ExpandProperty` | Renvoie la valeur de la propriété (et non un objet qui la contient) |
| `-First <n>`, `-Last <n>` | Les n premiers, les n derniers |
| `-Skip <n>` | Ignore les n premiers |
| `-Unique` | Supprime les doublons |
| `-Index` | Éléments à des positions données |

#### Exemples simples

```powershell
Get-Process | Select-Object -First 5
Get-Process | Select-Object Name, Id
Get-Process | Select-Object -Last 3 Name
Get-Process | Select-Object -Skip 10 -First 5
```

#### Exemples intermédiaires

```powershell
Get-Service | Select-Object -ExpandProperty Name
Get-Process | Select-Object -Property * -ExcludeProperty Handles
Get-ChildItem -File | Select-Object Name, Length, LastWriteTime
Get-Process | Select-Object -ExpandProperty ProcessName -Unique | Sort-Object
```

La différence entre `Select-Object Name` (renvoie des objets qui ont une propriété `Name`) et `Select-Object -ExpandProperty Name` (renvoie directement les chaînes) est essentielle pour les étapes suivantes du pipeline.

#### Propriétés calculées

Une propriété calculée est une table de hachage avec une clé `Name` (ou `N`, `Label`, `L`) et une clé `Expression` (ou `E`) contenant un bloc de script.

```powershell
Get-Process | Select-Object Name, Id,
    @{ Name = 'Memoire_Mo'; Expression = { [math]::Round($_.WorkingSet64 / 1MB, 1) } }

Get-ChildItem -File | Select-Object Name,
    @{ N = 'Taille_Ko'; E = { [math]::Round($_.Length / 1KB) } },
    @{ N = 'Age_jours'; E = { [int]((Get-Date) - $_.LastWriteTime).TotalDays } }
```

#### Résultats attendus

Des objets personnalisés (`Selected.<type>`) qui ne portent que les propriétés demandées ; les méthodes de l'objet d'origine disparaissent.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| La suite du pipeline ne trouve plus une propriété | Propriété non sélectionnée | L'inclure dans `-Property` |
| Une valeur s'affiche entre `@{...}` | Objet attendu à la place d'une valeur | `-ExpandProperty` |
| `-First` ne limite pas le temps de la commande de départ | Certaines cmdlets collectent d'abord tout | Filtrer à la source |

#### Précautions

Ne réduisez pas des objets avec `Select-Object` avant de vouloir leur appliquer une méthode : les objets sélectionnés ne gardent que des propriétés.

#### Commandes associées

`Where-Object`, `Sort-Object`, `Format-Table`, `Add-Member`.

### `Where-Object`

#### Définition

Filtre les objets d'un pipeline selon une condition.

#### Syntaxe

```powershell
Where-Object -FilterScript { <condition> }                      # syntaxe par bloc de script
Where-Object [-Property] <propriété> [-Value] <valeur> -<opérateur>   # syntaxe simplifiée
```

Alias : `where`, `?`.

#### Deux syntaxes

```powershell
# Bloc de script : conditions multiples, accès à $_
Get-Process | Where-Object { $_.CPU -gt 10 -and $_.Name -like 'c*' }

# Syntaxe simplifiée : une seule condition, sans accolades ni $_
Get-Process | Where-Object CPU -gt 10
Get-Service | Where-Object Status -eq 'Running'
Get-ChildItem | Where-Object Name -like '*.txt'
Get-Process | Where-Object Name -in 'chrome', 'msedge'
```

#### Opérateurs utilisables

`-eq`, `-ne`, `-gt`, `-ge`, `-lt`, `-le`, `-like`, `-notlike`, `-match`, `-notmatch`, `-contains`, `-notcontains`, `-in`, `-notin`, `-is`, `-isnot`, `-Not`, `-and`, `-or`, `-xor`.

#### Exemples simples

```powershell
Get-Service | Where-Object Status -eq 'Stopped'
Get-ChildItem | Where-Object Length -gt 1MB
Get-Process | Where-Object { $_.Name -eq 'notepad' }
```

#### Exemples intermédiaires

```powershell
Get-ChildItem -File | Where-Object { $_.LastWriteTime -gt (Get-Date).AddDays(-7) }
Get-Service | Where-Object { $_.Status -eq 'Running' -and $_.StartType -eq 'Automatic' }
Get-ChildItem -File | Where-Object { $_.Extension -in '.jpg', '.png' }
Get-Process | Where-Object { -not $_.Responding }
```

#### Exemples avancés

```powershell
# Méthode intrinsèque .Where() : plus rapide sur une collection en mémoire
$processus = Get-Process
$processus.Where({ $_.WorkingSet64 -gt 200MB }).Name

# Filtrer sur une propriété qui peut être nulle
Get-Process | Where-Object { $_.CPU -and $_.CPU -gt 5 }

# Plusieurs modes de .Where()
$nombres = 1..10
$nombres.Where({ $_ -gt 5 }, 'First', 2)   # les 2 premiers supérieurs à 5
$nombres.Where({ $_ % 2 -eq 0 }, 'Split')   # [pairs, impairs]
```

#### Résultats attendus

Les objets d'origine, inchangés, qui satisfont la condition.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Aucun résultat | Comparaison de chaînes avec mauvaise valeur, casse sans importance mais espaces importants | Vérifier la valeur avec `Select-Object -ExpandProperty` |
| `-gt` donne un résultat inattendu | Comparaison de texte et de nombre : le type de l'opérande de gauche détermine le type de comparaison | Convertir : `[int]$_.Valeur -gt 5` |
| `$_` vide | Utilisé hors d'un bloc de script | Placer dans `{ }` |
| Condition qui ne marche pas avec les jokers | `-eq` n'utilise pas de jokers | Utiliser `-like` |

#### Précautions

`Where-Object` s'exécute après la récupération : sur de gros volumes, filtrer d'abord à la source. Dans la syntaxe simplifiée, une seule condition est possible.

#### Commandes associées

`Select-String`, `Select-Object`, `-match`.

### `ForEach-Object` et l'instruction `foreach`

#### Définition

`ForEach-Object` exécute un bloc de script pour chaque objet du pipeline. L'instruction `foreach` (mot-clé du langage) parcourt une collection en mémoire.

#### Syntaxe

```powershell
ForEach-Object [-Process] <bloc> [-Begin <bloc>] [-End <bloc>] [-InputObject <objet>]
ForEach-Object -MemberName <nom> [-ArgumentList <valeurs>]
ForEach-Object -Parallel <bloc> [-ThrottleLimit <n>] [-TimeoutSeconds <n>] [-AsJob]    # PowerShell 7
```

Alias : `foreach`, `%` (en tant que cmdlet dans un pipeline).

#### Exemples simples

```powershell
1..5 | ForEach-Object { $_ * 2 }
Get-ChildItem *.txt | ForEach-Object { $_.Name.ToUpper() }
Get-Process | ForEach-Object Name
Get-Process | ForEach-Object -MemberName Name
```

#### Exemples intermédiaires

```powershell
Get-ChildItem *.txt | ForEach-Object { "{0,-30} {1,8}" -f $_.Name, $_.Length }

1..3 | ForEach-Object -Begin { $total = 0 } -Process { $total += $_ } -End { "Total : $total" }

'alice', 'bob' | ForEach-Object { New-Item -ItemType Directory -Path ".\$_" -Force | Out-Null }
```

#### Exemples avancés

```powershell
# Exécution parallèle (PowerShell 7 uniquement)
'serveur1', 'serveur2', 'serveur3' | ForEach-Object -Parallel {
    Test-Connection -ComputerName $_ -Count 1 -Quiet
} -ThrottleLimit 3

# Variables de l'étendue parente dans -Parallel : utiliser $using:
$seuil = 100
1..300 | ForEach-Object -Parallel { if ($_ -gt $using:seuil) { $_ } } -ThrottleLimit 5
```

#### `ForEach-Object` ou `foreach` ?

| Critère | `ForEach-Object` (cmdlet) | `foreach` (instruction) |
|---|---|---|
| Position | Dans un pipeline | Instruction autonome : `foreach ($x in $collection) { ... }` |
| Mémoire | Traitement en flux, un objet à la fois | Collection entièrement chargée en mémoire |
| Variable de boucle | `$_` ou `$PSItem` | Variable nommée |
| Vitesse | Plus lent par élément (surcharge de pipeline) | Plus rapide sur les collections déjà en mémoire |
| `break`, `continue` | Pas de sortie propre de la boucle (utiliser `Select-Object -First`) | Supportés |

```powershell
# Instruction foreach
foreach ($fichier in Get-ChildItem *.txt) {
    "$($fichier.Name) : $($fichier.Length) octets"
}
```

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| Variable modifiée dans le bloc non visible après | Portée du bloc de script | Utiliser `-Begin`/`-End` ou une variable d'étendue parente (lecture) ; éviter de modifier |
| `-Parallel` introuvable | Windows PowerShell 5.1 | Utiliser PowerShell 7, ou `Start-Job` |
| `$using:` oublié dans `-Parallel` | Variable de l'étendue parente invisible | `$using:variable` |

#### Précautions

Les actions à effets de bord (suppression, déplacement) à l'intérieur de `ForEach-Object` doivent être précédées d'un test avec `-WhatIf`.

### `Sort-Object`

#### Définition

Trie les objets selon une ou plusieurs propriétés.

#### Syntaxe

```powershell
Sort-Object [[-Property] <propriétés>] [-Descending] [-Unique] [-CaseSensitive] [-Culture <culture>] [-Stable] [-Top <n>] [-Bottom <n>]
```

`-Stable`, `-Top` et `-Bottom` sont réservés à PowerShell 7.

#### Exemples

```powershell
Get-Process | Sort-Object CPU -Descending
Get-ChildItem | Sort-Object Length
Get-ChildItem | Sort-Object LastWriteTime -Descending
Get-Process | Sort-Object Name -Unique
5, 3, 8, 1 | Sort-Object
'b', 'a', 'C' | Sort-Object -CaseSensitive
```

Tri sur plusieurs propriétés, avec un sens différent pour chacune :

```powershell
Get-ChildItem -File | Sort-Object @{ Expression = 'Extension'; Descending = $false }, @{ Expression = 'Length'; Descending = $true }
Get-Service | Sort-Object Status, DisplayName
```

#### Piège classique

Le tri des chaînes est alphabétique, non numérique : `'10', '9', '2' | Sort-Object` donne `10, 2, 9`. Convertir : `'10','9','2' | Sort-Object { [int]$_ }`.

#### Précautions

`Sort-Object` doit lire tout le flux avant de produire un résultat : il casse le traitement en flux. Placez-le après les filtres.

### `Group-Object`

#### Définition

Regroupe les objets qui ont la même valeur pour une ou plusieurs propriétés et en donne l'effectif.

#### Syntaxe

```powershell
Group-Object [[-Property] <propriétés>] [-NoElement] [-AsHashTable] [-AsString] [-CaseSensitive]
```

Propriétés du résultat : `Count`, `Name`, `Group` (les objets du groupe).

#### Exemples

```powershell
Get-Service | Group-Object Status
Get-Service | Group-Object Status -NoElement
Get-ChildItem -Recurse -File | Group-Object Extension | Sort-Object Count -Descending | Select-Object -First 10 Count, Name
Get-Process | Group-Object ProcessName | Where-Object Count -gt 1 | Sort-Object Count -Descending
Get-ChildItem -File | Group-Object { $_.LastWriteTime.Year }
```

Table de hachage pour des accès rapides par clé :

```powershell
$parExtension = Get-ChildItem -File | Group-Object Extension -AsHashTable -AsString
$parExtension['.txt'] | Select-Object -ExpandProperty Name
```

### `Measure-Object`

#### Définition

Calcule des statistiques (nombre, somme, moyenne, minimum, maximum) sur des propriétés numériques, ou compte les lignes, mots et caractères d'un texte.

#### Syntaxe

```powershell
Measure-Object [[-Property] <propriétés>] [-Sum] [-Average] [-Maximum] [-Minimum] [-StandardDeviation] [-Line] [-Word] [-Character] [-IgnoreWhiteSpace]
```

`-StandardDeviation` est disponible en PowerShell 7.

#### Exemples

```powershell
Get-ChildItem | Measure-Object
Get-ChildItem -File | Measure-Object Length -Sum -Average -Maximum -Minimum
1..100 | Measure-Object -Sum -Average
Get-Content .\journal.txt | Measure-Object -Line -Word -Character
(Get-ChildItem -Recurse -File | Measure-Object Length -Sum).Sum / 1GB
Get-Process | Measure-Object WorkingSet64 -Sum | ForEach-Object { [math]::Round($_.Sum / 1GB, 2) }
```

#### Résultat

Un objet avec `Count`, `Sum`, `Average`, `Maximum`, `Minimum`, `Property`. Les propriétés non demandées sont vides.

### `Compare-Object`

#### Définition

Compare deux ensembles d'objets.

#### Syntaxe

```powershell
Compare-Object [-ReferenceObject] <objets> [-DifferenceObject] <objets> [-Property <propriétés>] [-IncludeEqual] [-ExcludeDifferent] [-PassThru] [-SyncWindow <n>]
```

Indicateurs : `<=` présent seulement dans l'ensemble de référence, `=>` seulement dans l'ensemble de comparaison, `==` égal (avec `-IncludeEqual`).

#### Exemples

```powershell
Compare-Object (Get-Content .\a.txt) (Get-Content .\b.txt)
Compare-Object (Get-Content .\a.txt) (Get-Content .\b.txt) -IncludeEqual
Compare-Object (Get-ChildItem C:\Source -Name) (Get-ChildItem D:\Copie -Name)
Compare-Object (Get-Process) (Get-Process) -Property Name
Compare-Object (Get-Service) (Import-Clixml .\services_avant.xml) -Property Name, Status
```

Contrairement à `fc`, `Compare-Object` compare des collections sans tenir compte de leur ordre par défaut (pour les fichiers texte, le résultat ne reflète pas la position des lignes).

### `Tee-Object`

#### Définition

Envoie les objets à la fois dans un fichier ou une variable et vers l'étape suivante du pipeline.

```powershell
Tee-Object [-FilePath] <chemin> [-Append] [-Encoding <encodage>]
Tee-Object -Variable <nom>
```

```powershell
Get-Process | Tee-Object -FilePath .\processus.txt | Where-Object CPU -gt 10
Get-Service | Tee-Object -Variable tous | Where-Object Status -eq Stopped
$tous.Count
Get-ChildItem | Tee-Object -FilePath .\liste.txt -Append | Measure-Object
```

Dans la dernière commande, remarquez que l'on enregistre la sortie intermédiaire sans casser le pipeline.

### Les cmdlets de formatage : `Format-Table`, `Format-List`, `Format-Wide`, `Out-GridView`, `Out-String`

#### Principe

Les cmdlets `Format-*` produisent des objets de mise en forme, non des données. Règles :

1. Elles doivent être en dernière position du pipeline (avant `Out-*`).
2. Ne pas envoyer leur sortie vers `Export-Csv`, `Where-Object`, `Sort-Object` : on obtiendrait des objets de formatage et non vos données.
3. Pour exporter des données, utiliser `Select-Object`, pas `Format-Table`.

#### `Format-Table` (alias `ft`)

```powershell
Format-Table [[-Property] <propriétés>] [-AutoSize] [-Wrap] [-GroupBy <propriété>] [-HideTableHeaders] [-View <vue>]
```

```powershell
Get-Process | Format-Table Name, Id, CPU
Get-Process | Format-Table Name, Id, CPU -AutoSize
Get-ChildItem | Format-Table -AutoSize -Wrap
Get-Service | Sort-Object Status | Format-Table -GroupBy Status Name, DisplayName
Get-Process | Format-Table Name, @{ Label = 'Mo'; Expression = { [math]::Round($_.WorkingSet64 / 1MB, 1) }; Alignment = 'Right' }
Get-Process | Format-Table Name, Id -HideTableHeaders
```

#### `Format-List` (alias `fl`)

```powershell
Get-Process -Id $PID | Format-List
Get-Process -Id $PID | Format-List *
Get-Process -Id $PID | Format-List Name, Id, StartTime, Path
Get-Item C:\Windows\notepad.exe | Format-List Name, Length, LastWriteTime, VersionInfo
```

`Format-List *` est la méthode la plus rapide pour découvrir toutes les propriétés d'un objet.

#### `Format-Wide` (alias `fw`)

```powershell
Get-Process | Format-Wide Name -Column 4
Get-ChildItem | Format-Wide -AutoSize
```

#### `Out-GridView`

Affiche les objets dans une fenêtre interactive (tri, filtre, sélection). Windows uniquement, session avec interface graphique (non disponible sur Server Core).

```powershell
Get-Process | Out-GridView
Get-Service | Out-GridView -Title "Services" -PassThru | Stop-Service -WhatIf
```

Avec `-PassThru`, les lignes sélectionnées sont renvoyées dans le pipeline, ce qui permet d'écrire des outils interactifs rapides.

#### `Out-String`, `Out-Host`, `Out-Null`, `Out-File`

| Cmdlet | Usage |
|---|---|
| `Out-String` | Convertit des objets en une chaîne ; `-Stream` pour une chaîne par ligne |
| `Out-Host` | Écrit à l'écran ; `-Paging` pagine |
| `Out-Null` | Supprime la sortie |
| `Out-File` | Écrit dans un fichier (voir la section [PowerShell : navigation et gestion de fichiers](#powershell--navigation-et-gestion-de-fichiers)) |
| `Out-Printer` | Envoie à une imprimante |

```powershell
Get-Process | Out-String -Width 200
Get-Process | Format-Table -AutoSize | Out-String -Stream | Select-String 'chrome'
Get-ChildItem C:\Windows\System32 | Out-Host -Paging
New-Item -ItemType Directory .\essai | Out-Null
```

### Objets personnalisés

#### `[pscustomobject]`

```powershell
$personne = [pscustomobject]@{
    Nom    = 'Alice'
    Age    = 34
    Ville  = 'Antananarivo'
}
$personne
$personne.Nom
$personne | Get-Member

$liste = @(
    [pscustomobject]@{ Nom = 'Alice'; Age = 34 }
    [pscustomobject]@{ Nom = 'Bob';   Age = 28 }
)
$liste | Sort-Object Age
$liste | Where-Object Age -gt 30
```

#### `Add-Member`

```powershell
$personne | Add-Member -MemberType NoteProperty -Name Pays -Value 'Madagascar'
$personne | Add-Member -MemberType ScriptMethod -Name Presenter -Value { "Je m'appelle $($this.Nom)" }
$personne.Presenter()
```

#### Construire des objets dans une boucle

```powershell
$resultat = foreach ($service in 'Spooler', 'BITS', 'WinDefend') {
    $s = Get-Service -Name $service -ErrorAction SilentlyContinue
    [pscustomobject]@{
        Nom    = $service
        Etat   = if ($s) { $s.Status } else { 'Absent' }
        Demarrage = if ($s) { $s.StartType } else { $null }
    }
}
$resultat | Format-Table -AutoSize
```

Cette méthode (créer des objets, les afficher ou les exporter) est la base des scripts de rapport.

### Comparaison avec le traitement de texte de CMD

| Besoin | CMD | PowerShell |
|---|---|---|
| Trouver le PID de notepad | `tasklist \| find "notepad"` puis extraction de colonnes | `(Get-Process notepad).Id` |
| Les 5 plus gros fichiers | `dir /s /o:-s` puis lecture | `Get-ChildItem -Recurse -File \| Sort-Object Length -Descending \| Select -First 5` |
| Compter | `find /c /v ""` | `Measure-Object` ou `.Count` |
| Colonnes | `for /f "tokens=2 delims=,"` | `Select-Object`, `Import-Csv` |
| Trier numériquement | `sort` (alphabétique) | `Sort-Object` (type sensible) |

### Pièges fréquents du chapitre

- Appliquer `Format-Table` avant `Export-Csv` : le fichier contient des objets de mise en forme.
- Confondre `Select-Object Name` et `Select-Object -ExpandProperty Name`.
- Trier des nombres stockés sous forme de chaînes.
- Utiliser `Where-Object` seul sur une très grande collection alors qu'un paramètre de filtrage existe.
- Oublier que `$_` ne vaut quelque chose que dans un bloc de script traité par le pipeline.
- Croire que `Select-Object -First 1` arrête toujours la commande de départ immédiatement.
- Modifier la collection pendant son parcours.

## PowerShell : recherche et filtrage

### Objectifs d'apprentissage

- Chercher du texte dans des fichiers et des flux avec `Select-String`.
- Utiliser les caractères génériques et les expressions régulières.
- Utiliser les opérateurs de chaînes (`-like`, `-match`, `-replace`, `-split`) et les méthodes de `String`.
- Appliquer le principe « filtrer à la source ».
- Rechercher des fichiers selon le nom, la date, la taille, le contenu, l'empreinte.
- Filtrer efficacement les journaux d'événements.

### Stratégie générale : filtrer à la source

| Niveau | Technique | Rapidité | Exemple |
|---|---|---|---|
| 1. Source (fournisseur ou service) | Paramètre de filtrage natif | La plus rapide | `Get-ChildItem -Filter *.log`, `Get-WinEvent -FilterHashtable`, `Get-CimInstance -Filter "Name='notepad.exe'"` |
| 2. Paramètres de la cmdlet | `-Name`, `-Include`, `-Path` | Rapide | `Get-Process -Name chrome` |
| 3. `Where-Object` | Condition sur les objets reçus | Plus lent (tous les objets sont d'abord créés) | `Where-Object Length -gt 1MB` |
| 4. Filtrage tardif sur du texte | `Select-String`, `-match` | Dépend du volume | `Select-String` |

Mesurer :

```powershell
Measure-Command { Get-ChildItem C:\Windows -Recurse -Filter *.dll -ErrorAction SilentlyContinue | Out-Null }
Measure-Command { Get-ChildItem C:\Windows -Recurse -ErrorAction SilentlyContinue | Where-Object Extension -eq '.dll' | Out-Null }
```

La première forme (filtre à la source) est nettement plus rapide.

### `Select-String`

#### Définition

Recherche du texte ou des motifs dans des chaînes ou des fichiers. Équivalent PowerShell de `findstr` et de `grep`.

#### Disponibilité

PowerShell 5.1 et 7. Aucun privilège particulier.

#### Syntaxe

```powershell
Select-String [-Pattern] <motifs> [-Path] <chemins> [-SimpleMatch] [-CaseSensitive] [-NotMatch] [-AllMatches] [-Context <avant>,<après>] [-List] [-Quiet] [-Encoding <encodage>] [-Include <motifs>] [-Exclude <motifs>] [-Raw]
Select-String [-Pattern] <motifs> -InputObject <objets>
```

`-Raw` est disponible en PowerShell 7.

#### Paramètres

| Paramètre | Effet |
|---|---|
| `-Pattern` | Motif (expression régulière par défaut) ; plusieurs motifs : un OU logique |
| `-SimpleMatch` | Recherche littérale (pas d'expression régulière) |
| `-CaseSensitive` | Respecte la casse (insensible par défaut) |
| `-NotMatch` | Lignes qui ne correspondent pas |
| `-AllMatches` | Toutes les correspondances d'une ligne (non seulement la première) |
| `-Context n,m` | n lignes avant et m lignes après chaque correspondance |
| `-List` | Seulement la première correspondance de chaque fichier |
| `-Quiet` | Renvoie `$true` ou `$false` |
| `-Path` | Fichiers (jokers acceptés ; non récursif) |
| `-Encoding` | Encodage des fichiers lus |

#### Objet résultat (`MatchInfo`)

| Propriété | Contenu |
|---|---|
| `Path`, `Filename` | Fichier |
| `LineNumber` | Numéro de ligne |
| `Line` | Ligne complète |
| `Pattern` | Motif utilisé |
| `Matches` | Objets de correspondance (`.Value`, `.Groups`) |
| `Context` | Lignes de contexte (avec `-Context`) |

#### Exemples simples

```powershell
Select-String -Path .\journal.txt -Pattern 'erreur'
Select-String -Path *.log -Pattern 'ERROR'
Select-String -Path *.log -Pattern 'ERROR' -CaseSensitive
'texte à examiner' | Select-String 'examiner'
Get-Content .\journal.txt | Select-String 'erreur'
```

#### Exemples intermédiaires

```powershell
# Plusieurs motifs (OU)
Select-String -Path *.log -Pattern 'ERROR', 'FATAL'

# Recherche littérale (le point est un caractère ordinaire)
Select-String -Path *.txt -Pattern '192.168.1.1' -SimpleMatch

# Récursif
Get-ChildItem -Recurse -Include *.log, *.txt | Select-String -Pattern 'timeout'

# Avec contexte
Select-String -Path .\journal.txt -Pattern 'Exception' -Context 2, 3

# Lignes qui ne contiennent pas le motif
Select-String -Path .\fichier.txt -Pattern '^\s*(#|$)' -NotMatch
```

La dernière commande affiche les lignes qui ne sont ni des commentaires ni des lignes vides.

#### Exemples avancés

```powershell
# Extraire les adresses IPv4 d'un fichier
Select-String -Path .\journal.txt -Pattern '\b(?:\d{1,3}\.){3}\d{1,3}\b' -AllMatches |
    ForEach-Object { $_.Matches.Value } |
    Sort-Object -Unique

# Compter les occurrences par fichier
Get-ChildItem -Recurse -Filter *.log |
    Select-String -Pattern 'ERROR' |
    Group-Object Path |
    Select-Object Count, Name |
    Sort-Object Count -Descending

# Nom du fichier et numéro de ligne
Select-String -Path .\src\*.ps1 -Pattern 'TODO' | Select-Object Filename, LineNumber, Line

# Groupes nommés
Select-String -Path .\acces.log -Pattern '(?<ip>\d+\.\d+\.\d+\.\d+) .* (?<code>[45]\d\d) ' |
    ForEach-Object {
        [pscustomobject]@{
            IP   = $_.Matches[0].Groups['ip'].Value
            Code = $_.Matches[0].Groups['code'].Value
        }
    }

# Test booléen
if (Select-String -Path .\fichier.txt -Pattern 'ready' -Quiet) { 'Trouvé' }
```

#### Résultats attendus

Par défaut, chaque correspondance s'affiche au format `fichier:numéro:ligne`. Avec un contexte, les lignes voisines sont ajoutées.

#### Erreurs fréquentes

| Erreur | Cause | Solution |
|---|---|---|
| « Le motif n'est pas une expression régulière valide » | Caractère spécial non échappé (`(`, `[`, `*`) | `-SimpleMatch` ou `[regex]::Escape($texte)` |
| Aucun résultat avec un point, un `\`, `$` | Interprétation en expression régulière | `-SimpleMatch` ou échappement |
| Résultats inattendus avec des chemins | `-Path` ne parcourt pas les sous-dossiers | Passer par `Get-ChildItem -Recurse` |
| Caractères illisibles | Encodage du fichier | `-Encoding UTF8` ou `Default` |
| Un seul résultat par ligne | `-AllMatches` absent | Ajouter `-AllMatches` |
| `.Count` renvoie un résultat étrange | Résultat unique | `@(Select-String ...).Count` |

#### Précautions

Sur de gros fichiers (plusieurs gigaoctets), `Select-String` est plus lent que `findstr` ; envisagez `[System.IO.File]::ReadLines()` avec un filtre. La recherche dans des dossiers contenant des secrets (mots de passe, clés) à des fins d'audit doit se limiter à des données dont vous avez la responsabilité.

#### Correspondance avec CMD et Linux

| Besoin | CMD | PowerShell | Linux |
|---|---|---|---|
| Chercher un mot | `findstr "mot" f.txt` | `Select-String 'mot' f.txt` | `grep 'mot' f.txt` |
| Insensible à la casse | `findstr /i` | par défaut | `grep -i` |
| Récursif | `findstr /s` | `Get-ChildItem -Recurse \| Select-String` | `grep -r` |
| Littéral | `findstr /l` | `-SimpleMatch` | `grep -F` |
| Inverse | `findstr /v` | `-NotMatch` | `grep -v` |
| Numéro de ligne | `findstr /n` | `.LineNumber` | `grep -n` |
| Noms de fichiers seuls | `findstr /m` | `Select-String -List \| Select-Object Path` | `grep -l` |

### Caractères génériques et `-like`

| Symbole | Signification | Exemple |
|---|---|---|
| `*` | Zéro ou plusieurs caractères | `'rapport_2026.pdf' -like 'rapport*'` |
| `?` | Un caractère | `'a1' -like 'a?'` |
| `[abc]` | Un caractère parmi ceux-ci | `'b' -like '[abc]'` |
| `[a-z]` | Plage | `'k' -like '[a-z]'` |

```powershell
'rapport_2026.pdf' -like '*.pdf'
'Photo.JPG' -like '*.jpg'                   # vrai (insensible à la casse)
'Photo.JPG' -clike '*.jpg'                  # faux (sensible à la casse)
Get-ChildItem | Where-Object Name -like 'rapport_20??.*'
'a', 'bb', 'ccc' -like 'b*'                 # filtre une collection
```

`-like` s'applique à toute la chaîne : placer `*` au début et à la fin pour une recherche de sous-chaîne (`-like '*mot*'`).

### Expressions régulières : `-match`, `-replace`, `-split`, `[regex]`

#### Syntaxe de base

| Motif | Signification |
|---|---|
| `.` | N'importe quel caractère (sauf saut de ligne) |
| `\d`, `\D` | Chiffre, non-chiffre |
| `\w`, `\W` | Caractère de mot (lettre, chiffre, `_`), son contraire |
| `\s`, `\S` | Espace blanc, son contraire |
| `^`, `$` | Début, fin de ligne (ou de chaîne) |
| `\b` | Frontière de mot |
| `[abc]`, `[^abc]`, `[a-z]` | Classe, classe négative, plage |
| `*`, `+`, `?` | 0 ou plus, 1 ou plus, 0 ou 1 |
| `{n}`, `{n,}`, `{n,m}` | Répétition précise |
| `a\|b` | a ou b |
| `( )` | Groupe capturant |
| `(?: )` | Groupe non capturant |
| `(?<nom> )` | Groupe nommé |
| `\` | Échappe un caractère spécial (`\.` pour un point littéral) |
| `*?`, `+?` | Versions « paresseuses » (non gourmandes) |
| `(?i)` | Option insensible à la casse |

#### `-match` et `$Matches`

```powershell
'Alice 42' -match '(?<nom>\w+) (?<age>\d+)'     # True
$Matches.nom                                      # Alice
$Matches.age                                      # 42
$Matches[0]                                       # texte entier trouvé

'abc123' -match '\d+'
$Matches[0]                                       # 123

'a1b2c3' -match '\d'                              # vrai ; $Matches ne contient que la première
```

`-match` appliqué à une collection renvoie les éléments qui correspondent et ne renseigne pas `$Matches`.

```powershell
'rapport', 'facture', 'rappel' -match '^rap'
```

#### `-replace`

Remplace toutes les occurrences d'un motif (expression régulière). La chaîne de remplacement peut utiliser `$1`, `$2`, `${nom}` : l'entourer d'apostrophes pour que PowerShell n'interprète pas `$1`.

```powershell
'2026-11-23' -replace '(\d{4})-(\d{2})-(\d{2})', '$3/$2/$1'      # 23/11/2026
'a  b   c' -replace '\s+', ' '
'Bonjour' -replace 'o', '0'
'fichier.txt' -replace '\.txt$', '.md'
'  texte  ' -replace '^\s+|\s+$', ''
(Get-Content .\config.txt) -replace 'ancien', 'nouveau' | Set-Content .\config.txt
```

Pour une substitution littérale (pas de regex) : `.Replace('ancien','nouveau')` (méthode, sensible à la casse).

#### `-split` et `-join`

```powershell
'a,b;c' -split '[,;]'
'un deux   trois' -split '\s+'
'a,b,c' -split ',', 2           # limite à 2 éléments
'a', 'b', 'c' -join '-'
-join ('a', 'b', 'c')
'ligne1', 'ligne2' -join "`n"
```

#### Accès direct à .NET

```powershell
[regex]::Matches('a1b22c333', '\d+') | ForEach-Object Value
[regex]::Match('tel : 034 12 345 67', '\d{3}( \d{2}){3}').Value
[regex]::Replace('abc', '(?<=a)b', 'X')
[regex]::Escape('prix (en €) : 5.00')
[regex]::Split('a1b2c3', '\d')
```

#### Modèles courants

| Cible | Motif |
|---|---|
| Entier | `^-?\d+$` |
| Décimal | `^-?\d+([.,]\d+)?$` |
| Date ISO | `\d{4}-\d{2}-\d{2}` |
| Heure | `\d{2}:\d{2}(:\d{2})?` |
| Adresse IPv4 (approximative) | `\b(?:\d{1,3}\.){3}\d{1,3}\b` |
| Adresse électronique (approximative) | `[\w.+-]+@[\w-]+\.[\w.-]+` |
| Adresse MAC | `([0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}` |
| Identifiant GUID | `[0-9a-fA-F]{8}(-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}` |
| Ligne vide ou commentaire | `^\s*(#\|$)` |

Les motifs d'IPv4 et d'e-mail ci-dessus sont des approximations : ils n'excluent pas les valeurs invalides (adresse 999.999.999.999). Pour une validation rigoureuse, utiliser `[System.Net.IPAddress]::TryParse()` ou `[mailaddress]`.

```powershell
$ip = $null
[System.Net.IPAddress]::TryParse('192.168.1.1', [ref]$ip)
[mailaddress]'alice@exemple.org'
```

#### Précautions

Les expressions régulières écrites à la hâte produisent des faux positifs et peuvent être très lentes (retour sur trace catastrophique) sur certaines entrées : testez-les sur des échantillons et évitez les imbrications de quantificateurs (`(a+)+`). Pour des motifs complexes, ajoutez des commentaires avec `(?x)`.

### Méthodes de chaînes

| Méthode | Effet | Exemple |
|---|---|---|
| `.Length` (propriété) | Nombre de caractères | `'abc'.Length` |
| `.ToUpper()`, `.ToLower()` | Casse | `'abc'.ToUpper()` |
| `.Trim()`, `.TrimStart()`, `.TrimEnd()` | Supprime les espaces | `'  x '.Trim()` |
| `.Contains('x')` | Contient (sensible à la casse) | `'abc'.Contains('b')` |
| `.StartsWith('x')`, `.EndsWith('x')` | Début, fin | `'abc'.StartsWith('a')` |
| `.IndexOf('x')`, `.LastIndexOf('x')` | Position (-1 si absent) | `'abc'.IndexOf('c')` |
| `.Substring(début[, longueur])` | Sous-chaîne | `'abcdef'.Substring(2,3)` |
| `.Replace('a','b')` | Remplacement littéral | `'a-b'.Replace('-','_')` |
| `.Split(',')` | Découpe | `'a,b'.Split(',')` |
| `.PadLeft(n[, c])`, `.PadRight(n)` | Remplissage | `'7'.PadLeft(3,'0')` |
| `-f` | Formatage | `'{0:N2}' -f 3.14159` |

Formatage des nombres et des dates :

```powershell
'{0:N2}' -f 1234.567          # 1 234,57 (selon la culture)
'{0:P1}' -f 0.256              # 25,6 %
'{0:000}' -f 7                 # 007
'{0:yyyy-MM-dd}' -f (Get-Date)
(Get-Date).ToString('yyyyMMdd_HHmmss')
```

### Rechercher des fichiers

#### Par nom

```powershell
Get-ChildItem -Path C:\ -Recurse -Filter 'rapport*.docx' -ErrorAction SilentlyContinue
Get-ChildItem -Path C:\Users -Recurse -Include '*.jpg', '*.png' -File -ErrorAction SilentlyContinue
Get-ChildItem -Recurse -Name | Where-Object { $_ -match '\d{4}-\d{2}-\d{2}' }
```

#### Par date

```powershell
Get-ChildItem -Recurse -File | Where-Object LastWriteTime -gt (Get-Date).AddDays(-1)
Get-ChildItem -Recurse -File | Where-Object { $_.LastWriteTime -lt (Get-Date).AddYears(-1) }
Get-ChildItem -Recurse -File | Where-Object { $_.CreationTime.Year -eq 2026 -and $_.CreationTime.Month -eq 11 }
```

#### Par taille

```powershell
Get-ChildItem -Recurse -File | Where-Object Length -gt 500MB
Get-ChildItem -Recurse -File | Where-Object { $_.Length -eq 0 }          # fichiers vides
```

#### Par attributs

```powershell
Get-ChildItem -Recurse -Force -Hidden
Get-ChildItem -Recurse -Attributes ReadOnly
Get-ChildItem -Recurse -Attributes Directory+Hidden -Force
```

#### Par contenu

```powershell
Get-ChildItem -Recurse -File -Include *.txt, *.md |
    Select-String -Pattern 'budget' -List |
    Select-Object -ExpandProperty Path
```

#### Par propriétés d'un exécutable

```powershell
Get-ChildItem C:\Windows\System32 -Filter *.exe |
    Where-Object { $_.VersionInfo.CompanyName -like '*Microsoft*' } |
    Select-Object Name, @{ N = 'Version'; E = { $_.VersionInfo.FileVersion } } -First 10
```

#### Par signature numérique

```powershell
Get-ChildItem C:\Outils -Recurse -Include *.exe, *.dll |
    Get-AuthenticodeSignature |
    Where-Object Status -ne 'Valid' |
    Select-Object Path, Status
```

#### Doublons

```powershell
Get-ChildItem -Recurse -File |
    Group-Object Length |
    Where-Object Count -gt 1 |
    ForEach-Object Group |
    Get-FileHash |
    Group-Object Hash |
    Where-Object Count -gt 1 |
    ForEach-Object { $_.Group | Select-Object -ExpandProperty Path; '---' }
```

Cette méthode évite de calculer des empreintes pour des fichiers dont la taille est unique.

### Rechercher dans les journaux d'événements

`Get-WinEvent` est la cmdlet de référence ; `-FilterHashtable` filtre à la source (beaucoup plus rapidement que `Where-Object`).

#### Clés de `-FilterHashtable`

| Clé | Contenu |
|---|---|
| `LogName` | Nom du journal (`System`, `Application`, `Security`) |
| `ProviderName` | Source |
| `Id` | Identifiant d'événement (un ou plusieurs) |
| `Level` | 1 critique, 2 erreur, 3 avertissement, 4 information |
| `StartTime`, `EndTime` | Plage de dates |
| `Keywords` | Mots-clés (audit réussi, échec) |
| `UserID` | SID de l'utilisateur |
| `Path` | Fichier `.evtx` |

#### Exemples

```powershell
Get-WinEvent -FilterHashtable @{ LogName = 'System'; Level = 1, 2; StartTime = (Get-Date).AddDays(-1) } -MaxEvents 50 |
    Select-Object TimeCreated, Id, ProviderName, @{ N = 'Message'; E = { $_.Message -split "`n" | Select-Object -First 1 } }

Get-WinEvent -FilterHashtable @{ LogName = 'System'; Id = 41, 6008, 1001 } -MaxEvents 10 |
    Format-List TimeCreated, Id, Message

Get-WinEvent -FilterHashtable @{ LogName = 'Security'; Id = 4625; StartTime = (Get-Date).AddHours(-24) } -ErrorAction SilentlyContinue |
    Measure-Object | Select-Object -ExpandProperty Count

Get-WinEvent -FilterHashtable @{ LogName = 'Application'; ProviderName = 'Application Error' } -MaxEvents 5 |
    Select-Object TimeCreated, Message

Get-WinEvent -Path .\System_sauvegarde.evtx -MaxEvents 100
```

Filtre XPath pour des critères avancés :

```powershell
Get-WinEvent -LogName System -FilterXPath "*[System[(EventID=7036)]]" -MaxEvents 10
```

#### Extraire des données de l'événement (XML)

```powershell
$e = Get-WinEvent -FilterHashtable @{ LogName = 'Security'; Id = 4625 } -MaxEvents 1
$xml = [xml]$e.ToXml()
$xml.Event.EventData.Data | Select-Object Name, '#text'
```

#### Précautions

La lecture du journal Sécurité exige les droits administrateur. Une absence d'événement renvoie l'erreur « Aucun événement ne correspond aux critères » : ajouter `-ErrorAction SilentlyContinue` si c'est attendu.

### Filtrer d'autres sources

| Source | Technique de filtrage à la source |
|---|---|
| Processus | `Get-Process -Name chrome`, `-Id` |
| Services | `Get-Service -Name 'W*'`, `-DisplayName` |
| CIM / WMI | `Get-CimInstance Win32_Service -Filter "State='Running' AND StartMode='Auto'"` (syntaxe WQL) |
| Fichiers | `-Filter`, `-Include`, `-Path` avec jokers |
| Registre | `Get-ChildItem HKLM:\SOFTWARE -Recurse` (puis filtre) ; `Get-ItemProperty` avec jokers de chemin |
| Réseau | `Get-NetTCPConnection -State Listen -LocalPort 443` |
| Active Directory | `Get-ADUser -Filter "Name -like 'A*'"` |
| Applications installées | `Get-Package`, `winget list` |

Exemples :

```powershell
Get-CimInstance Win32_Service -Filter "State='Running'" | Select-Object Name, StartMode
Get-NetTCPConnection -State Listen | Sort-Object LocalPort | Select-Object LocalAddress, LocalPort, OwningProcess
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*' |
    Where-Object DisplayName -like '*Visual*' |
    Select-Object DisplayName, DisplayVersion
```

### Comparer des fichiers et des états

```powershell
# Différences entre deux fichiers texte
Compare-Object (Get-Content .\a.txt) (Get-Content .\b.txt)

# Fichiers présents d'un côté seulement
$a = Get-ChildItem C:\Source -Recurse -File | ForEach-Object { $_.FullName.Substring(9) }
$b = Get-ChildItem D:\Copie -Recurse -File | ForEach-Object { $_.FullName.Substring(9) }
Compare-Object $a $b

# État avant et après
Get-Service | Select-Object Name, Status | Export-Clixml .\services_avant.xml
# ... (opération) ...
Compare-Object (Import-Clixml .\services_avant.xml) (Get-Service | Select-Object Name, Status) -Property Name, Status
```

### Pièges fréquents du chapitre

- Confondre jokers (`-like`) et expressions régulières (`-match`).
- Oublier d'échapper les caractères spéciaux des expressions régulières (`.`, `(`, `[`, `$`).
- Utiliser `-replace` avec un motif non échappé et une chaîne de remplacement entre guillemets doubles (`$1` est interprété par PowerShell).
- Utiliser `Where-Object` pour filtrer des centaines de milliers d'objets alors qu'un filtre à la source existe.
- Oublier `-ErrorAction SilentlyContinue` lors d'une recherche récursive sur des dossiers protégés.
- Croire que `-Include` fonctionne sans `-Recurse`.
- Lire un fichier volumineux avec `Get-Content` sans `-ReadCount` ou sans filtrage en flux.
- Comparer des chaînes sensibles à la casse sans le savoir (`-ceq`, méthodes `.Contains()`).

# Programmer en PowerShell : langage, scripts et données

Cette catégorie couvre les variables, les types et les collections, les conditions et les boucles, les fonctions et les paramètres (fonctions avancées, validation, blocs `Begin`, `Process`, `End`), les scripts et les modules (structure d'un script, gestion des erreurs, journalisation, signature, sécurité, tests), puis les fichiers et les formats de données (CSV, JSON, XML, HTML, services web, gros fichiers). Les fonctionnalités réservées à PowerShell 7 sont signalées.

## PowerShell : variables, types et collections

### Objectifs d'apprentissage

- Créer et utiliser des variables, comprendre leur portée.
- Connaître les types de base, les conversions et leurs pièges.
- Manipuler les chaînes, les nombres, les dates et les booléens.
- Utiliser les tableaux, les listes, les tables de hachage et les objets personnalisés.
- Définir des classes et des énumérations simples.
- Lire et définir des variables d'environnement.

### Les variables

#### Création et lecture

Une variable commence par `$`. Elle se crée par affectation et n'a pas besoin d'être déclarée. Les noms ne sont pas sensibles à la casse.

```powershell
$nom = 'Alice'
$age = 34
$actif = $true
"Bonjour $nom, vous avez $age ans"
$nom.Length
$nom.GetType().Name
```

Noms contenant des caractères spéciaux : `${mon-nom} = 5` ; variables d'environnement : `$env:USERNAME`, `${env:ProgramFiles(x86)}`.

#### Cmdlets de gestion des variables

| Cmdlet | Effet |
|---|---|
| `Get-Variable [<nom>]` | Liste ou lit les variables |
| `Set-Variable -Name x -Value 5` | Crée ou modifie |
| `New-Variable -Name x -Value 5` | Crée (erreur si elle existe) |
| `Clear-Variable x` | Vide la valeur |
| `Remove-Variable x` | Supprime |
| `Get-Variable -Scope Global` | Variables d'une portée |

Options de `New-Variable` et `Set-Variable` : `-Option ReadOnly` (modifiable seulement avec `-Force`), `-Option Constant` (ni modifiable ni supprimable pendant la session), `-Option Private`, `-Option AllScope`.

```powershell
New-Variable -Name TauxTVA -Value 0.2 -Option Constant
Set-Variable -Name Maximum -Value 100 -Option ReadOnly
Get-Variable Taux*
Remove-Variable Maximum -Force
```

#### Variables automatiques

| Variable | Contenu |
|---|---|
| `$_`, `$PSItem` | Objet courant du pipeline |
| `$?` | `$true` si la dernière commande a réussi |
| `$LASTEXITCODE` | Code de sortie du dernier programme externe |
| `$Error` | Tableau des dernières erreurs (`$Error[0]` la plus récente) |
| `$null` | Valeur nulle |
| `$true`, `$false` | Booléens |
| `$args` | Arguments non nommés d'une fonction ou d'un script |
| `$PSScriptRoot`, `$PSCommandPath` | Dossier et chemin du script en cours |
| `$PWD`, `$HOME`, `$PID`, `$Host`, `$PSVersionTable`, `$PROFILE` | Environnement |
| `$MyInvocation` | Informations sur l'appel en cours |
| `$input` | Entrée du pipeline d'une fonction |
| `$Matches` | Résultat de la dernière correspondance `-match` |
| `$OFS` | Séparateur de champs pour la conversion tableau en chaîne (espace par défaut) |

#### Variables de préférence

`$ErrorActionPreference`, `$WarningPreference`, `$VerbosePreference`, `$DebugPreference`, `$InformationPreference`, `$ProgressPreference`, `$ConfirmPreference`, `$WhatIfPreference`, `$OutputEncoding`, `$MaximumHistoryCount`.

#### Portée (scope)

| Portée | Description |
|---|---|
| Globale (`$global:`) | Session entière |
| Script (`$script:`) | Le fichier de script en cours |
| Locale (`$local:`, défaut) | Le bloc ou la fonction en cours |
| Privée (`$private:`) | Invisible des portées enfants |
| Utilisation distante | `$using:variable` dans `Invoke-Command`, `Start-Job`, `ForEach-Object -Parallel` |

Règles :

1. Une portée enfant (fonction, bloc de script) peut **lire** les variables de la portée parente.
2. Une **affectation** dans une portée enfant crée une variable locale qui masque celle du parent ; elle ne modifie pas la variable parente.
3. Pour modifier une variable parente : `$script:compteur++` ou `$global:compteur++`.

```powershell
$compteur = 0
function Incrementer-Mauvais { $compteur++ }          # modifie une copie locale
function Incrementer-Bon { $script:compteur++ }       # modifie la variable du script
Incrementer-Mauvais; $compteur                          # 0
Incrementer-Bon; $compteur                              # 1
```

Les variables globales rendent le code difficile à tester : préférez les paramètres et les valeurs de retour.

#### Contrainte de type

```powershell
[int] $n = 5
$n = '42'          # converti en entier 42
$n = 'abc'         # erreur : conversion impossible
[string] $s = 100
[datetime] $d = '2026-11-23'
[string[]] $liste = 'a', 'b'
```

Une variable typée garde son type : toute valeur affectée est convertie, ou l'affectation échoue.

#### Mode strict

```powershell
Set-StrictMode -Version Latest
```

Provoque une erreur à la lecture d'une variable non initialisée ou d'une propriété inexistante : utile pour détecter les fautes de frappe dans les scripts.

#### Séparer, échanger, affecter plusieurs

```powershell
$a, $b, $c = 1, 2, 3
$a, $b = $b, $a              # échange
$x = $y = 10                  # affectations chaînées
$premier, $reste = 1..5       # $premier = 1, $reste = 2..5
```

### Les types de base

#### Types numériques

| Accélérateur | Type .NET | Plage ou précision |
|---|---|---|
| `[int]` | `Int32` | -2 147 483 648 à 2 147 483 647 |
| `[long]` | `Int64` | environ ±9,2 × 10^18 |
| `[double]` | `Double` | environ 15 chiffres significatifs |
| `[decimal]` | `Decimal` | 28-29 chiffres, exact pour les décimaux (montants) |
| `[byte]` | `Byte` | 0 à 255 |
| `[bigint]` | `System.Numerics.BigInteger` | Précision arbitraire |

Littéraux : `42`, `3000000000` (devient `Int64` si dépassement), `3.14`, `1.5d` (décimal), `1e3`, `0xFF` (hexadécimal), `0b1010` (binaire, PowerShell 7), `1KB`, `2MB`, `3GB`, `4TB`, `5PB`.

```powershell
7 / 2                         # 3,5 (PowerShell ne fait pas de division entière par défaut)
[math]::Floor(7 / 2)          # 3
[int][math]::Truncate(7 / 2)  # 3
7 % 2                         # reste : 1
[math]::Pow(2, 10)            # 1024
[math]::Round(3.14159, 2)     # 3,14
[math]::Sqrt(144)             # 12
0.1 + 0.2 -eq 0.3             # False (double)
0.1d + 0.2d -eq 0.3d          # True (decimal)
[int]::MaxValue
```

Différence avec CMD : `set /a` ne gère que les entiers 32 bits ; PowerShell passe automatiquement au type supérieur et gère les décimaux.

#### Chaînes de caractères

| Syntaxe | Comportement |
|---|---|
| `'texte'` | Littérale : aucune expansion ; `''` pour une apostrophe |
| `"texte $var"` | Expansion des variables et sous-expressions |
| `"$($objet.Propriété)"` | Pour développer une propriété ou une expression |
| `` "`n" `` | Séquences d'échappement : `` `n `` ligne, `` `t `` tabulation, `` `" `` guillemet, ``` `` ``` accent grave, `` `$ `` dollar |
| Chaîne multiligne (here-string) | `@" ... "@` (avec expansion) ou `@' ... '@` (littérale) |

Les marqueurs d'ouverture et de fermeture d'un here-string doivent être seuls sur leur ligne (l'ouverture en fin de ligne, la fermeture au début de ligne).

```powershell
$nom = 'Alice'
"Bonjour $nom"
'Bonjour $nom'
"Il y a $((Get-Process).Count) processus"
"Fichier : $($fichier.Name)"
"Prix : {0:N2} Ar" -f 12345.678
"{0,-10}|{1,8}" -f 'Nom', 'Valeur'
@"
Rapport de $nom
Généré le $(Get-Date -Format 'dd/MM/yyyy')
"@
```

Pièges d'expansion :

```powershell
$fichier = Get-Item C:\Windows\notepad.exe
"Nom : $fichier.Name"           # affiche le chemin complet suivi de ".Name"
"Nom : $($fichier.Name)"        # correct
"Valeur : $env:TEMP\test"       # correct
"Variable : ${nom}_suffixe"     # accolades pour délimiter le nom
"Portée : $global:x"            # « : » après le nom : portée
"Prix en `$ : 5"                # dollar littéral
```

Opérations de chaîne : voir la section [PowerShell : recherche et filtrage](#powershell--recherche-et-filtrage) (méthodes `.Replace()`, `.Split()`, opérateurs `-replace`, `-split`, `-join`).

#### Booléens et valeurs « vraies » ou « fausses »

Dans une condition, ces valeurs sont **fausses** : `$false`, `$null`, `0`, chaîne vide `''`, tableau vide `@()`. Les autres sont vraies (y compris `'0'` et `'false'` en tant que chaînes non vides).

```powershell
if ('0')   { 'vrai' }    # vrai : chaîne non vide
if (0)     { 'vrai' } else { 'faux' }    # faux
if (@())   { 'vrai' } else { 'faux' }    # faux
if (@(0))  { 'vrai' } else { 'faux' }    # faux : un tableau d'un seul élément équivaut à cet élément
if (@(1,2)) { 'vrai' }                    # vrai
```

#### Dates et durées

```powershell
$maintenant = Get-Date
$maintenant.Year; $maintenant.Month; $maintenant.DayOfWeek
Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
(Get-Date).AddDays(7)
(Get-Date).AddMonths(-1)
[datetime]'2026-12-25'
[datetime]::ParseExact('23/11/2026', 'dd/MM/yyyy', $null)
$delai = [datetime]'2026-12-25' - (Get-Date)
$delai.Days
New-TimeSpan -Start (Get-Date) -End '2026-12-25'
New-TimeSpan -Hours 2 -Minutes 30
[timespan]::FromMinutes(90).TotalHours
(Get-Date).ToUniversalTime()
(Get-Date).ToString('o')                      # format ISO 8601 complet
```

Une chaîne de date ambiguë (`'03/04/2026'`) est interprétée selon la culture : privilégier le format ISO `yyyy-MM-dd` ou `ParseExact`.

#### Conversions

```powershell
[int]'42'              # 42
[int]'abc'             # erreur
[int]'3.9'             # 4 (arrondi)
[double]'3,14'         # dépend de la culture : utiliser '3.14'
[string]42             # '42'
[bool]'texte'          # True
[bool]''               # False
[datetime]'2026-11-23'
[char]65               # 'A'
[int][char]'A'         # 65
[byte[]][char[]]'AB'   # 65, 66
'5' + 3                # '53' : l'opérande de gauche décide
5 + '3'                # 8
'5' * 3                # '555'
```

Conversion sûre :

```powershell
$n = 0
if ([int]::TryParse('abc', [ref]$n)) { "Entier : $n" } else { 'Non numérique' }
```

#### Opérateurs de type

```powershell
42 -is [int]                  # True
'a' -is [string]
$null -is [object]            # False
42 -isnot [string]
42 -as [string]               # '42'
'abc' -as [int]               # $null (pas d'erreur)
```

#### Valeur nulle et opérateurs PowerShell 7

```powershell
$x = $null
$x ?? 'valeur par défaut'       # PowerShell 7 : null-coalescing
$x ??= 'initialisé'             # PowerShell 7 : affecte si $null
$condition ? 'oui' : 'non'      # PowerShell 7 : opérateur ternaire
cmd1 && cmd2                     # PowerShell 7 : cmd2 si cmd1 réussit
cmd1 || cmd2                     # PowerShell 7 : cmd2 si cmd1 échoue
```

En Windows PowerShell 5.1, utiliser `if` : `if ($null -eq $x) { $x = 'défaut' }`.

### Les tableaux

#### Création et accès

```powershell
$a = 1, 2, 3
$b = @(1, 2, 3)
$vide = @()
$mots = 'un', 'deux', 'trois'
$plage = 1..10
$mixte = 1, 'a', $true, (Get-Date)

$a[0]           # premier
$a[-1]          # dernier
$a[0..1]        # tranche : éléments 0 et 1
$a[1..($a.Count - 1)]   # tous sauf le premier
$a.Count        # nombre d'éléments (aussi .Length)
```

#### Opérations

| Opération | Syntaxe |
|---|---|
| Ajouter | `$a += 4` (crée un nouveau tableau) |
| Concaténer | `$c = $a + $b` |
| Contient | `$a -contains 2` ; `2 -in $a` |
| Rechercher | `$a -eq 2`, `$a -gt 1`, `$mots -like 'd*'` |
| Index d'une valeur | `[array]::IndexOf($a, 2)` |
| Trier | `$a \| Sort-Object` ; `[array]::Sort($a)` |
| Inverser | `[array]::Reverse($a)` |
| Unique | `$a \| Select-Object -Unique` |
| Joindre | `$mots -join ', '` |
| Parcourir | `foreach ($x in $a) { ... }` |
| Filtrer | `$a.Where({ $_ -gt 1 })` ou `Where-Object` |
| Transformer | `$a.ForEach({ $_ * 2 })` |
| Taille fixe | Un tableau a une taille fixe : `.Add()` échoue |
| Copier | `$copie = $a.Clone()` |

```powershell
$nombres = 1..10
$nombres -gt 5
$nombres.Where({ $_ % 2 -eq 0 })
$nombres.ForEach({ $_ * $_ })
($nombres | Measure-Object -Sum).Sum
$nombres[0..2]
$nombres[-3..-1]
```

#### Tableaux à plusieurs dimensions et tableaux de tableaux

```powershell
$matrice = @(1, 2), @(3, 4)       # tableau de tableaux
$matrice[1][0]                     # 3
$grille = New-Object 'int[,]' 2, 3
$grille[1, 2] = 7
```

#### Piège de performance : `+=`

`$a += $x` crée un nouveau tableau à chaque ajout (copie complète). Sur de grandes boucles, c'est très lent. Solutions :

```powershell
# 1. Laisser PowerShell collecter la sortie de la boucle
$resultat = foreach ($i in 1..10000) { $i * 2 }

# 2. Liste générique redimensionnable
$liste = [System.Collections.Generic.List[int]]::new()
foreach ($i in 1..10000) { $liste.Add($i * 2) }

# 3. ArrayList (ancien) : Add renvoie l'index, il faut le supprimer
$al = [System.Collections.ArrayList]::new()
foreach ($i in 1..10) { [void]$al.Add($i) }
```

#### Listes génériques

```powershell
$l = [System.Collections.Generic.List[string]]::new()
$l.Add('a'); $l.Add('b'); $l.AddRange(@('c', 'd'))
$l.Remove('b')
$l.Insert(0, 'z')
$l.Contains('c')
$l.IndexOf('c')
$l.Sort()
$l.Count
$l.ToArray()
```

Autres collections utiles : `[System.Collections.Generic.Dictionary[string,int]]`, `[System.Collections.Generic.HashSet[string]]` (ensemble sans doublon, recherche rapide), `[System.Collections.Generic.Queue[string]]` (file), `[System.Collections.Generic.Stack[string]]` (pile).

```powershell
$ensemble = [System.Collections.Generic.HashSet[string]]::new()
$ensemble.Add('a') | Out-Null
$ensemble.Add('a')       # False : déjà présent
$ensemble.Count

$pile = [System.Collections.Generic.Stack[string]]::new()
$pile.Push('un'); $pile.Push('deux'); $pile.Pop()

$file = [System.Collections.Generic.Queue[string]]::new()
$file.Enqueue('A'); $file.Enqueue('B'); $file.Dequeue()
```

#### Forcer un tableau et gérer le cas d'un élément unique

```powershell
$resultat = @(Get-ChildItem *.txt)
$resultat.Count               # fonctionne même pour 0 ou 1 élément
```

Sans `@()`, une commande qui renvoie un seul objet donne cet objet (et non un tableau d'un élément) : l'indexation `[0]` peut alors échouer. En PowerShell 3.0 et suivants, `.Count` fonctionne aussi sur un objet unique.

### Les tables de hachage

Une table de hachage associe des clés à des valeurs.

#### Création

```powershell
$h = @{}
$personne = @{ Nom = 'Alice'; Age = 34; Ville = 'Antananarivo' }
$ordonnee = [ordered]@{ Un = 1; Deux = 2; Trois = 3 }
```

Une table de hachage ordinaire ne garantit pas l'ordre ; `[ordered]` le conserve.

#### Opérations

| Opération | Syntaxe |
|---|---|
| Lire | `$personne['Nom']` ou `$personne.Nom` |
| Écrire ou ajouter | `$personne['Pays'] = 'Madagascar'` ; `$personne.Add('Pays', 'Madagascar')` (erreur si la clé existe) |
| Supprimer | `$personne.Remove('Age')` |
| Tester une clé | `$personne.ContainsKey('Nom')` ; `$personne.Keys -contains 'Nom'` |
| Tester une valeur | `$personne.ContainsValue('Alice')` |
| Clés, valeurs | `$personne.Keys`, `$personne.Values` |
| Nombre | `$personne.Count` |
| Parcourir | `foreach ($cle in $personne.Keys) { "$cle = $($personne[$cle])" }` ; `$personne.GetEnumerator() \| Sort-Object Name` |
| Fusionner | `$a + $b` (erreur en cas de clé commune) |
| Copier | `$personne.Clone()` |

```powershell
$stocks = @{ Pommes = 10; Poires = 4; Bananes = 0 }
$stocks['Pommes'] += 5
$stocks.GetEnumerator() | Sort-Object Value -Descending | ForEach-Object { '{0,-10} {1}' -f $_.Name, $_.Value }
$stocks.Keys | Where-Object { $stocks[$_] -eq 0 }
```

#### Utilisations typiques

**Comptage** :

```powershell
$compte = @{}
foreach ($mot in 'a', 'b', 'a', 'c', 'a') { $compte[$mot] = 1 + [int]$compte[$mot] }
$compte
```

**Recherche rapide (index)** :

```powershell
$index = @{}
Get-Service | ForEach-Object { $index[$_.Name] = $_ }
$index['Spooler'].Status
```

**Propriétés calculées** : une table de hachage `@{ Name = ...; Expression = { ... } }` (voir la section [PowerShell : objets et pipelines](#powershell--objets-et-pipelines)).

**Création d'objets** : `[pscustomobject]@{ ... }` (voir la section [PowerShell : objets et pipelines](#powershell--objets-et-pipelines)).

#### Splatting

Le splatting passe un ensemble de paramètres sous forme de table de hachage (`@nom`) : lisible et réutilisable.

```powershell
$params = @{
    Path    = 'C:\Logs'
    Filter  = '*.log'
    Recurse = $true
    File    = $true
}
Get-ChildItem @params

$envoi = @{
    From       = 'rapports@exemple.org'
    To         = 'admin@exemple.org'
    Subject    = 'Rapport'
    SmtpServer = 'smtp.exemple.org'
}
Send-MailMessage @envoi -Body 'Voir pièce jointe'
```

Un tableau peut être « splatté » pour des paramètres positionnels : `$args = 'a.txt', 'b.txt'; Copy-Item @args`. `Send-MailMessage` est obsolète : l'exemple n'illustre que la syntaxe.

### Objets personnalisés (rappel)

```powershell
$objet = [pscustomobject]@{ Nom = 'Alice'; Age = 34 }
$objet | Add-Member -NotePropertyName Pays -NotePropertyValue 'Madagascar'
$objet.PSObject.Properties.Name
$objet | ConvertTo-Json
```

Pour un grand nombre d'objets, `[pscustomobject]` est plus lent que les classes, mais plus simple.

### Classes et énumérations (PowerShell 5.0 et suivants)

#### Énumérations

```powershell
enum Niveau { Debug; Info; Avertissement; Erreur }
[Niveau]::Erreur
[Niveau]'Info'
[int][Niveau]::Avertissement          # 2
[Enum]::GetNames([Niveau])
```

#### Classes

```powershell
class Personne {
    [string] $Nom
    [int] $Age
    hidden [string] $Secret = 'x'

    Personne([string] $nom, [int] $age) {
        $this.Nom = $nom
        $this.Age = $age
    }

    [string] Presenter() {
        return "Je suis $($this.Nom), $($this.Age) ans"
    }

    [void] Vieillir([int] $annees) {
        $this.Age += $annees
    }

    static [Personne] Anonyme() {
        return [Personne]::new('Anonyme', 0)
    }
}

$p = [Personne]::new('Alice', 34)
$p.Presenter()
$p.Vieillir(1)
$p.Age
[Personne]::Anonyme()
$p | Get-Member
```

Héritage :

```powershell
class Employe : Personne {
    [string] $Poste
    Employe([string] $nom, [int] $age, [string] $poste) : base($nom, $age) {
        $this.Poste = $poste
    }
    [string] Presenter() {
        return "$($this.Nom), $($this.Poste)"
    }
}
[Employe]::new('Bob', 28, 'Technicien').Presenter()
```

#### Précautions sur les classes

1. Une méthode de classe ne produit **que** la valeur de `return` : toute autre sortie est supprimée. Pour afficher, utiliser `Write-Host`.
2. Une méthode qui promet un type de retour doit renvoyer sur tous ses chemins d'exécution.
3. Une classe définie dans un script est liée à la session : pour recharger une classe modifiée, ouvrir une nouvelle session (`pwsh`), car PowerShell ne permet pas de redéfinir une classe déjà chargée.
4. Les classes sont utiles pour des modèles de données et des fournisseurs ; pour de simples scripts d'administration, les fonctions et `[pscustomobject]` suffisent.

### Variables d'environnement

| Usage | Syntaxe |
|---|---|
| Lire | `$env:USERNAME`, `$env:Path` |
| Écrire (processus) | `$env:PROJETS = 'D:\Projets'` |
| Supprimer (processus) | `Remove-Item Env:\PROJETS` |
| Lister | `Get-ChildItem Env:` |
| Écrire de façon persistante | `[Environment]::SetEnvironmentVariable('PROJETS', 'D:\Projets', 'User')` |
| Machine (administrateur) | `[Environment]::SetEnvironmentVariable('PROJETS', 'D:\Projets', 'Machine')` |
| Lire une valeur persistante | `[Environment]::GetEnvironmentVariable('PROJETS', 'User')` |
| Ajouter au chemin du processus | `$env:Path += ';C:\Outils'` |

```powershell
$env:PROJETS = 'D:\Projets'
[Environment]::SetEnvironmentVariable('PROJETS', 'D:\Projets', 'User')
$env:Path -split ';'
$env:Path += ';C:\Outils'
```

Ajouter un dossier au `Path` utilisateur de façon persistante :

```powershell
$ancien = [Environment]::GetEnvironmentVariable('Path', 'User')
if ($ancien -notlike '*C:\Outils*') {
    [Environment]::SetEnvironmentVariable('Path', "$ancien;C:\Outils", 'User')
}
```

Cette méthode évite la limite de 1024 caractères de `setx`. Les modifications persistantes ne sont visibles que dans les nouveaux processus.

### Pièges fréquents du chapitre

- Modifier une variable dans une fonction en croyant modifier celle du script (portée).
- Écrire `"$objet.Propriété"` au lieu de `"$($objet.Propriété)"`.
- Utiliser `+=` dans une grande boucle (lent).
- Ajouter à un tableau avec `.Add()` (taille fixe).
- Confondre `'5' + 3` et `5 + '3'`.
- Calculer des montants avec `[double]` plutôt que `[decimal]`.
- Oublier que `[ordered]` est nécessaire pour conserver l'ordre d'une table de hachage.
- Utiliser une table de hachage à la place d'un objet pour la sortie : `Format-Table` n'affichera pas les colonnes attendues (convertir en `[pscustomobject]`).
- Ne pas échapper le `$` dans une chaîne entre guillemets doubles.

## PowerShell : conditions et boucles

### Objectifs d'apprentissage

- Écrire des conditions avec `if`, `elseif`, `else` et `switch`.
- Maîtriser les opérateurs de comparaison, logiques et de motif.
- Utiliser les boucles `foreach`, `for`, `while`, `do` et `ForEach-Object`.
- Contrôler les boucles avec `break`, `continue`, `return` et les étiquettes.
- Éviter les pièges classiques (affectation dans une condition, `>` comme redirection).

### Opérateurs de comparaison

| Opérateur | Signification | Remarque |
|---|---|---|
| `-eq`, `-ne` | Égal, différent | Insensible à la casse pour les chaînes |
| `-gt`, `-ge`, `-lt`, `-le` | Supérieur, supérieur ou égal, inférieur, inférieur ou égal | |
| `-like`, `-notlike` | Jokers `*`, `?`, `[ ]` | Sur toute la chaîne |
| `-match`, `-notmatch` | Expression régulière | Remplit `$Matches` |
| `-contains`, `-notcontains` | La **collection** contient la valeur | Collection à gauche |
| `-in`, `-notin` | La valeur appartient à la collection | Valeur à gauche |
| `-is`, `-isnot` | Test de type | |
| `-ceq`, `-cne`, `-clike`, `-cmatch`... | Versions sensibles à la casse | |
| `-ieq`, `-ilike`... | Versions explicitement insensibles | |
| `-and`, `-or`, `-xor`, `-not`, `!` | Logiques | |
| `-band`, `-bor`, `-bxor`, `-bnot`, `-shl`, `-shr` | Opérations sur les bits | |

Règles importantes :

1. Le type de l'opérande de **gauche** détermine la conversion : `5 -eq '5'` est vrai, `'5' -eq 5` est vrai aussi, mais `'10' -gt '9'` est faux (comparaison de chaînes) alors que `10 -gt '9'` est vrai (comparaison numérique).
2. Si l'opérande de gauche est un **tableau**, l'opérateur de comparaison renvoie les éléments qui correspondent (filtre), non un booléen. `1,2,3 -eq 2` renvoie `2`. Dans un `if`, ce résultat est interprété comme vrai ou faux selon sa valeur : `0,1 -eq 0` renvoie `0`, qui est faux, alors que la condition « contient 0 » est vraie. Utiliser `-contains` ou `-in` pour tester l'appartenance.
3. Comparer à `$null` en plaçant `$null` à gauche : `$null -eq $x`. Sinon, si `$x` est un tableau, le résultat est un filtre.
4. Pour comparer des dates, comparer des objets `[datetime]`, pas des chaînes.

```powershell
5 -eq 5
'Alice' -eq 'alice'           # True
'Alice' -ceq 'alice'          # False
'rapport.pdf' -like '*.pdf'
'abc123' -match '\d+'
1, 2, 3 -contains 2           # True
2 -in 1, 2, 3                 # True
10 -gt 9
'10' -gt '9'                  # False : comparaison alphabétique
42 -is [int]
(Get-Date) -gt [datetime]'2026-01-01'
```

### `if`, `elseif`, `else`

#### Syntaxe

```powershell
if (<condition>) {
    <instructions>
} elseif (<condition>) {
    <instructions>
} else {
    <instructions>
}
```

La condition peut être n'importe quelle expression : le résultat est converti en booléen.

#### Exemples

```powershell
$age = 20
if ($age -ge 18) { 'Majeur' } else { 'Mineur' }

if (Test-Path C:\Windows) { 'Le dossier existe' }

if (-not (Test-Path D:\Sauvegarde)) {
    New-Item -ItemType Directory D:\Sauvegarde | Out-Null
}

$disque = Get-Volume -DriveLetter C
$pourcentage = [math]::Round($disque.SizeRemaining / $disque.Size * 100)
if ($pourcentage -lt 10) { 'Critique' }
elseif ($pourcentage -lt 20) { 'Avertissement' }
else { 'Correct' }

if ($env:USERNAME -eq 'Administrateur' -or $env:USERNAME -like 'admin*') { 'Compte administrateur' }

if ((Get-Service Spooler).Status -ne 'Running') { Start-Service Spooler }
```

L'instruction `if` peut servir d'expression pour affecter : `$etat = if ($ok) { 'OK' } else { 'KO' }`.

#### Opérateurs logiques et priorités

| Opérateur | Effet |
|---|---|
| `-not`, `!` | Négation |
| `-and` | Et (court-circuit : la seconde condition n'est pas évaluée si la première est fausse) |
| `-or` | Ou (court-circuit) |
| `-xor` | Ou exclusif |

Utiliser des parenthèses pour rendre la priorité explicite : `($a -and $b) -or $c`.

```powershell
if ($null -ne $objet -and $objet.Count -gt 0) { ... }     # le court-circuit évite l'erreur sur $null
```

#### Opérateur ternaire et chaînage (PowerShell 7)

```powershell
$etat = $disque.SizeRemaining -gt 10GB ? 'OK' : 'Faible'
Test-Path .\fichier && Get-Content .\fichier
```

#### Pièges

```powershell
if ($x = 5) { ... }        # AFFECTATION, non comparaison : toujours vraie. Utiliser -eq.
$a > 5                      # REDIRECTION : écrit la valeur de $a dans un fichier nommé « 5 »
$a -gt 5                    # comparaison
```

En PowerShell, `>` et `<` ne sont jamais des opérateurs de comparaison.

### `switch`

#### Syntaxe

```powershell
switch [-Wildcard | -Regex | -Exact] [-CaseSensitive] [-File <fichier>] (<expression>) {
    <valeur ou condition> { <instructions> }
    ...
    default { <instructions> }
}
```

#### Fonctionnement

1. Chaque branche est testée dans l'ordre.
2. Plusieurs branches peuvent correspondre : toutes les correspondantes s'exécutent, sauf si `break` arrête l'évaluation.
3. `default` s'exécute si aucune branche ne correspond.
4. Si l'expression est un tableau, `switch` évalue chaque élément.
5. Dans une branche, `$_` est la valeur évaluée.

#### Exemples

```powershell
$jour = 3
switch ($jour) {
    1 { 'Lundi' }
    2 { 'Mardi' }
    3 { 'Mercredi' }
    default { 'Autre jour' }
}

# Conditions sous forme de bloc de script
$note = 14
switch ($note) {
    { $_ -ge 16 } { 'Très bien'; break }
    { $_ -ge 14 } { 'Bien'; break }
    { $_ -ge 10 } { 'Passable'; break }
    default { 'Insuffisant' }
}

# Jokers
switch -Wildcard ('rapport.pdf') {
    '*.pdf' { 'Document PDF' }
    '*.txt' { 'Fichier texte' }
    default { 'Type inconnu' }
}

# Expression régulière
switch -Regex ('192.168.1.10') {
    '^10\.' { 'Réseau 10' }
    '^192\.168\.' { 'Réseau privé 192.168' }
    '^172\.(1[6-9]|2\d|3[01])\.' { 'Réseau privé 172' }
    default { 'Autre' }
}

# Traitement d'un fichier ligne par ligne
switch -Regex -File .\journal.txt {
    'ERROR' { $erreurs++ }
    'WARN'  { $avertissements++ }
}

# Plusieurs valeurs
switch (1, 2, 5) { 1 { 'un' } 2 { 'deux' } default { "autre : $_" } }
```

#### Précautions

Sans `break`, un `switch` peut exécuter plusieurs branches : ajoutez `break` quand une seule doit s'appliquer. Dans un `switch` à l'intérieur d'une boucle, `break` quitte le `switch`, non la boucle (utiliser une étiquette).

### `foreach`

#### Syntaxe

```powershell
foreach ($élément in <collection>) {
    <instructions>
}
```

#### Exemples

```powershell
foreach ($i in 1..5) { "Tour $i" }

foreach ($fichier in Get-ChildItem *.txt) {
    "{0} : {1} octets" -f $fichier.Name, $fichier.Length
}

foreach ($service in 'Spooler', 'BITS') {
    $s = Get-Service $service
    "$($s.Name) : $($s.Status)"
}

$somme = 0
foreach ($n in 1..100) { $somme += $n }
$somme
```

`foreach` charge toute la collection en mémoire avant de commencer : plus rapide mais plus gourmand que `ForEach-Object` pour de très grandes collections.

#### Capturer la sortie d'une boucle

```powershell
$carres = foreach ($n in 1..5) { $n * $n }
$carres
```

#### Modifier une collection pendant le parcours

Ne pas ajouter ou supprimer d'éléments de la collection parcourue : parcourir une copie (`foreach ($x in @($liste))`) ou construire une nouvelle collection.

### `for`

#### Syntaxe

```powershell
for (<initialisation>; <condition>; <incrément>) {
    <instructions>
}
```

#### Exemples

```powershell
for ($i = 1; $i -le 5; $i++) { "i = $i" }
for ($i = 10; $i -gt 0; $i -= 2) { $i }
for ($i = 0; $i -lt $fichiers.Count; $i++) { "$i : $($fichiers[$i].Name)" }

# Boucles imbriquées : table de multiplication
for ($i = 1; $i -le 3; $i++) {
    $ligne = for ($j = 1; $j -le 5; $j++) { '{0,3}' -f ($i * $j) }
    $ligne -join ' '
}
```

Utile quand l'indice compte (parcours d'un tableau, deux collections en parallèle).

### `while`, `do-while`, `do-until`

#### Syntaxe

```powershell
while (<condition>) { <instructions> }               # teste avant ; peut ne jamais s'exécuter
do { <instructions> } while (<condition>)            # exécute au moins une fois ; répète tant que vrai
do { <instructions> } until (<condition>)            # exécute au moins une fois ; répète jusqu'à ce que vrai
```

#### Exemples

```powershell
$i = 0
while ($i -lt 5) { $i; $i++ }

# Saisie validée
do {
    $reponse = Read-Host 'Entrez un nombre entre 1 et 10'
} until ($reponse -match '^\d+$' -and [int]$reponse -ge 1 -and [int]$reponse -le 10)

# Attendre un service
$limite = (Get-Date).AddSeconds(60)
while ((Get-Service Spooler).Status -ne 'Running' -and (Get-Date) -lt $limite) {
    Start-Sleep -Seconds 2
}

# Boucle infinie contrôlée
while ($true) {
    $commande = Read-Host 'Commande (q pour quitter)'
    if ($commande -eq 'q') { break }
    "Vous avez tapé : $commande"
}
```

Précaution : toute boucle d'attente doit avoir une limite de temps ou de tentatives, sinon un script peut bloquer indéfiniment.

### `break`, `continue`, `return`, étiquettes

| Instruction | Effet |
|---|---|
| `break` | Sort de la boucle (ou du `switch`) en cours |
| `continue` | Passe à l'itération suivante |
| `return` | Quitte la fonction ou le script (et renvoie éventuellement une valeur) |
| `exit` | Quitte le script ou la session avec un code de sortie |
| `break étiquette` / `continue étiquette` | Agit sur la boucle étiquetée |

```powershell
foreach ($n in 1..10) {
    if ($n -eq 3) { continue }
    if ($n -eq 7) { break }
    $n
}

:externe foreach ($i in 1..3) {
    foreach ($j in 1..3) {
        if ($i * $j -eq 4) { break externe }
        "$i x $j"
    }
}
```

#### `ForEach-Object` : attention

Dans le bloc d'un `ForEach-Object`, `break` et `continue` ne se comportent pas comme dans une boucle `foreach` : ils peuvent arrêter toute l'instruction englobante, voire le script. Pour passer à l'élément suivant dans `ForEach-Object`, utiliser `return` ; pour arrêter tôt, utiliser `Select-Object -First n` ou une boucle `foreach`.

```powershell
1..10 | ForEach-Object {
    if ($_ % 2 -eq 0) { return }    # équivaut à continue
    $_
}
```

### Parcours de structures

```powershell
# Table de hachage
$h = @{ a = 1; b = 2 }
foreach ($cle in $h.Keys) { "$cle = $($h[$cle])" }
foreach ($entree in $h.GetEnumerator()) { "$($entree.Key) = $($entree.Value)" }

# Deux collections en parallèle
$noms = 'Alice', 'Bob'
$ages = 34, 28
for ($i = 0; $i -lt $noms.Count; $i++) { "$($noms[$i]) : $($ages[$i])" }

# Arborescence récursive à la main
function Parcourir($dossier, $niveau = 0) {
    Get-ChildItem $dossier -Directory -ErrorAction SilentlyContinue | ForEach-Object {
        ('  ' * $niveau) + $_.Name
        Parcourir $_.FullName ($niveau + 1)
    }
}
```

### Comparaison avec CMD

| Besoin | CMD | PowerShell |
|---|---|---|
| Condition | `if exist f (...) else (...)` | `if (Test-Path f) { } else { }` |
| Comparaison de nombres | `if %a% gtr 5` | `if ($a -gt 5)` |
| Comparaison de chaînes | `if "%a%"=="x"` | `if ($a -eq 'x')` (insensible à la casse) |
| Boucle de 1 à n | `for /l %i in (1,1,n)` | `foreach ($i in 1..$n)` ou `for` |
| Parcours de fichiers | `for %f in (*.txt)` | `foreach ($f in Get-ChildItem *.txt)` |
| Lire un fichier ligne par ligne | `for /f "delims=" %l in (f.txt)` | `foreach ($l in Get-Content f.txt)` |
| Boucle conditionnelle | `goto` + `if` | `while`, `do-until` |
| Sélection multiple | `if` en cascade | `switch` |
| Saut | `goto :label` | Pas de `goto` : utiliser des fonctions, des boucles et `break` étiquetés |

### Pièges fréquents du chapitre

- Utiliser `=` à la place de `-eq` dans une condition.
- Écrire `$a > 5` en pensant à une comparaison (création d'un fichier).
- Comparer des nombres stockés en chaînes (ordre alphabétique).
- Tester un tableau avec `-eq` au lieu de `-contains` ou `-in`.
- Oublier `break` dans un `switch`.
- Utiliser `break` ou `continue` dans `ForEach-Object`.
- Écrire des boucles d'attente sans limite.
- Modifier une collection pendant son parcours.

## PowerShell : fonctions et paramètres

### Objectifs d'apprentissage

- Écrire des fonctions simples et avancées.
- Définir des paramètres typés, obligatoires, positionnels, avec valeurs par défaut.
- Valider les paramètres avec les attributs de validation.
- Gérer l'entrée du pipeline avec `Begin`, `Process`, `End`.
- Utiliser `CmdletBinding`, `SupportsShouldProcess`, les jeux de paramètres.
- Documenter les fonctions avec l'aide intégrée.
- Comprendre les valeurs de retour et la portée.

### Fonction simple

```powershell
function Dire-Bonjour {
    'Bonjour !'
}
Dire-Bonjour

function Dire-Bonjour2 {
    param([string] $Nom = 'monde')
    "Bonjour $Nom !"
}
Dire-Bonjour2
Dire-Bonjour2 -Nom Alice
Dire-Bonjour2 Alice
```

Règles de nommage :

- Utiliser la forme `Verbe-Nom` avec un verbe approuvé (`Get-Verb`) : `Get-`, `Set-`, `New-`, `Remove-`, `Test-`, `Invoke-`, `Convert-`, `Export-`, `Import-`.
- Le nom (substantif) est au singulier et précis : `Get-FolderSize`.
- Éviter un préfixe qui entre en conflit avec une cmdlet existante ; éventuellement un préfixe propre (`Get-ZzFolderSize`).

Une fonction est définie dans la session ; elle disparaît à la fermeture. On la conserve dans un script chargé (`. .\fonctions.ps1`), un profil ou un module (voir la section [PowerShell : scripts et modules](#powershell--scripts-et-modules)).

### Les paramètres

#### Syntaxe

```powershell
function Nom-Fonction {
    param(
        [Type] $Nom1,
        [Type] $Nom2 = <valeur par défaut>,
        [switch] $Option
    )
    ...
}
```

#### Types de paramètres

| Type | Utilisation |
|---|---|
| `[string]`, `[int]`, `[datetime]`, `[double]`... | Valeur typée |
| `[string[]]` | Tableau de chaînes |
| `[switch]` | Commutateur : présent (`$true`) ou absent (`$false`) |
| `[bool]` | Booléen (appel `-Param $true`) |
| `[hashtable]`, `[pscustomobject]`, `[scriptblock]`, `[System.IO.FileInfo]` | Types spécialisés |
| `[ValidateSet(...)]` etc. | Validation (voir plus bas) |

#### Paramètres positionnels, nommés, valeurs par défaut

```powershell
function Copier-Fichier {
    param(
        [string] $Source,
        [string] $Destination = "$env:TEMP",
        [switch] $Ecraser
    )
    Copy-Item -Path $Source -Destination $Destination -Force:$Ecraser
}
Copier-Fichier .\a.txt
Copier-Fichier .\a.txt D:\Copies -Ecraser
Copier-Fichier -Source .\a.txt -Destination D:\Copies
```

`-Force:$Ecraser` transmet la valeur d'un commutateur à un commutateur d'une autre cmdlet.

#### Arguments inconnus : `$args` et `@args`

```powershell
function Afficher-Args { "Reçu $($args.Count) argument(s) : $args" }
Afficher-Args a b c

function ll { Get-ChildItem -Force @args }       # relaie tous les arguments
ll C:\Windows -Filter *.exe
```

Pour une fonction avancée, préférer des paramètres déclarés.

### Attributs de paramètre : `[Parameter()]`

| Propriété | Effet |
|---|---|
| `Mandatory` | Le paramètre est obligatoire (PowerShell le demande s'il est absent) |
| `Position = n` | Position pour un appel sans nom |
| `ValueFromPipeline` | Accepte l'objet du pipeline par valeur |
| `ValueFromPipelineByPropertyName` | Accepte la propriété de même nom d'un objet du pipeline |
| `ValueFromRemainingArguments` | Reçoit tous les arguments restants |
| `HelpMessage = '...'` | Message d'aide quand la valeur est demandée |
| `ParameterSetName = '...'` | Jeu de paramètres |
| `DontShow` | Masque le paramètre de la complétion |

```powershell
function Get-TailleDossier {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory, Position = 0, ValueFromPipeline, ValueFromPipelineByPropertyName,
                   HelpMessage = 'Chemin du dossier')]
        [Alias('Path', 'FullName')]
        [string[]] $Chemin
    )
    process {
        foreach ($c in $Chemin) {
            $taille = (Get-ChildItem -LiteralPath $c -Recurse -File -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum
            [pscustomobject]@{ Dossier = $c; Taille_Mo = [math]::Round($taille / 1MB, 1) }
        }
    }
}

Get-TailleDossier C:\Windows\Logs
'C:\Windows\Logs', 'C:\Windows\Temp' | Get-TailleDossier
Get-ChildItem C:\Windows -Directory | Get-TailleDossier | Sort-Object Taille_Mo -Descending | Select-Object -First 3
```

Le paramètre `-Chemin` accepte les chaînes du pipeline (par valeur) et les objets qui ont une propriété `FullName` ou `Path` (par nom de propriété, grâce aux alias).

### Attributs de validation

| Attribut | Vérification |
|---|---|
| `[ValidateSet('a','b','c')]` | La valeur appartient à la liste (et fournit la complétion par Tab) |
| `[ValidateRange(1, 100)]` | Nombre dans l'intervalle (`[ValidateRange('Positive')]` en PowerShell 6.2 et suivants) |
| `[ValidatePattern('^\d{3}$')]` | La valeur correspond à l'expression régulière |
| `[ValidateLength(1, 10)]` | Longueur de chaîne |
| `[ValidateCount(1, 5)]` | Nombre d'éléments d'un tableau |
| `[ValidateScript({ Test-Path $_ })]` | Bloc de script qui renvoie vrai ou faux (ou lève une exception) |
| `[ValidateNotNull()]`, `[ValidateNotNullOrEmpty()]` | Interdit nul et vide |
| `[AllowNull()]`, `[AllowEmptyString()]`, `[AllowEmptyCollection()]` | Autorise ce que Mandatory interdit |
| `[ValidateDrive('C','D')]`, `[ValidateUserDrive()]` | Lecteurs autorisés |
| `[ValidateTrustedData()]` | Données sûres (sécurité) |

```powershell
function Set-Environnement {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory)]
        [ValidateSet('Dev', 'Test', 'Prod')]
        [string] $Nom,

        [ValidateRange(1, 65535)]
        [int] $Port = 8080,

        [ValidatePattern('^[A-Za-z0-9_-]{3,20}$')]
        [string] $Projet = 'demo',

        [ValidateScript({ Test-Path $_ -PathType Container })]
        [string] $Dossier = $HOME
    )
    "Environnement $Nom, port $Port, projet $Projet, dossier $Dossier"
}

Set-Environnement -Nom Dev
Set-Environnement -Nom Prod -Port 443 -Projet 'shop-2026'
Set-Environnement -Nom Autre         # erreur : valeur absente de l'ensemble
```

Pour un message d'erreur personnalisé avec `ValidateScript`, lever une exception explicite :

```powershell
[ValidateScript({
    if (Test-Path $_ -PathType Container) { $true }
    else { throw "Le dossier '$_' est introuvable." }
})]
[string] $Dossier
```

### Jeux de paramètres

Un jeu de paramètres définit des combinaisons mutuellement exclusives.

```powershell
function Get-Fichiers {
    [CmdletBinding(DefaultParameterSetName = 'ParDossier')]
    param(
        [Parameter(ParameterSetName = 'ParDossier', Mandatory, Position = 0)]
        [string] $Dossier,

        [Parameter(ParameterSetName = 'ParExtension', Mandatory)]
        [string] $Extension,

        [Parameter(ParameterSetName = 'ParExtension')]
        [Parameter(ParameterSetName = 'ParDossier')]
        [switch] $Recurse
    )
    switch ($PSCmdlet.ParameterSetName) {
        'ParDossier'   { Get-ChildItem $Dossier -Recurse:$Recurse -File }
        'ParExtension' { Get-ChildItem -Filter "*$Extension" -Recurse:$Recurse -File }
    }
}
Get-Fichiers C:\Windows
Get-Fichiers -Extension .log -Recurse
```

L'aide (`Get-Help Get-Fichiers`) présente alors deux syntaxes distinctes.

### Fonctions avancées : `[CmdletBinding()]`

Ajouter `[CmdletBinding()]` au-dessus de `param` donne à la fonction le comportement d'une cmdlet.

| Fonctionnalité | Effet |
|---|---|
| Paramètres communs | `-Verbose`, `-Debug`, `-ErrorAction`, `-WarningAction`, `-InformationAction`, `-ErrorVariable`, `-OutVariable`, etc. |
| `SupportsShouldProcess` | Ajoute `-WhatIf` et `-Confirm` |
| `ConfirmImpact = 'High'` | Demande confirmation par défaut pour les actions à fort impact |
| `DefaultParameterSetName` | Jeu de paramètres par défaut |
| `PositionalBinding = $false` | Interdit la liaison positionnelle |
| `[OutputType([type])]` | Documente le type renvoyé |
| `$PSCmdlet` | Accès à la cmdlet : `ShouldProcess`, `ThrowTerminatingError`, `ParameterSetName` |

#### `SupportsShouldProcess`

```powershell
function Remove-FichiersAnciens {
    [CmdletBinding(SupportsShouldProcess, ConfirmImpact = 'High')]
    param(
        [Parameter(Mandatory)] [string] $Dossier,
        [int] $Jours = 30
    )
    $limite = (Get-Date).AddDays(-$Jours)
    Get-ChildItem -LiteralPath $Dossier -File -Recurse | Where-Object LastWriteTime -lt $limite | ForEach-Object {
        if ($PSCmdlet.ShouldProcess($_.FullName, 'Supprimer')) {
            Remove-Item -LiteralPath $_.FullName -Force
            Write-Verbose "Supprimé : $($_.FullName)"
        }
    }
}
Remove-FichiersAnciens -Dossier C:\Temp -Jours 60 -WhatIf
Remove-FichiersAnciens -Dossier C:\Temp -Jours 60 -Verbose
```

Avec `ConfirmImpact = 'High'`, PowerShell demande confirmation selon `$ConfirmPreference` (par défaut `High`). `-WhatIf` n'exécute rien et affiche « Opération "Supprimer" en cours sur la cible ... ».

#### Messages `Write-Verbose`, `Write-Debug`

Avec `[CmdletBinding()]`, `-Verbose` active l'affichage des `Write-Verbose` de la fonction. `-Debug` active `Write-Debug` (avec invite de poursuite).

### Les blocs `Begin`, `Process`, `End`

Pour traiter l'entrée du pipeline objet par objet, une fonction avancée utilise trois blocs :

| Bloc | Exécution |
|---|---|
| `begin { }` | Une fois, avant le premier objet (initialisations) |
| `process { }` | Pour chaque objet reçu |
| `end { }` | Une fois, après le dernier objet (synthèse) |

```powershell
function Measure-Taille {
    [CmdletBinding()]
    param(
        [Parameter(ValueFromPipeline, Mandatory)]
        [System.IO.FileInfo] $Fichier
    )
    begin   { $total = 0; $nombre = 0 }
    process { $total += $Fichier.Length; $nombre++ }
    end     { [pscustomobject]@{ Fichiers = $nombre; Taille_Mo = [math]::Round($total / 1MB, 2) } }
}
Get-ChildItem C:\Windows -File | Measure-Taille
```

Sans `process`, une fonction qui reçoit l'entrée du pipeline ne traite que le dernier objet (le code s'exécute dans `end`). Une fonction simple (sans `begin/process/end`) lit le pipeline via `$input`.

```powershell
function Compter-Lignes { ($input | Measure-Object).Count }
Get-Content .\f.txt | Compter-Lignes
```

#### Filtre

```powershell
filter Double { $_ * 2 }
1..5 | Double
```

Un `filter` est une fonction dont le corps est un bloc `process`.

### Valeurs de retour et sortie

Tout ce qu'une fonction écrit dans le flux de sortie est renvoyé, pas seulement la valeur de `return`.

```powershell
function Mauvais {
    $liste = [System.Collections.ArrayList]::new()
    $liste.Add('a')          # renvoie l'index 0 : pollue la sortie
    'valeur'
}
Mauvais                        # renvoie 0 puis 'valeur'

function Bon {
    $liste = [System.Collections.ArrayList]::new()
    [void]$liste.Add('a')
    return 'valeur'
}
```

Sources fréquentes de pollution : `Add()` d'ArrayList, `New-Item`, `Copy-Item -PassThru`, `$hash.Add()` qui ne renvoie rien mais `$set.Add()` d'un HashSet qui renvoie un booléen. Solutions : `[void]`, `| Out-Null`, `$null = ...`.

`return` envoie une valeur et quitte :

```powershell
function Test-Pair {
    param([int] $n)
    return ($n % 2 -eq 0)
}
Test-Pair 4
```

Plusieurs valeurs : retourner un objet ou un tableau (`return $a, $b` renvoie un tableau).

```powershell
function Get-Stats {
    param([int[]] $Nombres)
    $m = $Nombres | Measure-Object -Average -Minimum -Maximum
    [pscustomobject]@{ Moyenne = $m.Average; Min = $m.Minimum; Max = $m.Maximum }
}
$s = Get-Stats 3, 8, 1
$s.Max
```

#### Sortie de l'écran ou des données ?

| Besoin | Cmdlet |
|---|---|
| Données pour la suite du pipeline | Renvoyer l'objet (ou `Write-Output`) |
| Message informatif à l'utilisateur | `Write-Host` (ou `Write-Information`) |
| Détails de diagnostic | `Write-Verbose` |
| Avertissement | `Write-Warning` |
| Erreur | `Write-Error` (non fatale) ou `throw` (fatale) |

### Documentation par commentaires (aide intégrée)

```powershell
function Get-TailleDossier {
    <#
    .SYNOPSIS
        Calcule la taille d'un ou plusieurs dossiers.
    .DESCRIPTION
        Parcourt récursivement chaque dossier indiqué et renvoie un objet avec la taille en Mo.
    .PARAMETER Chemin
        Chemin d'un ou plusieurs dossiers (accepte le pipeline).
    .EXAMPLE
        Get-TailleDossier C:\Windows\Logs
    .EXAMPLE
        Get-ChildItem C:\Users -Directory | Get-TailleDossier
    .INPUTS
        System.String
    .OUTPUTS
        System.Management.Automation.PSCustomObject
    .NOTES
        Auteur : exemple du cours.
    #>
    [CmdletBinding()]
    param([Parameter(Mandatory, ValueFromPipeline)] [string[]] $Chemin)
    process { ... }
}
Get-Help Get-TailleDossier -Examples
```

Mots-clés d'aide : `.SYNOPSIS`, `.DESCRIPTION`, `.PARAMETER`, `.EXAMPLE`, `.INPUTS`, `.OUTPUTS`, `.NOTES`, `.LINK`.

### Portée et récursivité

```powershell
$x = 'global'
function Voir { $x }                # lit la variable parente
function Changer { $x = 'local'; $x }   # crée une variable locale
function ChangerParent { $script:x = 'modifié' }
```

Récursivité :

```powershell
function Get-Factorielle {
    param([int] $n)
    if ($n -le 1) { return 1 }
    return $n * (Get-Factorielle ($n - 1))
}
Get-Factorielle 5
```

Appels : les arguments d'une fonction PowerShell se passent **sans parenthèses ni virgules** : `Fonction arg1 arg2` (et non `Fonction(arg1, arg2)`, qui passe un tableau en un seul argument).

### Blocs de script et fonctions comme valeurs

```powershell
$carre = { param($n) $n * $n }
& $carre 5
$carre.Invoke(6)

function Appliquer {
    param([int[]] $Valeurs, [scriptblock] $Operation)
    foreach ($v in $Valeurs) { & $Operation $v }
}
Appliquer -Valeurs 1, 2, 3 -Operation { param($n) $n + 10 }
```

### Charger et partager des fonctions

| Méthode | Principe |
|---|---|
| Dot-sourcing | `. .\fonctions.ps1` : exécute le script dans la portée courante et expose ses fonctions |
| Profil | Placer les fonctions dans `$PROFILE` |
| Module | Fichier `.psm1` importé avec `Import-Module` (voir la section [PowerShell : scripts et modules](#powershell--scripts-et-modules)) |

Contenu de `fonctions.ps1` :

```powershell
function Get-TailleDossier { ... }
function Test-PortOuvert { ... }
```

### Pièges fréquents du chapitre

- Appeler une fonction avec des parenthèses et des virgules (`Fonction(1, 2)`).
- Oublier que tout ce qui est écrit dans le flux de sortie est renvoyé.
- Écrire une fonction destinée au pipeline sans bloc `process`.
- Déclarer `Mandatory` avec une valeur par défaut (sans effet utile).
- Utiliser `Write-Host` pour renvoyer des données.
- Modifier une variable globale au lieu de passer des paramètres et de renvoyer une valeur.
- Définir des fonctions dans un script lancé normalement (elles disparaissent à la fin du script).
- Oublier `-LiteralPath` pour des chemins qui contiennent des crochets.

## PowerShell : scripts et modules

### Objectifs d'apprentissage

- Structurer un script fiable : en-tête, prérequis, paramètres, fonctions, programme principal, code de sortie.
- Gérer les erreurs avec `try`, `catch`, `finally`, `throw`, `trap` et les préférences d'erreur.
- Journaliser l'exécution.
- Signer un script et appliquer les règles de sécurité.
- Créer, installer et tester un module.

### Structure d'un script

Un script PowerShell est un fichier `.ps1` contenant des commandes. Modèle recommandé :

```powershell
<#
.SYNOPSIS
    Sauvegarde un dossier dans une archive horodatée.
.DESCRIPTION
    Crée une archive ZIP du dossier source dans le dossier de destination,
    conserve les N dernières archives et journalise l'exécution.
.PARAMETER Source
    Dossier à sauvegarder.
.PARAMETER Destination
    Dossier de destination des archives.
.PARAMETER Conserver
    Nombre d'archives à conserver (7 par défaut).
.EXAMPLE
    .\Sauvegarder.ps1 -Source C:\Donnees -Destination D:\Sauvegardes -WhatIf
.NOTES
    Codes de sortie : 0 succès, 1 erreur de paramètre, 2 erreur d'exécution.
#>
#Requires -Version 5.1

[CmdletBinding(SupportsShouldProcess)]
param(
    [Parameter(Mandatory)]
    [ValidateScript({ Test-Path -LiteralPath $_ -PathType Container })]
    [string] $Source,

    [Parameter(Mandatory)]
    [string] $Destination,

    [ValidateRange(1, 365)]
    [int] $Conserver = 7
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

# --- Fonctions ---------------------------------------------------------------
function Write-Journal {
    param([string] $Message, [ValidateSet('INFO', 'WARN', 'ERROR')] [string] $Niveau = 'INFO')
    $ligne = '{0:yyyy-MM-dd HH:mm:ss} [{1}] {2}' -f (Get-Date), $Niveau, $Message
    Add-Content -Path $script:FichierJournal -Value $ligne -Encoding UTF8
    Write-Verbose $ligne
}

# --- Programme principal -----------------------------------------------------
try {
    $null = New-Item -ItemType Directory -Path $Destination -Force
    $script:FichierJournal = Join-Path $Destination 'sauvegarde.log'

    $archive = Join-Path $Destination ('sauvegarde_{0:yyyyMMdd_HHmmss}.zip' -f (Get-Date))
    Write-Journal "Début : $Source -> $archive"

    if ($PSCmdlet.ShouldProcess($archive, 'Créer l''archive')) {
        Compress-Archive -Path (Join-Path $Source '*') -DestinationPath $archive -CompressionLevel Optimal
        Write-Journal "Archive créée ($([math]::Round((Get-Item $archive).Length / 1MB, 1)) Mo)"
    }

    Get-ChildItem -Path $Destination -Filter 'sauvegarde_*.zip' |
        Sort-Object LastWriteTime -Descending |
        Select-Object -Skip $Conserver |
        ForEach-Object {
            if ($PSCmdlet.ShouldProcess($_.FullName, 'Supprimer l''ancienne archive')) {
                Remove-Item -LiteralPath $_.FullName -Force
                Write-Journal "Supprimée : $($_.Name)" 'WARN'
            }
        }

    Write-Journal 'Terminé'
    exit 0
}
catch {
    if ($script:FichierJournal) { Write-Journal $_.Exception.Message 'ERROR' }
    Write-Error $_
    exit 2
}
```

#### Les éléments d'un bon script

| Élément | Rôle |
|---|---|
| Aide par commentaires | Documentation accessible par `Get-Help .\script.ps1` |
| `#Requires` | Exige une version, un module, des droits (voir ci-dessous) |
| `[CmdletBinding()]` et `param()` | Paramètres typés et validés, paramètres communs, `-WhatIf` |
| `Set-StrictMode -Version Latest` | Détecte les variables non initialisées |
| `$ErrorActionPreference = 'Stop'` | Transforme les erreurs non fatales en erreurs interceptables |
| Fonctions | Unités testables et réutilisables |
| `try/catch/finally` | Gestion centralisée des erreurs |
| Journalisation | Trace pour le diagnostic |
| `exit <code>` | Code de retour exploitable par le planificateur ou un autre script |

#### `#Requires`

| Directive | Effet |
|---|---|
| `#Requires -Version 5.1` | Version minimale de PowerShell |
| `#Requires -Modules NetTCPIP` | Module obligatoire |
| `#Requires -RunAsAdministrator` | Exige une console élevée (Windows) |
| `#Requires -PSEdition Core` | Exige PowerShell 7 (ou `Desktop` pour 5.1) |

La directive doit figurer au début du script ; si elle n'est pas respectée, le script ne démarre pas.

#### Variables utiles dans un script

| Variable | Contenu |
|---|---|
| `$PSScriptRoot` | Dossier du script |
| `$PSCommandPath` | Chemin complet du script |
| `$MyInvocation.MyCommand.Name` | Nom du script |
| `$args` | Arguments non déclarés |
| `$PSBoundParameters` | Paramètres effectivement passés (table de hachage) |

#### Exécuter un script

```powershell
.\Sauvegarder.ps1 -Source C:\Donnees -Destination D:\Sauvegardes -WhatIf
.\Sauvegarder.ps1 -Source C:\Donnees -Destination D:\Sauvegardes -Verbose
powershell -NoProfile -ExecutionPolicy Bypass -File "C:\Scripts\Sauvegarder.ps1" -Source C:\Donnees -Destination D:\Sauvegardes
$LASTEXITCODE
```

Depuis CMD, `echo %errorlevel%` renvoie le code de `exit` lorsque le script est lancé avec `-File`. Avec `-Command`, le code est 0 ou 1 selon la réussite de la dernière commande.

#### Conventions d'écriture

1. Un fichier par script, un nom `Verbe-Nom.ps1` ou descriptif.
2. Indentation de quatre espaces, accolades ouvrantes en fin de ligne.
3. Noms de variables explicites ; pas d'alias dans un script (écrire `Where-Object`, non `?`).
4. Chemins construits avec `Join-Path` et `$PSScriptRoot`, jamais en dur quand c'est évitable.
5. Pas de dépendance à l'état de la session (dossier courant, variables globales).
6. Encodage du fichier : UTF-8 avec BOM pour que Windows PowerShell 5.1 lise correctement les caractères accentués.

### Gestion des erreurs

#### Erreurs fatales et non fatales

| Type | Comportement | Exemples |
|---|---|---|
| Erreur non fatale (non terminante) | L'erreur est affichée, la commande continue | `Get-Item` sur un chemin inexistant, `Write-Error` |
| Erreur fatale (terminante) | Interrompt la commande, le bloc ou le script, et peut être interceptée | `throw`, erreurs d'exécution .NET, `-ErrorAction Stop` |

`try/catch` n'intercepte que les erreurs fatales. Pour intercepter une erreur non fatale, la rendre fatale avec `-ErrorAction Stop` (sur la commande) ou `$ErrorActionPreference = 'Stop'` (globalement).

#### `-ErrorAction` et `$ErrorActionPreference`

| Valeur | Effet |
|---|---|
| `Continue` | Affiche l'erreur et continue (défaut) |
| `SilentlyContinue` | N'affiche pas l'erreur, l'ajoute à `$Error`, continue |
| `Ignore` | Ne l'affiche pas et ne l'ajoute pas à `$Error` |
| `Stop` | Transforme en erreur fatale |
| `Inquire` | Demande à l'utilisateur |
| `Suspend` | Suspend un flux de travail (obsolète) |

#### `try`, `catch`, `finally`

```powershell
try {
    $contenu = Get-Content -Path .\inexistant.txt -ErrorAction Stop
    "Lu : $($contenu.Count) lignes"
}
catch [System.Management.Automation.ItemNotFoundException] {
    Write-Warning "Fichier introuvable : $($_.Exception.Message)"
}
catch [System.UnauthorizedAccessException] {
    Write-Warning 'Accès refusé'
}
catch {
    Write-Error "Erreur inattendue : $($_.Exception.Message)"
    throw          # relance l'erreur courante
}
finally {
    Write-Verbose 'Nettoyage effectué'
}
```

Règles :

1. Les blocs `catch` typés sont évalués dans l'ordre ; le premier qui correspond s'exécute ; placer le plus spécifique en premier et le `catch` générique en dernier.
2. `finally` s'exécute toujours, qu'il y ait erreur ou non : l'utiliser pour libérer des ressources (fichiers, connexions, sessions).
3. Dans `catch`, `$_` (ou `$PSItem`) est l'enregistrement d'erreur.
4. `throw` seul, dans un `catch`, relance l'erreur courante.

#### Informations d'une erreur

| Expression | Contenu |
|---|---|
| `$_.Exception.Message` | Message d'erreur |
| `$_.Exception.GetType().FullName` | Type de l'exception |
| `$_.CategoryInfo` | Catégorie, activité, cible |
| `$_.FullyQualifiedErrorId` | Identifiant d'erreur |
| `$_.TargetObject` | Objet concerné |
| `$_.InvocationInfo.ScriptLineNumber` | Ligne du script |
| `$_.InvocationInfo.PositionMessage` | Contexte de la ligne en erreur |
| `$_.ScriptStackTrace` | Pile d'appels |
| `$Error[0]` | Dernière erreur de la session |

Pour connaître le type d'une exception à intercepter : provoquer l'erreur puis `$Error[0].Exception.GetType().FullName`.

#### `throw` et `Write-Error`

```powershell
throw 'Paramètre invalide'                                   # erreur fatale avec un message
throw [System.ArgumentException]::new('Valeur incorrecte', 'Nom')
Write-Error 'Fichier manquant' -ErrorAction Continue         # erreur non fatale
Write-Error -Message 'Fichier manquant' -Category ObjectNotFound -TargetObject $chemin -ErrorId 'FichierManquant'
```

Dans une fonction avancée : `$PSCmdlet.ThrowTerminatingError($erreur)` pour signaler une erreur fatale comme une cmdlet.

#### `-ErrorVariable`, `$?`, `$Error`

```powershell
Get-ChildItem C:\Interdit -ErrorAction SilentlyContinue -ErrorVariable erreurs
if ($erreurs) { "Erreurs : $($erreurs.Count)" }
Get-Item .\absent.txt -ErrorAction SilentlyContinue
$?                        # False
$Error.Count
$Error.Clear()
```

#### Programmes externes

Les programmes externes (`robocopy`, `ping`, `ipconfig`) ne lèvent pas d'exception : tester `$LASTEXITCODE`.

```powershell
robocopy C:\Source D:\Cible /e /r:2 /w:5 | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy a échoué (code $LASTEXITCODE)" }
```

Dans PowerShell 7.4 et suivants, la variable `$PSNativeCommandUseErrorActionPreference = $true` fait traiter un code de sortie non nul comme une erreur ; ce n'est pas adapté à `robocopy` (codes 1 à 7 = succès).

#### `trap` (ancien mécanisme)

```powershell
trap {
    Write-Warning "Erreur : $($_.Exception.Message)"
    continue
}
1 / 0
'Suite'
```

`trap` est conservé pour compatibilité ; préférer `try/catch`.

#### Modèle : nouvelle tentative

```powershell
function Invoke-Reessai {
    param([scriptblock] $Action, [int] $Essais = 3, [int] $PauseSec = 2)
    for ($i = 1; $i -le $Essais; $i++) {
        try { return & $Action }
        catch {
            Write-Warning "Essai $i/$Essais : $($_.Exception.Message)"
            if ($i -eq $Essais) { throw }
            Start-Sleep -Seconds ($PauseSec * $i)
        }
    }
}
Invoke-Reessai { Get-Content .\absent.txt -ErrorAction Stop } -Essais 2 -PauseSec 1
```

#### Précautions

- `$ErrorActionPreference = 'Stop'` change le comportement de **toutes** les commandes du script : certaines erreurs bénignes deviennent fatales. Adapter localement avec `-ErrorAction SilentlyContinue` sur les commandes concernées.
- Un `catch` vide masque les problèmes : au minimum journaliser.
- Ne pas utiliser les exceptions pour le déroulement normal (par exemple tester l'existence avec `Test-Path` plutôt que d'intercepter une erreur).

### Journalisation

#### Fonction simple

```powershell
function Write-Log {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory, Position = 0)] [string] $Message,
        [ValidateSet('INFO', 'WARN', 'ERROR', 'DEBUG')] [string] $Niveau = 'INFO',
        [string] $Fichier = (Join-Path $PSScriptRoot 'script.log')
    )
    $ligne = '{0:yyyy-MM-dd HH:mm:ss} [{1,-5}] {2}' -f (Get-Date), $Niveau, $Message
    Add-Content -Path $Fichier -Value $ligne -Encoding UTF8
    switch ($Niveau) {
        'WARN'  { Write-Warning $Message }
        'ERROR' { Write-Host $ligne -ForegroundColor Red }
        'DEBUG' { Write-Debug $Message }
        default { Write-Verbose $Message }
    }
}
```

#### Autres méthodes

| Méthode | Usage |
|---|---|
| `Start-Transcript -Path .\session.log -Append` ... `Stop-Transcript` | Enregistre tout ce qui s'affiche à l'écran |
| Journal des événements Windows (Windows PowerShell 5.1) | `New-EventLog -LogName Application -Source MonScript` (une fois, administrateur) ; `Write-EventLog -LogName Application -Source MonScript -EntryType Information -EventId 1000 -Message 'Texte'` |
| Journal des événements (PowerShell 7) | `[System.Diagnostics.EventLog]::WriteEntry('MonScript', 'Texte', 'Information', 1000)` après création de la source |
| CSV de résultats | `Export-Csv -Append` pour un historique analysable |
| Rotation | Supprimer ou archiver les journaux de plus de N jours |

Bonnes pratiques de journalisation : horodatage, niveau, message précis, nom de l'utilisateur et de la machine pour les scripts partagés, aucune donnée secrète dans les journaux.

### Signature et sécurité des scripts

#### Signature

```powershell
$cert = New-SelfSignedCertificate -Type CodeSigningCert -Subject 'CN=Scripts internes (essai)' -CertStoreLocation Cert:\CurrentUser\My
Set-AuthenticodeSignature -FilePath .\Sauvegarder.ps1 -Certificate $cert
Get-AuthenticodeSignature .\Sauvegarder.ps1 | Format-List Path, Status, SignerCertificate
```

Un certificat auto-signé n'est pas approuvé par défaut : l'état sera `UnknownError` ou `NotTrusted` tant qu'il n'est pas importé dans les magasins « Éditeurs approuvés » et « Autorités racines de confiance » de la machine qui exécute le script. Cette pratique ne convient qu'à un laboratoire. En production, signer avec un certificat de signature de code d'une autorité interne ou publique, puis imposer `AllSigned` par stratégie de groupe.

États de signature : `Valid`, `NotSigned`, `HashMismatch` (le script a été modifié après signature), `UnknownError`, `NotTrusted`.

#### Gestion des secrets

| À éviter | À préférer |
|---|---|
| Mot de passe en clair dans le script | `Get-Credential`, `Read-Host -AsSecureString` |
| Mot de passe dans la ligne de commande | Fichier d'identifiants chiffré, coffre de secrets |
| `$cred.GetNetworkCredential().Password` partout | Passer l'objet `PSCredential` aux cmdlets qui l'acceptent (`-Credential`) |

```powershell
$cred = Get-Credential
$cred | Export-Clixml -Path "$env:USERPROFILE\cred.xml"        # chiffré par DPAPI : lisible seulement par le même utilisateur sur la même machine
$cred = Import-Clixml -Path "$env:USERPROFILE\cred.xml"
Invoke-Command -ComputerName SRV01 -Credential $cred -ScriptBlock { hostname }
```

Pour des secrets partagés ou multi-machines : modules `Microsoft.PowerShell.SecretManagement` et `Microsoft.PowerShell.SecretStore`, ou un coffre d'entreprise (Azure Key Vault, etc.).

#### Règles de sécurité pour les scripts

1. Ne jamais exécuter un script dont on n'a pas lu le contenu ; vérifier la provenance et, si possible, la signature.
2. Éviter `Invoke-Expression` (`iex`) sur des chaînes issues d'une entrée externe : risque d'injection de commandes. Construire les appels avec des paramètres (`& $commande @arguments`).
3. Valider toutes les entrées (`ValidateSet`, `ValidatePattern`, `ValidateScript`).
4. Utiliser `-LiteralPath` pour éviter l'interprétation de jokers dans les chemins.
5. Appliquer le moindre privilège : élever uniquement si nécessaire (`#Requires -RunAsAdministrator` à bon escient).
6. Protéger l'écriture sur les dossiers de scripts exécutés par des comptes privilégiés (tâches planifiées en SYSTEM).
7. Activer la journalisation des blocs de script (`Event ID 4104`) et de la transcription par stratégie dans les environnements gérés.
8. Savoir que la stratégie d'exécution n'est pas une frontière de sécurité (voir la section [Introduction complète à PowerShell](#introduction-complète-à-powershell)) ; le mode de langage restreint (Constrained Language Mode) et AMSI sont des mécanismes complémentaires.
9. Analyser le code avec PSScriptAnalyzer.

```powershell
Install-Module PSScriptAnalyzer -Scope CurrentUser
Invoke-ScriptAnalyzer -Path .\Sauvegarder.ps1
Invoke-ScriptAnalyzer -Path .\Sauvegarder.ps1 -Severity Warning, Error
```

### Modules

#### Pourquoi des modules ?

Un module regroupe des fonctions, des variables et des ressources dans une unité versionnée, installable et chargée à la demande, avec un espace de noms propre.

#### Types de modules

| Type | Description |
|---|---|
| Module de script | Fichier `.psm1` (PowerShell) : le plus courant |
| Module manifeste | Fichier `.psd1` décrivant le module (version, auteur, fonctions exportées, dépendances) |
| Module binaire | DLL .NET (cmdlets écrites en C#) |
| Module dynamique | Créé en mémoire (`New-Module`) |

#### Structure recommandée

```
OutilsAdmin\
    OutilsAdmin.psd1          # manifeste
    OutilsAdmin.psm1          # chargeur du module
    Public\
        Get-TailleDossier.ps1
        Test-PortOuvert.ps1
    Private\
        Write-ModuleLog.ps1
    Tests\
        Get-TailleDossier.Tests.ps1
```

#### Le fichier `OutilsAdmin.psm1`

```powershell
$publiques = @(Get-ChildItem -Path (Join-Path $PSScriptRoot 'Public') -Filter *.ps1 -ErrorAction SilentlyContinue)
$privees   = @(Get-ChildItem -Path (Join-Path $PSScriptRoot 'Private') -Filter *.ps1 -ErrorAction SilentlyContinue)

foreach ($fichier in $publiques + $privees) {
    . $fichier.FullName
}

Export-ModuleMember -Function $publiques.BaseName
```

Seules les fonctions publiques sont exportées ; les fonctions privées restent invisibles de l'utilisateur du module.

#### Créer le manifeste

```powershell
New-ModuleManifest -Path .\OutilsAdmin\OutilsAdmin.psd1 `
    -RootModule 'OutilsAdmin.psm1' `
    -ModuleVersion '1.0.0' `
    -Author 'Votre nom' `
    -Description 'Outils d''administration du cours' `
    -PowerShellVersion '5.1' `
    -FunctionsToExport @('Get-TailleDossier', 'Test-PortOuvert') `
    -CmdletsToExport @() -VariablesToExport @() -AliasesToExport @()

Test-ModuleManifest .\OutilsAdmin\OutilsAdmin.psd1
```

Clés importantes d'un manifeste : `RootModule`, `ModuleVersion` (versionnement sémantique : majeur.mineur.correctif), `GUID`, `Author`, `Description`, `PowerShellVersion`, `RequiredModules`, `FunctionsToExport` (liste explicite, plus rapide qu'un joker), `CmdletsToExport`, `AliasesToExport`, `PrivateData` (étiquettes, licence, notes de version pour la galerie).

#### Installer et utiliser le module

Les modules sont recherchés dans les dossiers de `$env:PSModulePath` :

```powershell
$env:PSModulePath -split ';'
```

Emplacements usuels (le dossier Documents peut être redirigé vers OneDrive) :

| Version | Dossier utilisateur |
|---|---|
| Windows PowerShell 5.1 | `$HOME\Documents\WindowsPowerShell\Modules\<Nom>\<Version>\` |
| PowerShell 7 | `$HOME\Documents\PowerShell\Modules\<Nom>\<Version>\` |
| Tous les utilisateurs | `$env:ProgramFiles\WindowsPowerShell\Modules` (5.1) ou `$env:ProgramFiles\PowerShell\Modules` (7) |

```powershell
$cible = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'WindowsPowerShell\Modules\OutilsAdmin\1.0.0'
New-Item -ItemType Directory -Path $cible -Force | Out-Null
Copy-Item .\OutilsAdmin\* $cible -Recurse -Force

Import-Module OutilsAdmin -Force
Get-Module OutilsAdmin
Get-Command -Module OutilsAdmin
Get-Help Get-TailleDossier -Examples
Remove-Module OutilsAdmin
```

Pendant le développement : `Import-Module .\OutilsAdmin\OutilsAdmin.psd1 -Force` recharge le module après modification.

#### Variables et état propres au module

Les variables définies dans un module sont locales à ce module sauf si elles sont exportées. Pour partager un état entre fonctions du module : `$script:Configuration = @{ ... }`.

#### Publier

Depuis la PowerShell Gallery : `Publish-Module -Path .\OutilsAdmin -NuGetApiKey <clé>`. En entreprise, un dépôt interne (`Register-PSRepository` ou `Register-PSResourceRepository`) évite de publier publiquement. La clé d'API est un secret : ne la mettez ni dans un script ni dans un historique.

### Tests avec Pester

Pester est le cadre de tests de PowerShell. Windows PowerShell 5.1 est livré avec Pester 3 ; installer la version 5 :

```powershell
Install-Module Pester -MinimumVersion 5.0 -Force -SkipPublisherCheck -Scope CurrentUser
Get-Module Pester -ListAvailable | Select-Object Name, Version
```

#### Exemple de test

Fichier `Tests\Get-TailleDossier.Tests.ps1` :

```powershell
BeforeAll {
    . "$PSScriptRoot\..\Public\Get-TailleDossier.ps1"
}

Describe 'Get-TailleDossier' {
    It 'renvoie 0 pour un dossier vide' {
        $dossier = New-Item -ItemType Directory -Path (Join-Path $TestDrive 'vide')
        (Get-TailleDossier -Chemin $dossier.FullName).Taille_Mo | Should -Be 0
    }

    It 'compte la taille des fichiers' {
        $dossier = New-Item -ItemType Directory -Path (Join-Path $TestDrive 'donnees')
        $fichier = Join-Path $dossier 'a.bin'
        [System.IO.File]::WriteAllBytes($fichier, (New-Object byte[] 1048576))
        (Get-TailleDossier -Chemin $dossier.FullName).Taille_Mo | Should -BeGreaterOrEqual 1
    }

    It 'avertit pour un dossier introuvable' {
        { Get-TailleDossier -Chemin (Join-Path $TestDrive 'absent') -WarningAction Stop } | Should -Throw
    }
}
```

Exécution :

```powershell
Invoke-Pester -Path .\Tests -Output Detailed
```

#### Assertions fréquentes

| Assertion | Test |
|---|---|
| `Should -Be <valeur>` | Égalité |
| `Should -BeExactly` | Égalité sensible à la casse |
| `Should -BeGreaterThan`, `-BeLessThan`, `-BeGreaterOrEqual` | Comparaisons |
| `Should -BeNullOrEmpty`, `-Not -BeNullOrEmpty` | Vide ou non |
| `Should -Contain <élément>` | Une collection contient |
| `Should -Match <regex>` | Expression régulière |
| `Should -Throw` | Le bloc lève une exception |
| `Should -Exist` | Un chemin existe |
| `Should -HaveCount <n>` | Nombre d'éléments |
| `Should -BeOfType <type>` | Type |

Pester propose aussi des simulacres (`Mock`) pour remplacer une commande dans un test (par exemple simuler `Get-Service` sans toucher au système) et les blocs `BeforeEach`, `AfterEach`, `AfterAll`.

### Pièges fréquents du chapitre

- Compter sur `try/catch` pour des erreurs non fatales sans `-ErrorAction Stop`.
- Écrire un `catch` vide.
- Oublier `exit` avec un code significatif dans un script lancé par le planificateur.
- Enregistrer les scripts dans un encodage que PowerShell 5.1 lit mal (UTF-8 sans BOM avec accents).
- Utiliser `$ErrorActionPreference = 'Stop'` sans en mesurer les effets.
- Mettre des secrets en clair dans les scripts, les journaux ou l'historique.
- Charger un module sans `-Force` après une modification et croire que le bug persiste.
- Exporter toutes les fonctions d'un module (`FunctionsToExport = '*'`) sans contrôle.

## PowerShell : fichiers et formats de données

### Objectifs d'apprentissage

- Lire et écrire des données structurées : CSV, JSON, XML, HTML.
- Choisir le bon format selon l'usage.
- Appeler des services web avec `Invoke-RestMethod` et `Invoke-WebRequest`.
- Traiter de gros fichiers sans saturer la mémoire.
- Joindre, transformer et convertir des jeux de données.

### Choisir un format

| Format | Forces | Limites | Cmdlets |
|---|---|---|---|
| Texte brut | Simple, universel | Pas de structure | `Get-Content`, `Set-Content`, `Out-File` |
| CSV | Tableaux, lisible par Excel | Pas de hiérarchie, tout en texte | `Import-Csv`, `Export-Csv`, `ConvertTo-Csv`, `ConvertFrom-Csv` |
| JSON | Hiérarchique, standard des API et des configurations | Pas de commentaires, pas de dates natives | `ConvertTo-Json`, `ConvertFrom-Json` |
| XML | Hiérarchique, schémas, XPath | Verbeux | `[xml]`, `Select-Xml`, `Export-Clixml` |
| CLIXML | Sérialisation fidèle d'objets PowerShell | Spécifique à PowerShell | `Export-Clixml`, `Import-Clixml` |
| HTML | Rapports lisibles | Pas pour échanger des données | `ConvertTo-Html` |
| `.psd1` | Données et configurations PowerShell | PowerShell uniquement | `Import-PowerShellDataFile` |
| Excel | Usage bureautique | Pas natif en PowerShell | Module `ImportExcel` (externe) ou export CSV |

### CSV

#### `Export-Csv`

```powershell
Get-Process | Select-Object Name, Id, CPU, WorkingSet64 | Export-Csv -Path .\processus.csv -NoTypeInformation -Encoding UTF8
Get-Service | Export-Csv .\services.csv -NoTypeInformation -Delimiter ';' -Encoding UTF8
Get-Date | Select-Object @{ N = 'Date'; E = { $_.ToString('yyyy-MM-dd') } } | Export-Csv .\dates.csv -NoTypeInformation -Append
```

| Paramètre | Effet |
|---|---|
| `-NoTypeInformation` | Supprime la ligne `#TYPE ...` (nécessaire en 5.1 ; par défaut en 7) |
| `-Delimiter ';'` | Séparateur (`;` pour Excel en configuration française) |
| `-UseCulture` | Utilise le séparateur de liste des paramètres régionaux |
| `-Encoding` | Encodage (voir la section [PowerShell : navigation et gestion de fichiers](#powershell--navigation-et-gestion-de-fichiers)) |
| `-Append` | Ajoute des lignes (les colonnes doivent correspondre) |
| `-Force` | Écrase |

Excel (français) attend généralement le point-virgule et lit mieux l'UTF-8 avec BOM : `-Delimiter ';' -Encoding UTF8` en Windows PowerShell 5.1 ; `-Encoding utf8BOM` en PowerShell 7.

#### `Import-Csv`

```powershell
$donnees = Import-Csv -Path .\personnes.csv -Delimiter ';' -Encoding UTF8
$donnees | Format-Table
$donnees[0].Nom
$donnees | Where-Object { [int]$_.Age -gt 30 }
$sans_entete = Import-Csv .\brut.csv -Header 'Nom', 'Age', 'Ville'
```

**Toutes les valeurs importées sont des chaînes.** Convertir avant de trier ou de comparer :

```powershell
$donnees | Sort-Object { [int]$_.Age }
$donnees | ForEach-Object { $_.Age = [int]$_.Age; $_ }
$donnees | Measure-Object { [int]$_.Age } -Average    # propriété calculée avec Measure-Object : utiliser plutôt une conversion préalable
```

Pour un résultat plus sûr :

```powershell
$typees = $donnees | Select-Object Nom, @{ N = 'Age'; E = { [int]$_.Age } }, Ville
($typees | Measure-Object Age -Average).Average
```

#### `ConvertTo-Csv` et `ConvertFrom-Csv`

```powershell
Get-Process | Select-Object -First 3 Name, Id | ConvertTo-Csv -NoTypeInformation
@'
Nom;Age
Alice;34
Bob;28
'@ | ConvertFrom-Csv -Delimiter ';'
```

#### Pièges

- Les valeurs contenant le séparateur doivent être entre guillemets : l'export le gère, mais un CSV écrit à la main peut échouer.
- Une colonne de dates est importée en chaîne : `[datetime]::ParseExact($valeur, 'dd/MM/yyyy', $null)`.
- Les propriétés de type tableau ou objet sont exportées sous forme de texte (`System.Object[]`) : les aplatir avant (`-join ', '`).
- Les fichiers avec en-têtes en double ou vides provoquent des erreurs : utiliser `-Header`.
- Les séparateurs décimaux (virgule en français) rendent `[double]'3,14'` dépendant de la culture : utiliser `[double]::Parse('3,14', [Globalization.CultureInfo]'fr-FR')`.

### JSON

#### `ConvertTo-Json`

```powershell
$config = [ordered]@{
    Nom      = 'Sauvegarde'
    Actif    = $true
    Dossiers = @('C:\Donnees', 'D:\Photos')
    Options  = @{ Compression = 'Optimal'; Jours = 30 }
}
$config | ConvertTo-Json -Depth 5
$config | ConvertTo-Json -Depth 5 -Compress
$config | ConvertTo-Json -Depth 5 | Set-Content .\config.json -Encoding UTF8
```

**`-Depth`** : la profondeur par défaut est 2 ; au-delà, les objets sont convertis en chaînes (« System.Collections.Hashtable »), parfois avec un avertissement. Toujours indiquer `-Depth` pour des structures imbriquées.

Pièges de sérialisation :

```powershell
@('a') | ConvertTo-Json                  # PowerShell 5.1 : "a" (le tableau d'un élément devient une valeur)
ConvertTo-Json -InputObject @('a')       # ["a"] : conserve le tableau
Get-Date | ConvertTo-Json                # 5.1 : "\/Date(...)\/" ; 7 : chaîne ISO 8601
```

#### `ConvertFrom-Json`

```powershell
$config = Get-Content .\config.json -Raw | ConvertFrom-Json
$config.Nom
$config.Dossiers
$config.Options.Jours
$config.Dossiers | ForEach-Object { Test-Path $_ }
$tableHachage = Get-Content .\config.json -Raw | ConvertFrom-Json -AsHashtable      # PowerShell 6 et suivants
```

Modifier et enregistrer :

```powershell
$config.Options.Jours = 60
$config | ConvertTo-Json -Depth 5 | Set-Content .\config.json -Encoding UTF8
```

Ajouter une propriété à un objet issu de JSON : `$config | Add-Member -NotePropertyName Version -NotePropertyValue '1.0'`.

Lire un JSON volumineux : `Get-Content -Raw` charge tout ; pour des gros fichiers, envisager une lecture par flux ou un outil dédié.

#### Avec les applications

```powershell
Get-Content "$env:APPDATA\Code\User\settings.json" -Raw | ConvertFrom-Json
Get-Content $env:ProgramData\Docker\config\daemon.json -Raw -ErrorAction SilentlyContinue | ConvertFrom-Json
```

Beaucoup de fichiers de configuration d'outils (par exemple de VS Code) acceptent des commentaires que le JSON strict n'autorise pas : `ConvertFrom-Json` en 5.1 échoue alors ; PowerShell 7 les tolère.

### XML

#### Lire

```powershell
@'
<?xml version="1.0" encoding="UTF-8"?>
<catalogue>
  <livre id="1"><titre>PowerShell</titre><prix>25.5</prix></livre>
  <livre id="2"><titre>Windows</titre><prix>18</prix></livre>
</catalogue>
'@ | Set-Content .\catalogue.xml -Encoding UTF8

[xml]$xml = Get-Content .\catalogue.xml -Raw
$xml.catalogue.livre
$xml.catalogue.livre[0].titre
$xml.catalogue.livre | Where-Object { [double]$_.prix -gt 20 } | Select-Object id, titre
$xml.catalogue.livre | ForEach-Object { '{0} : {1}' -f $_.id, $_.titre }
```

Les éléments deviennent des propriétés ; les attributs sont des propriétés également (`$livre.id`).

#### XPath

```powershell
$xml.SelectNodes('//livre[@id="2"]/titre').InnerText
Select-Xml -Path .\catalogue.xml -XPath '//livre/titre' | ForEach-Object { $_.Node.InnerText }
$xml.SelectSingleNode('//livre[prix>20]').titre
```

#### Écrire

```powershell
$doc = New-Object System.Xml.XmlDocument
$decl = $doc.CreateXmlDeclaration('1.0', 'UTF-8', $null)
[void]$doc.AppendChild($decl)
$racine = $doc.CreateElement('catalogue')
[void]$doc.AppendChild($racine)

$livre = $doc.CreateElement('livre')
$livre.SetAttribute('id', '3')
$titre = $doc.CreateElement('titre')
$titre.InnerText = 'Réseaux'
[void]$livre.AppendChild($titre)
[void]$racine.AppendChild($livre)

$doc.Save("$PWD\nouveau.xml")        # chemin complet : .NET n'utilise pas le dossier courant de PowerShell
```

Modifier un document existant :

```powershell
$xml.catalogue.livre[0].prix = '27'
$xml.Save((Join-Path $PWD 'catalogue.xml'))
```

#### CLIXML : sérialiser des objets PowerShell

```powershell
Get-Service | Export-Clixml -Path .\services.xml
$anciens = Import-Clixml -Path .\services.xml
$anciens | Select-Object -First 3 Name, Status
```

`Export-Clixml` conserve les types et les propriétés ; les valeurs `SecureString` et les identifiants sont chiffrés par DPAPI (liés à l'utilisateur et à la machine).

### HTML

`ConvertTo-Html` génère une table ou une page complète à partir d'objets.

```powershell
$css = @'
<style>
body { font-family: Segoe UI, Arial, sans-serif; margin: 2em; }
table { border-collapse: collapse; }
th, td { border: 1px solid #999; padding: 4px 10px; text-align: left; }
th { background: #eee; }
tr:nth-child(even) { background: #f7f7f7; }
</style>
'@

Get-Service | Where-Object Status -eq 'Running' | Select-Object -First 20 Name, DisplayName, Status |
    ConvertTo-Html -Title 'Services' -Head $css -PreContent "<h1>Services en cours</h1><p>Généré le $(Get-Date -Format 'dd/MM/yyyy HH:mm')</p>" |
    Out-File .\services.html -Encoding utf8

Start-Process .\services.html
```

| Paramètre | Effet |
|---|---|
| `-Property` | Propriétés à inclure |
| `-Title` | Titre de la page |
| `-Head` | Contenu de la balise `<head>` (styles) |
| `-PreContent`, `-PostContent` | HTML avant et après la table |
| `-Fragment` | Génère seulement la table (sans page) |
| `-As List` | Une table par objet (`List`) au lieu d'un tableau (`Table`) |

Pour échapper le contenu non fiable (noms de fichiers, messages), utiliser `[System.Net.WebUtility]::HtmlEncode($texte)` : `ConvertTo-Html` n'encode pas les valeurs qu'elle reçoit de façon sûre pour tous les cas.

### Autres formats et données PowerShell

#### Fichiers `.psd1` (données PowerShell)

```powershell
@'
@{
    Serveur = 'SRV01'
    Port    = 8443
    Dossiers = @('C:\Donnees', 'D:\Photos')
}
'@ | Set-Content .\config.psd1
$conf = Import-PowerShellDataFile .\config.psd1
$conf.Serveur
```

Ce format est sûr : seules des données littérales sont autorisées (pas de code exécutable).

#### Fichiers INI

```powershell
$ini = @{}
$section = ''
switch -Regex -File .\config.ini {
    '^\[(.+)\]$'       { $section = $Matches[1]; $ini[$section] = @{} }
    '^\s*([^#;].*?)\s*=\s*(.*)$' { $ini[$section][$Matches[1]] = $Matches[2] }
}
$ini['Reseau']['Port']
```

#### Base64 et octets

```powershell
$octets = [System.Text.Encoding]::UTF8.GetBytes('Bonjour é')
$b64 = [Convert]::ToBase64String($octets)
[System.Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($b64))
[IO.File]::WriteAllBytes("$PWD\copie.bin", [IO.File]::ReadAllBytes("$PWD\original.bin"))
```

#### Excel

PowerShell ne lit pas les classeurs Excel de façon native. Options :

| Méthode | Remarque |
|---|---|
| Exporter en CSV | La plus simple et la plus portable |
| Module `ImportExcel` (externe, PowerShell Gallery) | `Import-Excel`, `Export-Excel`, sans Excel installé ; à installer (`Install-Module ImportExcel -Scope CurrentUser`) |
| COM (`New-Object -ComObject Excel.Application`) | Exige Excel installé ; lent et fragile pour l'automatisation |

### Services web : `Invoke-RestMethod` et `Invoke-WebRequest`

#### Différences

| Cmdlet | Retour | Usage |
|---|---|---|
| `Invoke-RestMethod` | Objets déjà désérialisés (JSON, XML) | API REST |
| `Invoke-WebRequest` | Objet réponse (`StatusCode`, `Headers`, `Content`) | Pages web, téléchargements, contrôle fin |

#### Requêtes

```powershell
$version = Invoke-RestMethod -Uri 'https://api.github.com/repos/PowerShell/PowerShell/releases/latest'
$version.tag_name
$version.published_at

$reponse = Invoke-WebRequest -Uri 'https://exemple.org' -UseBasicParsing
$reponse.StatusCode
$reponse.Headers['Content-Type']
$reponse.Content.Length
```

`-UseBasicParsing` évite l'utilisation du moteur d'Internet Explorer dans Windows PowerShell 5.1 (c'est le comportement par défaut en PowerShell 7).

#### Méthodes, en-têtes et corps

```powershell
$entetes = @{ Accept = 'application/json'; Authorization = "Bearer $jeton" }
Invoke-RestMethod -Uri 'https://api.exemple.org/v1/utilisateurs' -Headers $entetes

$corps = @{ nom = 'Alice'; email = 'alice@exemple.org' } | ConvertTo-Json
Invoke-RestMethod -Uri 'https://api.exemple.org/v1/utilisateurs' -Method Post -Body $corps -ContentType 'application/json' -Headers $entetes

Invoke-RestMethod -Uri 'https://api.exemple.org/v1/utilisateurs/42' -Method Delete -Headers $entetes
Invoke-RestMethod -Uri 'https://api.exemple.org/v1/recherche' -Body @{ q = 'powershell'; page = 1 }     # paramètres d'URL en méthode GET
```

#### Télécharger un fichier

```powershell
Invoke-WebRequest -Uri 'https://exemple.org/fichier.zip' -OutFile .\fichier.zip
$ProgressPreference = 'SilentlyContinue'      # accélère nettement les téléchargements en 5.1
Start-BitsTransfer -Source 'https://exemple.org/gros.iso' -Destination .\gros.iso      # reprise possible, Windows
(Get-FileHash .\fichier.zip -Algorithm SHA256).Hash
```

#### Gérer les erreurs et les limites

```powershell
try {
    $r = Invoke-RestMethod -Uri 'https://api.exemple.org/v1/etat' -TimeoutSec 15 -ErrorAction Stop
}
catch {
    $statut = $null
    if ($_.Exception.Response) { $statut = [int]$_.Exception.Response.StatusCode }
    Write-Warning "Échec de l'appel (statut $statut) : $($_.Exception.Message)"
}
```

Codes de statut usuels : 200 succès, 201 créé, 204 sans contenu, 400 requête invalide, 401 non authentifié, 403 interdit, 404 introuvable, 429 trop de requêtes (respecter l'en-tête `Retry-After`), 500 et 503 erreurs serveur.

Pagination :

```powershell
$page = 1
$tout = do {
    $lot = Invoke-RestMethod -Uri "https://api.exemple.org/v1/elements?page=$page&taille=100" -Headers $entetes
    $lot
    $page++
} while (@($lot).Count -eq 100)
```

#### Sécurité et compatibilité

1. Ne placez jamais un jeton ou un mot de passe en clair dans un script : utiliser un coffre, `Get-Credential`, ou une variable d'environnement.
2. Dans PowerShell 7, `-Authentication Bearer -Token $jetonSecurise` accepte un `SecureString`.
3. Windows PowerShell 5.1 peut négocier un protocole TLS ancien : forcer TLS 1.2 si nécessaire : `[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12`.
4. Ne jamais désactiver la validation des certificats en production (`-SkipCertificateCheck` existe en PowerShell 7 pour des tests).
5. Respecter les conditions d'utilisation et les quotas des API.

### Gros fichiers

`Get-Content` sans précaution charge le fichier entier en mémoire, ce qui est lent pour des fichiers de plusieurs centaines de mégaoctets.

| Besoin | Technique |
|---|---|
| Lire par blocs | `Get-Content .\gros.log -ReadCount 5000` |
| Lire ligne par ligne (économe) | `[System.IO.File]::ReadLines($chemin)` |
| Filtrer rapidement | `Select-String` ou `switch -Regex -File` |
| Les dernières lignes | `Get-Content .\gros.log -Tail 100` |
| Lecture contrôlée | `[System.IO.StreamReader]` |
| Écriture en flux | `[System.IO.StreamWriter]` |
| CSV volumineux | Lire en flux (`StreamReader` avec `ConvertFrom-Csv` par lots) ou utiliser une base de données |

```powershell
$chemin = (Resolve-Path .\gros.log).Path       # chemin absolu : .NET ignore le dossier courant de PowerShell

# Lecture économe avec filtrage
foreach ($ligne in [System.IO.File]::ReadLines($chemin)) {
    if ($ligne -match 'ERROR') { $ligne }
}

# StreamReader / StreamWriter avec libération des ressources
$lecteur = [System.IO.StreamReader]::new($chemin)
$ecrivain = [System.IO.StreamWriter]::new((Join-Path $PWD 'erreurs.log'))
try {
    while ($null -ne ($ligne = $lecteur.ReadLine())) {
        if ($ligne -like '*ERROR*') { $ecrivain.WriteLine($ligne) }
    }
}
finally {
    $lecteur.Dispose()
    $ecrivain.Dispose()
}

# Traitement par lots
Get-Content .\gros.log -ReadCount 10000 | ForEach-Object {
    $_ | Where-Object { $_ -match 'TIMEOUT' }
}

# Découper un fichier : 100000 lignes par morceau
$i = 0
Get-Content .\gros.log -ReadCount 100000 | ForEach-Object {
    $i++
    $_ | Set-Content ('.\morceau_{0:000}.log' -f $i)
}
```

Mesurer :

```powershell
Measure-Command { Get-Content .\gros.log | Where-Object { $_ -match 'ERROR' } }
Measure-Command { Select-String -Path .\gros.log -Pattern 'ERROR' }
Measure-Command { [System.IO.File]::ReadLines((Resolve-Path .\gros.log).Path) | Where-Object { $_ -match 'ERROR' } }
```

### Joindre et transformer des données

PowerShell n'a pas de cmdlet de jointure native (le module `Join-Object` est externe) : on utilise une table de hachage comme index.

```powershell
$employes = Import-Csv .\employes.csv -Delimiter ';'      # colonnes : Id;Nom;ServiceId
$services = Import-Csv .\services.csv -Delimiter ';'      # colonnes : ServiceId;Service

$parService = @{}
$services | ForEach-Object { $parService[$_.ServiceId] = $_.Service }

$employes | Select-Object Id, Nom,
    @{ N = 'Service'; E = { $parService[$_.ServiceId] } } |
    Export-Csv .\employes_enrichis.csv -Delimiter ';' -NoTypeInformation -Encoding UTF8
```

Autres transformations :

```powershell
# Dédoublonner
Import-Csv .\liste.csv | Sort-Object Email -Unique

# Pivot : nombre d'employés par service
$employes | Group-Object ServiceId | Select-Object Name, Count

# Aplatir une structure JSON
$json = Get-Content .\commandes.json -Raw | ConvertFrom-Json
$json.commandes | ForEach-Object {
    $commande = $_
    foreach ($ligne in $commande.lignes) {
        [pscustomobject]@{ Commande = $commande.id; Produit = $ligne.produit; Quantite = $ligne.quantite }
    }
} | Export-Csv .\lignes.csv -NoTypeInformation -Encoding UTF8
```

#### Convertir entre formats

| De | Vers | Méthode |
|---|---|---|
| CSV | JSON | `Import-Csv .\a.csv \| ConvertTo-Json -Depth 3` |
| JSON | CSV | `(Get-Content .\a.json -Raw \| ConvertFrom-Json) \| Export-Csv .\a.csv -NoTypeInformation` (aplatir d'abord les objets imbriqués) |
| XML | objets | `[xml]` puis propriétés |
| Objets | HTML | `ConvertTo-Html` |
| Objets | XML (CLIXML) | `Export-Clixml` |
| Objets | XML libre | Construire avec `System.Xml.XmlDocument` ou `ConvertTo-Xml` |

### Pièges fréquents du chapitre

- Oublier que `Import-Csv` renvoie des chaînes.
- Oublier `-Depth` avec `ConvertTo-Json`.
- Utiliser `-Delimiter ','` pour un CSV destiné à un Excel français.
- Écrire un fichier avec `Out-File` ou `>` en 5.1 et le lire dans un autre outil sans vérifier l'encodage.
- Utiliser un chemin relatif avec une méthode .NET (`Save`, `ReadAllText`) : le dossier courant de .NET n'est pas celui de PowerShell.
- Charger un fichier de plusieurs gigaoctets avec `Get-Content` sans `-ReadCount`.
- Passer un jeton d'API en clair dans un script.
- Désactiver la validation TLS pour « faire marcher » un appel.
