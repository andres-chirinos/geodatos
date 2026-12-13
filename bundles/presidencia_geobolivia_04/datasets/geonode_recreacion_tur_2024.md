---
type: "Dataset"
title: "recreacion_tur_2024"
description: "Capa vectorial geonode:recreacion_tur_2024 de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_recreacion_tur_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_recreacion_tur_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recreacion_tur_2024/metadata.json"
    title: "Metadatos de geonode:recreacion_tur_2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recreacion_tur_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "recreacion_tur_2024"
    alt_label:
      - "geonode:recreacion_tur_2024"
      - "geodatosbolivia_presidencia_geobolivia_geonode_recreacion_tur_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_recreacion_tur_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 49649
      sha256: "771a23b2864a183bcf8e779c387105142f1891555951a76a14f752ac7c0a429b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_recreacion_tur_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 266803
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recreacion_tur_2024/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recreacion_tur_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recreacion_tur_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.758551, -22.73641, -57.709579, -10.954]
---

# recreacion_tur_2024

Capa vectorial geonode:recreacion_tur_2024 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:recreacion_tur_2024`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_recreacion_tur_2024`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_recreacion_tur_2024)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 722
- **Extensión WGS84:** `[-68.758551, -22.73641, -57.709579, -10.954]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recreacion_tur_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_recreacion_tur_2024) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_recreacion_tur_2024`).
[^metadata]: Metadatos de geonode:recreacion_tur_2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recreacion_tur_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recreacion_tur_2024/datapackage.json`).
