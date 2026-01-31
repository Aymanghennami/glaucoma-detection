# 📝 GUIDE DES COMMANDES GIT POUR LE PREMIER COMMIT

## 🚀 Méthode Rapide (Script Automatisé)

```bash
# Rendre le script exécutable
chmod +x init_git.sh

# Exécuter le script
./init_git.sh
```

---

## ⚙️ Méthode Manuelle (Étape par Étape)

### 1️⃣ Initialiser le dépôt Git

```bash
cd glaucoma-detection
git init
```

**Résultat attendu:**
```
Initialized empty Git repository in /path/to/glaucoma-detection/.git/
```

---

### 2️⃣ Configurer votre identité Git (si ce n'est pas déjà fait)

```bash
git config --global user.name "Votre Nom"
git config --global user.email "votre.email@example.com"
```

---

### 3️⃣ Vérifier les fichiers à committer

```bash
git status
```

**Vous devriez voir:**
- README.md
- requirements.txt
- .gitignore
- main.py
- preprocessing/
- models/
- training/
- evaluation/
- utils/
- etc.

---

### 4️⃣ Ajouter tous les fichiers au staging

```bash
git add .
```

Ou pour ajouter des fichiers spécifiques:
```bash
git add README.md
git add requirements.txt
git add .gitignore
git add main.py
git add preprocessing/
git add models/
git add training/
git add evaluation/
git add utils/
```

---

### 5️⃣ Vérifier ce qui sera commité

```bash
git status
```

**Vous devriez voir en vert:**
```
Changes to be committed:
  new file:   README.md
  new file:   requirements.txt
  new file:   .gitignore
  new file:   main.py
  ...
```

---

### 6️⃣ Créer le premier commit

```bash
git commit -m "Initial commit: Structure de base du projet

- Structure de dossiers complète
- Modules: preprocessing, models, training, evaluation, utils
- Configuration et README
- Scripts d'entraînement de base (Fundus, OCT, Fusion)
- Métriques d'évaluation (Accuracy, Sensitivity, Specificity, AUC-ROC)
- Gitignore configuré"
```

**Résultat attendu:**
```
[main (root-commit) abc1234] Initial commit: Structure de base du projet
 XX files changed, XXX insertions(+)
 create mode 100644 README.md
 create mode 100644 requirements.txt
 ...
```

---

## 🌐 Pousser sur GitHub

### 1️⃣ Créer un repository sur GitHub

1. Allez sur https://github.com/new
2. Nom du repository: `glaucoma-detection`
3. Description: "Deep Learning-based Glaucoma Detection using OCT and Fundus Images"
4. Choisir: Public ou Private
5. **NE PAS** cocher "Initialize with README" (vous en avez déjà un)
6. Cliquer sur "Create repository"

---

### 2️⃣ Lier le dépôt local à GitHub

```bash
git remote add origin https://github.com/VOTRE-USERNAME/glaucoma-detection.git
```

Remplacez `VOTRE-USERNAME` par votre nom d'utilisateur GitHub.

---

### 3️⃣ Renommer la branche en 'main' (si nécessaire)

```bash
git branch -M main
```

---

### 4️⃣ Pousser le code sur GitHub

```bash
git push -u origin main
```

**Si c'est votre premier push, GitHub vous demandera de vous authentifier.**

---

### 5️⃣ Vérifier sur GitHub

Allez sur `https://github.com/VOTRE-USERNAME/glaucoma-detection` et vérifiez que tous vos fichiers sont là!

---

## 🔄 Commits Suivants

Pour les futurs changements:

```bash
# 1. Vérifier les changements
git status

# 2. Ajouter les fichiers modifiés
git add .
# ou
git add nom_du_fichier.py

# 3. Commit avec un message descriptif
git commit -m "Ajout du prétraitement CLAHE pour Fundus"

# 4. Pousser sur GitHub
git push
```

---

## 📋 Messages de Commit Recommandés

Exemples de bons messages pour les prochains commits:

```bash
git commit -m "Implémentation du prétraitement Fundus avec CLAHE"
git commit -m "Ajout du modèle CNN Fundus (ResNet50)"
git commit -m "Implémentation du DataLoader pour images pairées"
git commit -m "Ajout de l'entraînement du modèle de fusion"
git commit -m "Implémentation des métriques d'évaluation"
git commit -m "Ajout de la visualisation de la matrice de confusion"
git commit -m "Documentation: Guide d'utilisation complet"
git commit -m "Fix: Correction du bug dans le prétraitement OCT"
git commit -m "Refactor: Réorganisation du code d'évaluation"
git commit -m "Feature: Ajout du support GPU"
```

---

## 🎯 Structure des Commits (Convention)

Format recommandé:
```
<type>: <sujet>

<corps du message (optionnel)>
```

**Types:**
- `feat`: Nouvelle fonctionnalité
- `fix`: Correction de bug
- `docs`: Documentation
- `style`: Formatage, indentation
- `refactor`: Refactoring du code
- `test`: Ajout de tests
- `chore`: Tâches diverses

**Exemples:**
```bash
git commit -m "feat: Ajout du modèle de fusion OCT + Fundus"
git commit -m "fix: Correction du calcul de la sensitivity"
git commit -m "docs: Mise à jour du README avec exemples d'utilisation"
git commit -m "refactor: Simplification du code de prétraitement"
```

---

## ⚠️ Fichiers à NE PAS Commiter

Le `.gitignore` exclut déjà:
- `__pycache__/`
- `*.pyc`
- `data/` (images)
- `*.pth` (modèles entraînés)
- `.vscode/`, `.idea/` (config IDE)
- `venv/`, `env/` (environnements virtuels)

**Ne commitez JAMAIS:**
- Données sensibles
- Mots de passe
- Clés API
- Gros fichiers (>100MB)

---

## 🔧 Commandes Git Utiles

```bash
# Voir l'historique des commits
git log
git log --oneline

# Voir les différences
git diff

# Annuler les modifications non commitées
git checkout -- nom_fichier.py

# Créer une nouvelle branche
git checkout -b nouvelle-branche

# Fusionner une branche
git checkout main
git merge nouvelle-branche

# Voir les branches
git branch
```

---

## 📞 Aide

Si vous rencontrez des problèmes:

1. **Erreur d'authentification GitHub:**
   - Utilisez un Personal Access Token au lieu du mot de passe
   - https://github.com/settings/tokens

2. **Conflit de merge:**
   ```bash
   git status  # Voir les fichiers en conflit
   # Éditer les fichiers pour résoudre les conflits
   git add .
   git commit
   ```

3. **Annuler le dernier commit (avant push):**
   ```bash
   git reset --soft HEAD~1
   ```

---

## ✅ Checklist Premier Commit

- [ ] `git init` exécuté
- [ ] Tous les fichiers ajoutés avec `git add .`
- [ ] Premier commit créé
- [ ] Repository GitHub créé
- [ ] Remote ajouté avec `git remote add origin`
- [ ] Code poussé avec `git push -u origin main`
- [ ] Vérification sur GitHub que tout est là

---

**Bon courage! 🚀**
