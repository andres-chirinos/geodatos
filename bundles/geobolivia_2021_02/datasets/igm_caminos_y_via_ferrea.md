---
type: "Dataset"
title: "Caminos y vias ferreas del Estado Plurinacional de Bolivia, 2016"
description: "Red de caminera y ferrea a nivel nacional, describe si el camino es de asfalto o tierra"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/igm.CAMINOS_Y_VIA_FERREA"
    title: "Ítem archivado en Archive.org (igm.CAMINOS_Y_VIA_FERREA)"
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
      es: "Caminos y vias ferreas del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "igm:CAMINOS_Y_VIA_FERREA"
      - "igm.CAMINOS_Y_VIA_FERREA"
  distributions:
    - ref: "https://archive.org/download/igm.CAMINOS_Y_VIA_FERREA/igm:CAMINOS_Y_VIA_FERREA.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 138091828
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Caminos y vias ferreas del Estado Plurinacional de Bolivia, 2016

Red de caminera y ferrea a nivel nacional, describe si el camino es de asfalto o tierra

## Ficha técnica

- **Capa original:** `igm:CAMINOS_Y_VIA_FERREA`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`igm.CAMINOS_Y_VIA_FERREA`](https://archive.org/details/igm.CAMINOS_Y_VIA_FERREA)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (igm.CAMINOS_Y_VIA_FERREA) (`https://archive.org/details/igm.CAMINOS_Y_VIA_FERREA`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
