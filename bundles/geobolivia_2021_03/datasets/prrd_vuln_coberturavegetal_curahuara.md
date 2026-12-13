---
type: "Dataset"
title: "Mapa de Vulnerabilidad de Cobertura Vegetal - Municipio Curahuara de Carangas"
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
    resource: "https://archive.org/details/geobolivia_prrd.vuln_coberturavegetal_curahuara"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.vuln_coberturavegetal_curahuara)"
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
      es: "Mapa de Vulnerabilidad de Cobertura Vegetal - Municipio Curahuara de Carangas"
    alt_label:
      - "prrd:vuln_coberturavegetal_curahuara"
      - "geobolivia_prrd.vuln_coberturavegetal_curahuara"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.vuln_coberturavegetal_curahuara/prrd:vuln_coberturavegetal_curahuara.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 312626
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Vulnerabilidad de Cobertura Vegetal - Municipio Curahuara de Carangas

Cartografía de vulnerabilidad en el ámbito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:vuln_coberturavegetal_curahuara`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.vuln_coberturavegetal_curahuara`](https://archive.org/details/geobolivia_prrd.vuln_coberturavegetal_curahuara)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.vuln_coberturavegetal_curahuara) (`https://archive.org/details/geobolivia_prrd.vuln_coberturavegetal_curahuara`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
