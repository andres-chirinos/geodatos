---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza - Ríos, Bolivia"
description: "Muestra la ubicación y la información relevante de los ríos principales en el marco del Plan Director de la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CRioTupiza_Rios"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CRioTupiza_Rios)"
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
      es: "Plan Director Cuenca Río Tupiza - Ríos, Bolivia"
    alt_label:
      - "mdmaya:CRioTupiza_Rios"
      - "geobolivia_mdmaya.CRioTupiza_Rios"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CRioTupiza_Rios/mdmaya:CRioTupiza_Rios.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 82862
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director Cuenca Río Tupiza - Ríos, Bolivia

Muestra la ubicación y la información relevante de los ríos principales en el marco del Plan Director de la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019.

## Ficha técnica

- **Capa original:** `mdmaya:CRioTupiza_Rios`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CRioTupiza_Rios`](https://archive.org/details/geobolivia_mdmaya.CRioTupiza_Rios)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CRioTupiza_Rios) (`https://archive.org/details/geobolivia_mdmaya.CRioTupiza_Rios`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
