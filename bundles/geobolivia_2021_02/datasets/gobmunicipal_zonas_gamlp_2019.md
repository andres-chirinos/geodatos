---
type: "Dataset"
title: "Zonas Ciudad de La Paz, Bolivia 2020"
description: "muestra las zonas que conforman la ciudad de Nuestra Señora de La Paz, los limites son referenciales, información obtenida por el Gobierno Autónomo Municipal de La Paz en fecha 20 octubre del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.Zonas_GAMLP_2019"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.Zonas_GAMLP_2019)"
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
      es: "Zonas Ciudad de La Paz, Bolivia 2020"
    alt_label:
      - "GobMunicipal:Zonas_GAMLP_2019"
      - "geobolivia_GobMunicipal.Zonas_GAMLP_2019"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.Zonas_GAMLP_2019/GobMunicipal:Zonas_GAMLP_2019.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 580932
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Zonas Ciudad de La Paz, Bolivia 2020

muestra las zonas que conforman la ciudad de Nuestra Señora de La Paz, los limites son referenciales, información obtenida por el Gobierno Autónomo Municipal de La Paz en fecha 20 octubre del 2020.

## Ficha técnica

- **Capa original:** `GobMunicipal:Zonas_GAMLP_2019`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.Zonas_GAMLP_2019`](https://archive.org/details/geobolivia_GobMunicipal.Zonas_GAMLP_2019)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.Zonas_GAMLP_2019) (`https://archive.org/details/geobolivia_GobMunicipal.Zonas_GAMLP_2019`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
