# SemaNexus Ossie Converter

Offline conversion between SemaNexus model YAML and Apache Ossie semantic
model YAML. No SemaNexus service, database, or network connection is required
to perform a conversion.

```bash
pip install 'semanexus-ossie-converter @ git+https://github.com/CalmBuilder/semanexus-ossie-converter.git@v0.1.5'
```

```python
from semanexus_ossie_converter import (
    convert_ossie_to_semanexus,
    convert_semanexus_to_ossie,
)

ossie_yaml = convert_semanexus_to_ossie(semanexus_yaml)
semanexus_yaml = convert_ossie_to_semanexus(ossie_yaml)
```

The `semanexus-ossie import` command converts SemaNexus YAML to Ossie;
`semanexus-ossie export` converts Ossie YAML to SemaNexus. Run either command
with `--help` for the available input, output, and ontology options.

The converter imports Ossie 0.2 and 0.3 models and exports Ossie 0.3 models.
It maps datasets, fields, metrics, relationships, and SQL. It uses the
`SEMANEXUS` Ossie extension to retain SemaNexus-specific information.
Column attributes with the same display name are given distinct Ossie field
names, and their original names and identifiers are restored on re-import.
An Ossie dataset represents one physical table. For a term with several tables,
the portable view exposes the table with the most mapped attributes and a
warning is emitted; the full SemaNexus model is retained in the extension.
Unchanged files restore the full model. If an Ossie file containing such a term
is edited, import rejects it to prevent a silent loss of data. Removing the
SemaNexus extension explicitly imports only the visible portable view.
Other Ossie tools may ignore or discard custom extensions.

Relationship cardinality is respected: a one-to-many relationship is imported
from its referencing side, and one-to-one links are exported when both sides
are keys. Unsupported cardinalities are rejected. A pair of tables keeps at
most one generated join; additional relationships remain as foreign keys.

Not every Ossie feature is expressible in SemaNexus. Unsupported or ambiguous
input is rejected where the converter can detect it. Keep the original model
and review a conversion before replacing a live catalog.

## Tests

```bash
uv sync
uv run pytest
```

For official schema and validator checks, set `OSSIE_SPEC_ROOT` to a checkout of
Apache Ossie and install the development dependencies above. Without that
checkout, only those checks are skipped.

## License

Apache-2.0. This project includes modified Apache Software Foundation code;
see [LICENSE](LICENSE) and [NOTICE](NOTICE).
