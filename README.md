# MLOps Recommender

Système de recommandation de films basé sur le dataset MovieLens 1M. Le projet met en place une chaîne MLOps : versionnement des données avec DVC, pipeline reproductible, validation de la qualité des données (Great Expectations), feature store (Feast), entraînement d'un modèle baseline et suivi des expériences avec MLflow.

## Structure du projet

- `src/` : code du projet (data, features, models, serving, monitoring)
- `data/` : données (raw, processed, features), versionnées avec DVC et non stockées dans Git
- `models/` : modèle entraîné et métriques
- `feature_repo/` : définitions du feature store Feast
- `tests/` : tests (dont `test_feast.py`)
- `configs/` : fichier de configuration (`config.yaml`)
- `ml_canvas.yaml` : ML Canvas du projet
- `dvc.yaml` / `dvc.lock` : définition et état du pipeline DVC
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

2. Exécuter le pipeline complet :

```bash
dvc repro
```

Le pipeline enchaîne quatre étapes :

| Étape | Rôle | Sorties |
|---|---|---|
| `preprocess` | nettoyage, normalisation, découpage temporel train/test | `train.csv`, `test.csv`, `metrics.json` |
| `validate` | 7 règles de qualité (Great Expectations), arrêt si moins de 80 % validées | `validation_report.json` |
| `build_features` | features utilisateur, film et interaction (Parquet) | `data/features/*.parquet`, `metrics.json` |
| `train` | modèle baseline (moyenne par film) | `models/recommender.pkl`, `metrics.json` |

3. Consulter le graphe du pipeline et les métriques :

```bash
dvc dag
dvc metrics show
```

4. Feature store Feast :

```bash
cd feature_repo
feast apply
feast materialize-incremental $(date -u +"%Y-%m-%dT%H:%M:%S")
cd ..
python tests/test_feast.py
```

5. Consulter les expériences dans MLflow :

```bash
mlflow ui
```

Puis ouvrir http://127.0.0.1:5000.

## Versionnement des données

Les données et le modèle sont versionnés avec DVC. Le remote DVC est un dossier local (`C:/dvc-remote`) : `dvc pull` ne fonctionne donc que sur la machine qui le contient.

## Résultat

Le modèle baseline obtient un RMSE d'environ 0.196 sur le jeu de test (notes normalisées entre 0 et 1, découpage temporel : 75 % train, 25 % test). La validation des données atteint 7 règles sur 7.
