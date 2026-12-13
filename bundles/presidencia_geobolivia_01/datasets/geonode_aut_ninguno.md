---
type: "Dataset"
title: "Mapa de comunidades sin autoidentificación indigena-originaria, 2001"
description: "Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas, elaborado por la Universidad de Ginebra con datos del Censo Nacional de Población y Vivienda 2001."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aut_ninguno"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aut_ninguno)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_ninguno/metadata.json"
    title: "Metadatos de geonode:aut_ninguno en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_ninguno/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de comunidades sin autoidentificación indigena-originaria, 2001"
    alt_label:
      - "geonode:aut_ninguno"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aut_ninguno"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aut_ninguno/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9042823
      sha256: "3db6a8544adb5ac68307a62a212d5dbe3a591dc6629bd76cfadc42c7a379b25d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aut_ninguno/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31022792
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aut_ninguno/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6060606
      sha256: "7038cb84b2b845f6ce69f417cf6a2509e94e1be142fba8cd962468630b98300c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_ninguno/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_ninguno/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_ninguno/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642911, -22.903357, -57.454844, -9.669519]
---

# Mapa de comunidades sin autoidentificación indigena-originaria, 2001

Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas, elaborado por la Universidad de Ginebra con datos del Censo Nacional de Población y Vivienda 2001.

## Ficha técnica

- **Capa original:** `geonode:aut_ninguno`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aut_ninguno`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aut_ninguno)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14459
- **Extensión WGS84:** `[-69.642911, -22.903357, -57.454844, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_ninguno/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aut_ninguno) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aut_ninguno`).
[^metadata]: Metadatos de geonode:aut_ninguno en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_ninguno/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_ninguno/datapackage.json`).
