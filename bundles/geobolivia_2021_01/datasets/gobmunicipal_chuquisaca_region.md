---
type: "Dataset"
title: "Regiones del Departamento de Chuquisaca, Bolivia 2018"
description: "Muestra las 4 regiones del Departamento de Chuquisaca que son: Chaco, Cintis, Centro y Norte, conformada por 29 Gobiernos Municipales. Dato obtenido de la Asociación de Gobiernos Autónomos Municipales de Chuquisaca (AMDECH) a julio 2018."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.chuquisaca_region"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.chuquisaca_region)"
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
      es: "Regiones del Departamento de Chuquisaca, Bolivia 2018"
    alt_label:
      - "GobMunicipal:chuquisaca_region"
      - "geobolivia_GobMunicipal.chuquisaca_region"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.chuquisaca_region/GobMunicipal:chuquisaca_region.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1022628
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Regiones del Departamento de Chuquisaca, Bolivia 2018

Muestra las 4 regiones del Departamento de Chuquisaca que son: Chaco, Cintis, Centro y Norte, conformada por 29 Gobiernos Municipales. Dato obtenido de la Asociación de Gobiernos Autónomos Municipales de Chuquisaca (AMDECH) a julio 2018.

## Ficha técnica

- **Capa original:** `GobMunicipal:chuquisaca_region`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.chuquisaca_region`](https://archive.org/details/geobolivia_GobMunicipal.chuquisaca_region)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.chuquisaca_region) (`https://archive.org/details/geobolivia_GobMunicipal.chuquisaca_region`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
