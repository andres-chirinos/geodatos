---
type: "Dataset"
title: "Mapa de Vulnerabilidad de Socioeconomica - Municipio Totora"
description: "Cartografía de vulnerabilidad en el ámbito agropecuario - PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.Vuln_socioeco_Totora"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.Vuln_socioeco_Totora)"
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
      es: "Mapa de Vulnerabilidad de Socioeconomica - Municipio Totora"
    alt_label:
      - "prrd:Vuln_socioeco_Totora"
      - "geobolivia_prrd.Vuln_socioeco_Totora"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.Vuln_socioeco_Totora/prrd:Vuln_socioeco_Totora.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 177956
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Vulnerabilidad de Socioeconomica - Municipio Totora

Cartografía de vulnerabilidad en el ámbito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:Vuln_socioeco_Totora`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.Vuln_socioeco_Totora`](https://archive.org/details/geobolivia_prrd.Vuln_socioeco_Totora)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.Vuln_socioeco_Totora) (`https://archive.org/details/geobolivia_prrd.Vuln_socioeco_Totora`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
