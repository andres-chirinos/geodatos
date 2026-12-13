---
type: "Dataset"
title: "Oficinas del Prorevi, Bolivia 2018"
description: "Localización de las 9 oficinas departamentales del \"Programa de Regularización de Derecho Propietario sobre Vivienda\" (PROREVI) en el territorio nacional. Información obtenida del PROREVI, actualizado a junio del 2018."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdopsyv.oficina_prorevi2018"
    title: "Ítem archivado en Archive.org (geobolivia_mdopsyv.oficina_prorevi2018)"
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
      es: "Oficinas del Prorevi, Bolivia 2018"
    alt_label:
      - "mdopsyv:oficina_prorevi2018"
      - "geobolivia_mdopsyv.oficina_prorevi2018"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdopsyv.oficina_prorevi2018/mdopsyv:oficina_prorevi2018.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3693
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Oficinas del Prorevi, Bolivia 2018

Localización de las 9 oficinas departamentales del "Programa de Regularización de Derecho Propietario sobre Vivienda" (PROREVI) en el territorio nacional. Información obtenida del PROREVI, actualizado a junio del 2018.

## Ficha técnica

- **Capa original:** `mdopsyv:oficina_prorevi2018`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdopsyv.oficina_prorevi2018`](https://archive.org/details/geobolivia_mdopsyv.oficina_prorevi2018)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdopsyv.oficina_prorevi2018) (`https://archive.org/details/geobolivia_mdopsyv.oficina_prorevi2018`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
