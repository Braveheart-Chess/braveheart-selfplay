# JAWS positions request

Self-play owns the private, versioned `positions` bucket in Production.
The [Datagen](../.github/workflows/datagen.yml) and [Relabel](../.github/workflows/relabel.yml)
jobs still read [ci/positions-bucket](../ci/positions-bucket) and the `data/`
prefix from the V1 [jaws.yaml](../jaws.yaml). Leave task profiles, data
paths and the append-only [ledger](../docs/datasets.md) in place.

[project.hcl](project.hcl) is the only V2 request. The owner controls the
production grant, approval and recovery. Keep the declaration at its exact
hidden path in a config checkout. Leave local logs and evidence out.

From the repository root, run the offline test. To validate with Core
v0.24.0, set `PLATFORM_HCL` to the platform file in a separate trusted
owner checkout.

```sh
python3 .jaws/test_project.py
jaws core validate --platform "$PLATFORM_HCL" --project .jaws/project.hcl
```

For older revisions use `--project project.hcl`. A missing or invalid
request should stop validation. No job or storage change is needed.
