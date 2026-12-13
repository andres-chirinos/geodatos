---
type: "Dataset"
title: "Plan Director Cuenca Río Cachimayu – Caminos, Bolivia"
description: "muestra los caminos que existen en el cuenca del río Cachimayu. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CRioCachimayu_Camino"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CRioCachimayu_Camino)"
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
      es: "Plan Director Cuenca Río Cachimayu – Caminos, Bolivia"
    alt_label:
      - "mdmaya:CRioCachimayu_Camino"
      - "geobolivia_mdmaya.CRioCachimayu_Camino"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CRioCachimayu_Camino/mdmaya:CRioCachimayu_Camino.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3337215
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director Cuenca Río Cachimayu – Caminos, Bolivia

muestra los caminos que existen en el cuenca del río Cachimayu. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `mdmaya:CRioCachimayu_Camino`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CRioCachimayu_Camino`](https://archive.org/details/geobolivia_mdmaya.CRioCachimayu_Camino)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CRioCachimayu_Camino) (`https://archive.org/details/geobolivia_mdmaya.CRioCachimayu_Camino`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
