---
type: "Dataset"
title: "Centro Educativo - Cuenca Río Rocha, Bolivia"
description: "Localización de 907 centros educativos que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CRocha_CentroEducativo"
    title: "Ítem archivado en Archive.org (mdmaya.CRocha_CentroEducativo)"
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
      es: "Centro Educativo - Cuenca Río Rocha, Bolivia"
    alt_label:
      - "mdmaya:CRocha_CentroEducativo"
      - "mdmaya.CRocha_CentroEducativo"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CRocha_CentroEducativo/mdmaya:CRocha_CentroEducativo.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 692914
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Centro Educativo - Cuenca Río Rocha, Bolivia

Localización de 907 centros educativos que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2016.

## Ficha técnica

- **Capa original:** `mdmaya:CRocha_CentroEducativo`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CRocha_CentroEducativo`](https://archive.org/details/mdmaya.CRocha_CentroEducativo)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CRocha_CentroEducativo) (`https://archive.org/details/mdmaya.CRocha_CentroEducativo`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
