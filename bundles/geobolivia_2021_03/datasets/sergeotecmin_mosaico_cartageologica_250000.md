---
type: "Dataset"
title: "Mosaico de cartas geológicas 250.000"
description: "Cobertura nacional de cartas geologicas a 250.000 (SERGIOTECMIN)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_sergeotecmin.mosaico_cartageologica_250000"
    title: "Ítem archivado en Archive.org (geobolivia_sergeotecmin.mosaico_cartageologica_250000)"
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
      es: "Mosaico de cartas geológicas 250.000"
    alt_label:
      - "sergeotecmin:mosaico_cartageologica_250000"
      - "geobolivia_sergeotecmin.mosaico_cartageologica_250000"
  distributions:
    - ref: "https://archive.org/download/geobolivia_sergeotecmin.mosaico_cartageologica_250000/sergeotecmin:mosaico_cartageologica_250000.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4704561
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mosaico de cartas geológicas 250.000

Cobertura nacional de cartas geologicas a 250.000 (SERGIOTECMIN)

## Ficha técnica

- **Capa original:** `sergeotecmin:mosaico_cartageologica_250000`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_sergeotecmin.mosaico_cartageologica_250000`](https://archive.org/details/geobolivia_sergeotecmin.mosaico_cartageologica_250000)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_sergeotecmin.mosaico_cartageologica_250000) (`https://archive.org/details/geobolivia_sergeotecmin.mosaico_cartageologica_250000`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
