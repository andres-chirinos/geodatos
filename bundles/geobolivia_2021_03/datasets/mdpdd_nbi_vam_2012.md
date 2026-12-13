---
type: "Dataset"
title: "Indicadores Sociales 2012 (VAM-NBI)"
description: "Representación cartográfica a nivel municipal de los indicadores sociales de Pobreza, Necesidades Básicas Insatisfechas y Vulnerabilidad de Seguridad Alimentaria, 2012."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdpdd.nbi_vam_2012"
    title: "Ítem archivado en Archive.org (mdpdd.nbi_vam_2012)"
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
      es: "Indicadores Sociales 2012 (VAM-NBI)"
    alt_label:
      - "mdpdd:nbi_vam_2012"
      - "mdpdd.nbi_vam_2012"
  distributions:
    - ref: "https://archive.org/download/mdpdd.nbi_vam_2012/mdpdd:nbi_vam_2012.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25302433
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Indicadores Sociales 2012 (VAM-NBI)

Representación cartográfica a nivel municipal de los indicadores sociales de Pobreza, Necesidades Básicas Insatisfechas y Vulnerabilidad de Seguridad Alimentaria, 2012.

## Ficha técnica

- **Capa original:** `mdpdd:nbi_vam_2012`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdpdd.nbi_vam_2012`](https://archive.org/details/mdpdd.nbi_vam_2012)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdpdd.nbi_vam_2012) (`https://archive.org/details/mdpdd.nbi_vam_2012`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
