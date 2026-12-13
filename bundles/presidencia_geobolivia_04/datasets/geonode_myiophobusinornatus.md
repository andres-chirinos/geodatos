---
type: "Dataset"
title: "myiophobusinornatus"
description: "Capa vectorial geonode:myiophobusinornatus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_myiophobusinornatus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_myiophobusinornatus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiophobusinornatus/metadata.json"
    title: "Metadatos de geonode:myiophobusinornatus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiophobusinornatus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "myiophobusinornatus"
    alt_label:
      - "geonode:myiophobusinornatus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_myiophobusinornatus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_myiophobusinornatus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 107840
      sha256: "c5cc20c1012ab74eca6468c38c697c24bbeaf1a83e4d81e702d2a811244c917e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_myiophobusinornatus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2376252
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_myiophobusinornatus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 126069
      sha256: "f10b798f48d867dfe672819fa7c0d2aaf77baf30b8eed531fb5bd4dd01147f76"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiophobusinornatus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiophobusinornatus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiophobusinornatus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.699994, -17.291664, -65.483327, -11.949997]
---

# myiophobusinornatus

Capa vectorial geonode:myiophobusinornatus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:myiophobusinornatus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_myiophobusinornatus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_myiophobusinornatus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4204
- **Extensión WGS84:** `[-72.699994, -17.291664, -65.483327, -11.949997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiophobusinornatus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_myiophobusinornatus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_myiophobusinornatus`).
[^metadata]: Metadatos de geonode:myiophobusinornatus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiophobusinornatus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiophobusinornatus/datapackage.json`).
