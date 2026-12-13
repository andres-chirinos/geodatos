---
type: "Dataset"
title: "Sub alcaldías del Municipio de Santa Cruz de la Sierra 2017"
description: "Localiza las quince (15) sub alcaldías del Municipio de Santa Cruz de la Sierra, con sus direcciones y teléfonos, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.subalcaldia_sc2017"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.subalcaldia_sc2017)"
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
      es: "Sub alcaldías del Municipio de Santa Cruz de la Sierra 2017"
    alt_label:
      - "GobMunicipal:subalcaldia_sc2017"
      - "geobolivia_GobMunicipal.subalcaldia_sc2017"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.subalcaldia_sc2017/GobMunicipal:subalcaldia_sc2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2909
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Sub alcaldías del Municipio de Santa Cruz de la Sierra 2017

Localiza las quince (15) sub alcaldías del Municipio de Santa Cruz de la Sierra, con sus direcciones y teléfonos, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio 2017.

## Ficha técnica

- **Capa original:** `GobMunicipal:subalcaldia_sc2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.subalcaldia_sc2017`](https://archive.org/details/geobolivia_GobMunicipal.subalcaldia_sc2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.subalcaldia_sc2017) (`https://archive.org/details/geobolivia_GobMunicipal.subalcaldia_sc2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
