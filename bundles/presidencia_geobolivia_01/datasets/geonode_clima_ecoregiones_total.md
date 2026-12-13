---
type: "Dataset"
title: "Ecorregiones Pronóstico del Tiempo, Bolivia 2020"
description: "El mapa muestra las coberturas de las ecorregiones para ser aplicado para el pronóstico del tiempo en el territorio nacional, estas son: Altiplano, Cordillera, Valles, Chaco, Chiquitania, Yungas, Subandino, Norte Integrado, información obtenida del Viceministerio de Defensa Civil a septiembre del 2…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clima_ecoregiones_total"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clima_ecoregiones_total)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clima_ecoregiones_total/metadata.json"
    title: "Metadatos de geonode:clima_ecoregiones_total en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clima_ecoregiones_total/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ecorregiones Pronóstico del Tiempo, Bolivia 2020"
    alt_label:
      - "geonode:clima_ecoregiones_total"
      - "geodatosbolivia_presidencia_geobolivia_geonode_clima_ecoregiones_total"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clima_ecoregiones_total/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3332608
      sha256: "b56693e00f586c1afae9d61eb11634b3ab1a04f1f51dd4a322fe6250658343f4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clima_ecoregiones_total/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7587138
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clima_ecoregiones_total/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 453872
      sha256: "f149abbe836e05232ebdeb613f142fe421ed98e16a5072af8613a955760025fd"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clima_ecoregiones_total/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clima_ecoregiones_total/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clima_ecoregiones_total/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643061, -22.902959, -57.453238, -9.666018]
---

# Ecorregiones Pronóstico del Tiempo, Bolivia 2020

El mapa muestra las coberturas de las ecorregiones para ser aplicado para el pronóstico del tiempo en el territorio nacional, estas son: Altiplano, Cordillera, Valles, Chaco, Chiquitania, Yungas, Subandino, Norte Integrado, información obtenida del Viceministerio de Defensa Civil a septiembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:clima_ecoregiones_total`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_clima_ecoregiones_total`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clima_ecoregiones_total)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-69.643061, -22.902959, -57.453238, -9.666018]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clima_ecoregiones_total/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clima_ecoregiones_total) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clima_ecoregiones_total`).
[^metadata]: Metadatos de geonode:clima_ecoregiones_total en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clima_ecoregiones_total/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clima_ecoregiones_total/datapackage.json`).
