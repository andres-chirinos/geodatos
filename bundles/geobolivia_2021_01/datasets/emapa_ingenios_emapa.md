---
type: "Dataset"
title: "Localización de Ingenios EMAPA, 2017"
description: "Localización de ingenios con los que coordina y trabaja la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional. Elaborado por EMAPA y actualizado a marzo del 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_emapa.ingenios_emapa"
    title: "Ítem archivado en Archive.org (geobolivia_emapa.ingenios_emapa)"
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
      es: "Localización de Ingenios EMAPA, 2017"
    alt_label:
      - "emapa:ingenios_emapa"
      - "geobolivia_emapa.ingenios_emapa"
  distributions:
    - ref: "https://archive.org/download/geobolivia_emapa.ingenios_emapa/emapa:ingenios_emapa.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6364
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización de Ingenios EMAPA, 2017

Localización de  ingenios con los que coordina y trabaja la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional. Elaborado por EMAPA y actualizado a marzo del 2017.

## Ficha técnica

- **Capa original:** `emapa:ingenios_emapa`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_emapa.ingenios_emapa`](https://archive.org/details/geobolivia_emapa.ingenios_emapa)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_emapa.ingenios_emapa) (`https://archive.org/details/geobolivia_emapa.ingenios_emapa`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
