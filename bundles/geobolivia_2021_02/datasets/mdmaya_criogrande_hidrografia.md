---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Hidrografía, Bolivia"
description: "muestra la georreferenciación de la Red Hídrica del Plan Director de la Cuenca del Río Grande, dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CRioGrande_Hidrografia"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CRioGrande_Hidrografia)"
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
      es: "Plan Director de la Cuenca Río Grande - Hidrografía, Bolivia"
    alt_label:
      - "mdmaya:CRioGrande_Hidrografia"
      - "geobolivia_mdmaya.CRioGrande_Hidrografia"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CRioGrande_Hidrografia/mdmaya:CRioGrande_Hidrografia.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13380274
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director de la Cuenca Río Grande - Hidrografía, Bolivia

muestra la georreferenciación de la Red Hídrica del Plan Director de la Cuenca del Río Grande, dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `mdmaya:CRioGrande_Hidrografia`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CRioGrande_Hidrografia`](https://archive.org/details/geobolivia_mdmaya.CRioGrande_Hidrografia)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CRioGrande_Hidrografia) (`https://archive.org/details/geobolivia_mdmaya.CRioGrande_Hidrografia`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
