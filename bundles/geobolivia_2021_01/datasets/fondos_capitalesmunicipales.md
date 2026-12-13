---
type: "Dataset"
title: "Capitales Municipales"
description: "Localización de las capitales municipales de 339 municipios"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/fondos.CapitalesMunicipales"
    title: "Ítem archivado en Archive.org (fondos.CapitalesMunicipales)"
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
      es: "Capitales Municipales"
    alt_label:
      - "fondos:CapitalesMunicipales"
      - "fondos.CapitalesMunicipales"
  distributions:
    - ref: "https://archive.org/download/fondos.CapitalesMunicipales/fondos:CapitalesMunicipales.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 144041
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Capitales Municipales

Localización de las capitales municipales de 339 municipios

## Ficha técnica

- **Capa original:** `fondos:CapitalesMunicipales`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`fondos.CapitalesMunicipales`](https://archive.org/details/fondos.CapitalesMunicipales)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (fondos.CapitalesMunicipales) (`https://archive.org/details/fondos.CapitalesMunicipales`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
