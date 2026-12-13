---
type: "Dataset"
title: "301 municipios (1993)"
description: "Limites municipales de 301 municipios actualizado a 1993"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/fondos.301_municipios_1993"
    title: "Ítem archivado en Archive.org (fondos.301_municipios_1993)"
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
      es: "301 municipios (1993)"
    alt_label:
      - "fondos:301_municipios_1993"
      - "fondos.301_municipios_1993"
  distributions:
    - ref: "https://archive.org/download/fondos.301_municipios_1993/fondos:301_municipios_1993.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22442330
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# 301 municipios (1993)

Limites municipales de 301 municipios actualizado a 1993

## Ficha técnica

- **Capa original:** `fondos:301_municipios_1993`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`fondos.301_municipios_1993`](https://archive.org/details/fondos.301_municipios_1993)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (fondos.301_municipios_1993) (`https://archive.org/details/fondos.301_municipios_1993`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
