---
type: "Dataset"
title: "Area de inundación Ciudad de Trinidad 18/03/2014"
description: "Identificación de las áreas de inundación de la Ciudad de Trinidad mediante productos remotos de RISAT (Apertuta Sintétita)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/onu.Flood_Water_RISAT_20140318_Trinidad"
    title: "Ítem archivado en Archive.org (onu.Flood_Water_RISAT_20140318_Trinidad)"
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
      es: "Area de inundación Ciudad de Trinidad 18/03/2014"
    alt_label:
      - "onu:Flood_Water_RISAT_20140318_Trinidad"
      - "onu.Flood_Water_RISAT_20140318_Trinidad"
  distributions:
    - ref: "https://archive.org/download/onu.Flood_Water_RISAT_20140318_Trinidad/onu:Flood_Water_RISAT_20140318_Trinidad.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31716698
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Area de inundación Ciudad de Trinidad 18/03/2014

Identificación de las áreas de inundación de la Ciudad de Trinidad mediante productos remotos de RISAT (Apertuta Sintétita)

## Ficha técnica

- **Capa original:** `onu:Flood_Water_RISAT_20140318_Trinidad`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`onu.Flood_Water_RISAT_20140318_Trinidad`](https://archive.org/details/onu.Flood_Water_RISAT_20140318_Trinidad)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (onu.Flood_Water_RISAT_20140318_Trinidad) (`https://archive.org/details/onu.Flood_Water_RISAT_20140318_Trinidad`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
