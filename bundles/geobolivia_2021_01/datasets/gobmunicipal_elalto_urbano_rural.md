---
type: "Dataset"
title: "Mapa Área Urbana y Rural Municipio El Alto 2015"
description: "Muestra una forma de clasificar el espacio geográfico, diferenciando dos áreas Urbana y Rural del Municipio de El Alto. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.elalto_urbano_rural"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_urbano_rural)"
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
      es: "Mapa Área Urbana y Rural Municipio El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_urbano_rural"
      - "geobolivia_GobMunicipal.elalto_urbano_rural"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.elalto_urbano_rural/GobMunicipal:elalto_urbano_rural.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18035
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Área Urbana y Rural Municipio El Alto 2015

Muestra una forma de clasificar el espacio geográfico, diferenciando dos áreas Urbana y Rural del Municipio de El Alto.  Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_urbano_rural`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.elalto_urbano_rural`](https://archive.org/details/geobolivia_GobMunicipal.elalto_urbano_rural)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_urbano_rural) (`https://archive.org/details/geobolivia_GobMunicipal.elalto_urbano_rural`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
