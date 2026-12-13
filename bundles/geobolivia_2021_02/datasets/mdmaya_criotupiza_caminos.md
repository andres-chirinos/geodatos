---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza - Caminos, Bolivia"
description: "Muestra la georreferenciación de la red vial en la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CRioTupiza_Caminos"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CRioTupiza_Caminos)"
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
      es: "Plan Director Cuenca Río Tupiza - Caminos, Bolivia"
    alt_label:
      - "mdmaya:CRioTupiza_Caminos"
      - "geobolivia_mdmaya.CRioTupiza_Caminos"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CRioTupiza_Caminos/mdmaya:CRioTupiza_Caminos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1088539
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director Cuenca Río Tupiza - Caminos, Bolivia

Muestra la georreferenciación de la red vial en la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019.

## Ficha técnica

- **Capa original:** `mdmaya:CRioTupiza_Caminos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CRioTupiza_Caminos`](https://archive.org/details/geobolivia_mdmaya.CRioTupiza_Caminos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CRioTupiza_Caminos) (`https://archive.org/details/geobolivia_mdmaya.CRioTupiza_Caminos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
