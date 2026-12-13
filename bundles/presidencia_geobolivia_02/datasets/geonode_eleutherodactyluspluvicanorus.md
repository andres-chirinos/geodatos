---
type: "Dataset"
title: "eleutherodactyluspluvicanorus"
description: "Capa vectorial geonode:eleutherodactyluspluvicanorus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactyluspluvicanorus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactyluspluvicanorus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactyluspluvicanorus/metadata.json"
    title: "Metadatos de geonode:eleutherodactyluspluvicanorus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactyluspluvicanorus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "eleutherodactyluspluvicanorus"
    alt_label:
      - "geonode:eleutherodactyluspluvicanorus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactyluspluvicanorus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactyluspluvicanorus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17520
      sha256: "67c81457fbc78dc628b70fd37c19f4df7bb9de336872d478ad5b85edd2a0e1db"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactyluspluvicanorus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 430074
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactyluspluvicanorus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38688
      sha256: "4409087532edb82461d45e73db25f5cad22d05b205d85029831c3fcdd1115005"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactyluspluvicanorus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactyluspluvicanorus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactyluspluvicanorus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.074994, -18.233331, -63.591661, -16.824998]
---

# eleutherodactyluspluvicanorus

Capa vectorial geonode:eleutherodactyluspluvicanorus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:eleutherodactyluspluvicanorus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactyluspluvicanorus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactyluspluvicanorus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 412
- **Extensión WGS84:** `[-66.074994, -18.233331, -63.591661, -16.824998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactyluspluvicanorus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactyluspluvicanorus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactyluspluvicanorus`).
[^metadata]: Metadatos de geonode:eleutherodactyluspluvicanorus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactyluspluvicanorus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactyluspluvicanorus/datapackage.json`).
