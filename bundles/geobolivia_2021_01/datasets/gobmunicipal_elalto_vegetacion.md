---
type: "Dataset"
title: "Mapa de Vegetación Municipio El Alto 2015"
description: "Muestra la clasificación por tipo de vegetación y su respectiva descripción, a escala 1: 15000, obtenida del Ministerio de Medio Ambiente y Aguas año 2012. fuente Atlas Geográfico del Municipio de El Alto gestión 2015."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.elalto_vegetacion"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_vegetacion)"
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
      es: "Mapa de Vegetación Municipio El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_vegetacion"
      - "geobolivia_GobMunicipal.elalto_vegetacion"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.elalto_vegetacion/GobMunicipal:elalto_vegetacion.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48537
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Vegetación Municipio El Alto 2015

Muestra la clasificación por tipo de vegetación y su respectiva descripción, a escala 1: 15000, obtenida del Ministerio de Medio Ambiente y Aguas año 2012. fuente Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_vegetacion`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.elalto_vegetacion`](https://archive.org/details/geobolivia_GobMunicipal.elalto_vegetacion)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_vegetacion) (`https://archive.org/details/geobolivia_GobMunicipal.elalto_vegetacion`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
