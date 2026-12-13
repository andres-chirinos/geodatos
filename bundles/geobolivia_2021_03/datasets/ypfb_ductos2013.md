---
type: "Dataset"
title: "Ductos"
description: "Red de ductos destinados al transporte de gas natural e hidrocarburos líquidos. YPFB Transporte 2013"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ypfb.Ductos2013"
    title: "Ítem archivado en Archive.org (ypfb.Ductos2013)"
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
      es: "Ductos"
    alt_label:
      - "ypfb:Ductos2013"
      - "ypfb.Ductos2013"
  distributions:
    - ref: "https://archive.org/download/ypfb.Ductos2013/ypfb:Ductos2013.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7647030
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Ductos

Red de ductos destinados al transporte de gas natural e hidrocarburos líquidos. YPFB Transporte 2013

## Ficha técnica

- **Capa original:** `ypfb:Ductos2013`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ypfb.Ductos2013`](https://archive.org/details/ypfb.Ductos2013)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ypfb.Ductos2013) (`https://archive.org/details/ypfb.Ductos2013`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
