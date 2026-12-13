---
type: "Dataset"
title: "Cuenca Katari y Lago Menor del Titicaca - Microcuencas, Bolivia"
description: "Localiza las microcuencas que conforman la Cuenca, esta delimitación fue realizada por el método Pfasfteter. Información proporcionada por el Viceministerio de Recursos Hídricos y Riego dato a fecha noviembre 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CKyLMT_microcuencas_pfasfteter"
    title: "Ítem archivado en Archive.org (mdmaya.CKyLMT_microcuencas_pfasfteter)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuenca Katari y Lago Menor del Titicaca - Microcuencas, Bolivia"
    alt_label:
      - "mdmaya:CKyLMT_microcuencas_pfasfteter"
      - "mdmaya.CKyLMT_microcuencas_pfasfteter"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CKyLMT_microcuencas_pfasfteter/mdmaya:CKyLMT_microcuencas_pfasfteter.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8470607
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuenca Katari y Lago Menor del Titicaca - Microcuencas, Bolivia

Localiza las microcuencas que conforman la Cuenca, esta delimitación fue realizada por el método Pfasfteter. Información proporcionada por el Viceministerio de Recursos Hídricos y Riego dato a fecha noviembre 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CKyLMT_microcuencas_pfasfteter`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CKyLMT_microcuencas_pfasfteter`](https://archive.org/details/mdmaya.CKyLMT_microcuencas_pfasfteter)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CKyLMT_microcuencas_pfasfteter) (`https://archive.org/details/mdmaya.CKyLMT_microcuencas_pfasfteter`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
