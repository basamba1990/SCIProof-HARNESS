# Format des manifestes

Un manifeste déclare explicitement les critères. Les seuils doivent être définis par un responsable de domaine, avec unités et justification; ils ne sont pas déduits automatiquement par SciProof. Le prototype échoue en mode `INCONCLUSIVE` si les chemins ou valeurs sont manquants.

La démo complète de conduite laminaire est déclarée dans `manifest.json`. Types de règles actuellement implémentés dans `src/sciproof/cli.py` :

- `string_equals` et `bool_equals` pour des champs JSON;
- `numeric_close` pour une référence numérique et une tolérance relative;
- `numeric_max` pour une borne supérieure;
- `pair_relative_delta_max` pour un bilan entre deux champs;
- `file_contains` pour vérifier qu’un marqueur textuel existe dans un artefact autorisé.

Exemple minimal :

```json
{
  "manifest_schema": "sciproof-manifest-0.1",
  "case_id": "example-v1",
  "result_file": "results.json",
  "evidence_files": ["logs/solver.log"],
  "rules": [
    {"id": "solver", "type": "string_equals", "path": "solver.name", "expected": "example-solver"},
    {"id": "value", "type": "numeric_close", "path": "results.value", "expected": 2.0, "rel_tol": 0.02},
    {"id": "end-marker", "type": "file_contains", "file": "logs/solver.log", "text": "End"}
  ]
}
```

Le `path` JSON est une suite de clés séparées par des points. Les fichiers cités doivent se trouver sous le dossier de soumission; les chemins sortants sont rejetés. Le vérificateur ne prouve pas que le marqueur a été écrit par le solveur, que le bon solveur a été utilisé ou que la référence est scientifiquement adaptée. Ne mets pas de valeurs de conformité dans le manifeste sans validation humaine.
