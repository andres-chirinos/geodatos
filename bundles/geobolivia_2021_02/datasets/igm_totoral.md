---
type: "Dataset"
title: "Localización de Totorales Estado Plurinacional de Bolivia, 2016"
description: "Identificación de los totorales que se hallan alrededor del lago Titicaca, información actualizada por el Servicio Nacional de Hidrografia Naval, para fines de planificación, actualizado."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_igm.TOTORAL"
    title: "Ítem archivado en Archive.org (geobolivia_igm.TOTORAL)"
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
      es: "Localización de Totorales Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "igm:TOTORAL"
      - "geobolivia_igm.TOTORAL"
  distributions:
    - ref: "https://archive.org/download/geobolivia_igm.TOTORAL/igm:TOTORAL.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1269277
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización de Totorales Estado Plurinacional de Bolivia, 2016

Identificación de los totorales que se hallan alrededor del lago Titicaca, información actualizada por el Servicio Nacional de Hidrografia Naval, para fines de planificación, actualizado.

## Ficha técnica

- **Capa original:** `igm:TOTORAL`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_igm.TOTORAL`](https://archive.org/details/geobolivia_igm.TOTORAL)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_igm.TOTORAL) (`https://archive.org/details/geobolivia_igm.TOTORAL`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
