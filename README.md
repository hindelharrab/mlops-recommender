# MLOps Recommender

Système de recommandation de films basé sur le dataset MovieLens 1M. Ce projet met en place une structure MLOps : pipeline de données, entraînement d'un premier modèle (baseline), suivi des expériences avec MLflow et versionnement avec Git.

## Structure du projet

- `src/` : code du projet (data, features, models, serving, monitoring)
- `data/` : données (raw, processed, features), non versionnées dans Git
- `models/` : modèles entraînés et métriques
- `tests/` : tests unitaires et d'intégration
- `configs/` : fichier de configuration (`config.yaml`)
- `notebooks/` : analyse exploratoire
- `.github/workflows/` : automatisation GitHub Actions

## Installation

1. Cloner le dépôt :

```bash
git clone https://github.com/hindelharrab/mlops-recommender.git
cd mlops-recommender
```

2. Créer et activer l'environnement virtuel (Windows, Git Bash) :

```bash
python -m venv venv
source venv/Scripts/activate
```

3. Installer les dépendances :

```bash
pip install -r requirements.txt
```

## Utilisation

1. Télécharger MovieLens 1M et le décompresser dans `data/raw/` :

```bash
curl -L -o ml-1m.zip https://files.grouplens.org/datasets/movielens/ml-1m.zip
python -m zipfile -e ml-1m.zip data/raw/
```

2. Nettoyer les données :

```bash
python src/data/load_data.py
```

3. Entraîner le modèle baseline (moyenne par film) :

```bash
python src/models/train.py
```

4. Consulter les expériences dans MLflow :

```bash
mlflow ui
```

Puis ouvrir http://127.0.0.1:5000.

## Résultat

Le modèle baseline obtient une RMSE d'environ 0.1965 sur le jeu de test (notes normalisées entre 0 et 1).
