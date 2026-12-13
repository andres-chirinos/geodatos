---
type: "Dataset"
title: "linea_niv_2015"
description: "Capa vectorial geonode:linea_niv_2015 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linea_niv_2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_linea_niv_2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_niv_2015/metadata.json"
    title: "Metadatos de geonode:linea_niv_2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_niv_2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "linea_niv_2015"
    alt_label:
      - "geonode:linea_niv_2015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_linea_niv_2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linea_niv_2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 95236
      sha256: "1f541bd32b91bcb30375db65cf7d859ddb2de0a11746bea2ee9dcfa20d1062b9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linea_niv_2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 285400
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linea_niv_2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 78572
      sha256: "8fc6db2727b5852498357089462cdb0715b11fbbb4c6da2919a44980d9b9c1af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_niv_2015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_niv_2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_niv_2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.485854, -22.84481, -57.589599, -10.823284]
---

# linea_niv_2015

Capa vectorial geonode:linea_niv_2015 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:linea_niv_2015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_linea_niv_2015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linea_niv_2015)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 467
- **Extensión WGS84:** `[-69.485854, -22.84481, -57.589599, -10.823284]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_niv_2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_linea_niv_2015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linea_niv_2015`).
[^metadata]: Metadatos de geonode:linea_niv_2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_niv_2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_niv_2015/datapackage.json`).
