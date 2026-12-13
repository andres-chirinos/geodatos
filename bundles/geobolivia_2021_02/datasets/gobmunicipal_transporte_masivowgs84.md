---
type: "Dataset"
title: "Mapa de Transporte Masivo en el Municipio de La Paz"
description: "Muestra información de un sistema masivo de transporte por buses de alta capacidad, los corredores de transporte masivo se conformarán por la red de Vías primerias principalmente, de manera que en estos corredores realmente se cuente con una función mixta, pero el transporte público debe ser el pri…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.transporte_masivowgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.transporte_masivowgs84)"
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
      es: "Mapa de Transporte Masivo en el Municipio de La Paz"
    alt_label:
      - "GobMunicipal:transporte_masivowgs84"
      - "geobolivia_GobMunicipal.transporte_masivowgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.transporte_masivowgs84/GobMunicipal:transporte_masivowgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 85114
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Transporte Masivo en el Municipio de La Paz

Muestra información de un sistema masivo de transporte por buses de alta capacidad, los corredores de transporte masivo se conformarán por la red de Vías primerias principalmente, de manera que en estos corredores realmente se cuente con una función mixta, pero el transporte público debe ser el principal protagonista, dato 2013 GAMLP.

## Ficha técnica

- **Capa original:** `GobMunicipal:transporte_masivowgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.transporte_masivowgs84`](https://archive.org/details/geobolivia_GobMunicipal.transporte_masivowgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.transporte_masivowgs84) (`https://archive.org/details/geobolivia_GobMunicipal.transporte_masivowgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
