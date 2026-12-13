---
type: "Dataset"
title: "Centros Infantiles Municipio El Alto 2015"
description: "uente Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobMunicipal.elalto_centroinfantil"
    title: "Ítem archivado en Archive.org (GobMunicipal.elalto_centroinfantil)"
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
      es: "Centros Infantiles Municipio El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_centroinfantil"
      - "GobMunicipal.elalto_centroinfantil"
  distributions:
    - ref: "https://archive.org/download/GobMunicipal.elalto_centroinfantil/GobMunicipal:elalto_centroinfantil.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27926
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Centros Infantiles Municipio El Alto 2015

uente Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_centroinfantil`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobMunicipal.elalto_centroinfantil`](https://archive.org/details/GobMunicipal.elalto_centroinfantil)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobMunicipal.elalto_centroinfantil) (`https://archive.org/details/GobMunicipal.elalto_centroinfantil`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
