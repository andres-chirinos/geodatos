---
type: "Dataset"
title: "Vuln socioeco huayllamarca"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_huayllamarca_0956fc20"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_huayllamarca_0956fc20)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_huayllamarca_0956fc20/metadata.json"
    title: "Metadatos de geonode:vuln_socioeco_huayllamarca_0956fc20 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_huayllamarca_0956fc20/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln socioeco huayllamarca"
    alt_label:
      - "geonode:vuln_socioeco_huayllamarca_0956fc20"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_huayllamarca_0956fc20"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_huayllamarca_0956fc20/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 52777
      sha256: "e6fbf9f1de696544c01fae7802fe6bde9529a8e2ed0bfd1c0beaa35122245fa3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_huayllamarca_0956fc20/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 158550
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_huayllamarca_0956fc20/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40819
      sha256: "59504ca89e116ca039a604689060463b5f9230fb32ca6a61f5952616592772fa"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_huayllamarca_0956fc20/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_huayllamarca_0956fc20/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_huayllamarca_0956fc20/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.05525, -18.084202, -67.58499, -17.723549]
---

# Vuln socioeco huayllamarca

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_socioeco_huayllamarca_0956fc20`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_huayllamarca_0956fc20`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_huayllamarca_0956fc20)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.05525, -18.084202, -67.58499, -17.723549]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_huayllamarca_0956fc20/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_huayllamarca_0956fc20) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_huayllamarca_0956fc20`).
[^metadata]: Metadatos de geonode:vuln_socioeco_huayllamarca_0956fc20 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_huayllamarca_0956fc20/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_huayllamarca_0956fc20/datapackage.json`).
