---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Subcuencas, Bolivia"
description: "Muestra las Subcuencas del Plan Director del Río Grande, delimitación de cuencas realizadas según la metodología Pfafstetter. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CRioGrande_SubCuencas"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CRioGrande_SubCuencas)"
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
      es: "Plan Director de la Cuenca Río Grande - Subcuencas, Bolivia"
    alt_label:
      - "mdmaya:CRioGrande_SubCuencas"
      - "geobolivia_mdmaya.CRioGrande_SubCuencas"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CRioGrande_SubCuencas/mdmaya:CRioGrande_SubCuencas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6451344
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director de la Cuenca Río Grande - Subcuencas, Bolivia

Muestra las Subcuencas del Plan Director del Río Grande, delimitación de cuencas realizadas según la metodología Pfafstetter. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CRioGrande_SubCuencas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CRioGrande_SubCuencas`](https://archive.org/details/geobolivia_mdmaya.CRioGrande_SubCuencas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CRioGrande_SubCuencas) (`https://archive.org/details/geobolivia_mdmaya.CRioGrande_SubCuencas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
