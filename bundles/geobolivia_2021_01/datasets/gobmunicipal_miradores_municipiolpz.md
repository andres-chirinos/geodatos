---
type: "Dataset"
title: "Miradores de la Ciudad de La Paz, Bolivia 2019"
description: "muestra la localización de los miradores en la ciudad de La Paz, lugares para observar el paisaje, información obtenida Gobierno Autónomo Municipal de La Paz a julio 2019."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.Miradores_MunicipioLpz"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.Miradores_MunicipioLpz)"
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
      es: "Miradores de la Ciudad de La Paz, Bolivia 2019"
    alt_label:
      - "GobMunicipal:Miradores_MunicipioLpz"
      - "geobolivia_GobMunicipal.Miradores_MunicipioLpz"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.Miradores_MunicipioLpz/GobMunicipal:Miradores_MunicipioLpz.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12064
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Miradores de la Ciudad de La Paz, Bolivia 2019

muestra la localización de los miradores en la ciudad de La Paz, lugares para observar el paisaje, información obtenida Gobierno Autónomo Municipal de La Paz a julio 2019.

## Ficha técnica

- **Capa original:** `GobMunicipal:Miradores_MunicipioLpz`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.Miradores_MunicipioLpz`](https://archive.org/details/geobolivia_GobMunicipal.Miradores_MunicipioLpz)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.Miradores_MunicipioLpz) (`https://archive.org/details/geobolivia_GobMunicipal.Miradores_MunicipioLpz`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
