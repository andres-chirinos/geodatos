---
type: "Dataset"
title: "Localidades CNPV 2001"
description: "Localización de localidades según CNPV 2001 del INE"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ine.Localidades"
    title: "Ítem archivado en Archive.org (geobolivia_ine.Localidades)"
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
      es: "Localidades CNPV 2001"
    alt_label:
      - "ine:Localidades"
      - "geobolivia_ine.Localidades"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ine.Localidades/ine:Localidades.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16661570
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localidades CNPV 2001

Localización de localidades según CNPV 2001 del INE

## Ficha técnica

- **Capa original:** `ine:Localidades`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ine.Localidades`](https://archive.org/details/geobolivia_ine.Localidades)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ine.Localidades) (`https://archive.org/details/geobolivia_ine.Localidades`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
