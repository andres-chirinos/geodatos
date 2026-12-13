---
type: "Dataset"
title: "Localización de Sucursales y Supermercados EMAPA, 2017"
description: "El mapa muestra las sucursales y supermercados de la Empresa de Apoyo a la Producción de Alimentos (EMAPA) actualizado a marzo del 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_emapa.sucursales_emapa"
    title: "Ítem archivado en Archive.org (geobolivia_emapa.sucursales_emapa)"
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
      es: "Localización de Sucursales y Supermercados EMAPA, 2017"
    alt_label:
      - "emapa:sucursales_emapa"
      - "geobolivia_emapa.sucursales_emapa"
  distributions:
    - ref: "https://archive.org/download/geobolivia_emapa.sucursales_emapa/emapa:sucursales_emapa.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13218
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización de Sucursales y Supermercados EMAPA, 2017

El mapa muestra las sucursales y supermercados  de la Empresa de Apoyo a la Producción de Alimentos  (EMAPA) actualizado a marzo del 2017.

## Ficha técnica

- **Capa original:** `emapa:sucursales_emapa`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_emapa.sucursales_emapa`](https://archive.org/details/geobolivia_emapa.sucursales_emapa)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_emapa.sucursales_emapa) (`https://archive.org/details/geobolivia_emapa.sucursales_emapa`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
