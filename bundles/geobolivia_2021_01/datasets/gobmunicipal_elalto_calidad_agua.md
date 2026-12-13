---
type: "Dataset"
title: "Mapa Calidad de Agua del Municipio El Alto 2015"
description: "Muestra la ubicación y características de la Calidad de Agua del Municipio de El Alto la informacion obtenida de EPSAS, fuente el Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.elalto_calidad_agua"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_calidad_agua)"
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
      es: "Mapa Calidad de Agua del Municipio El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_calidad_agua"
      - "geobolivia_GobMunicipal.elalto_calidad_agua"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.elalto_calidad_agua/GobMunicipal:elalto_calidad_agua.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21137
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Calidad de Agua del Municipio El Alto 2015

Muestra la ubicación y características de la Calidad de Agua del Municipio de El Alto la informacion obtenida de EPSAS, fuente el Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_calidad_agua`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.elalto_calidad_agua`](https://archive.org/details/geobolivia_GobMunicipal.elalto_calidad_agua)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_calidad_agua) (`https://archive.org/details/geobolivia_GobMunicipal.elalto_calidad_agua`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
