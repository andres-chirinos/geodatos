---
type: "Dataset"
title: "diclipterapalmariensis"
description: "Capa vectorial geonode:diclipterapalmariensis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diclipterapalmariensis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_diclipterapalmariensis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapalmariensis/metadata.json"
    title: "Metadatos de geonode:diclipterapalmariensis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapalmariensis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "diclipterapalmariensis"
    alt_label:
      - "geonode:diclipterapalmariensis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_diclipterapalmariensis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diclipterapalmariensis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3218
      sha256: "8fc77b2466384696653d675e2afc7be28553353519e10eb695efe73e17df4943"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diclipterapalmariensis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7768
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diclipterapalmariensis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21720
      sha256: "27b409ff945b666ba63f33311b62cf910b26a8ebec61595eaf3c025a746d94f7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapalmariensis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapalmariensis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapalmariensis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.583327, -17.191664, -65.408327, -17.008331]
---

# diclipterapalmariensis

Capa vectorial geonode:diclipterapalmariensis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:diclipterapalmariensis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_diclipterapalmariensis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diclipterapalmariensis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.583327, -17.191664, -65.408327, -17.008331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapalmariensis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_diclipterapalmariensis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diclipterapalmariensis`).
[^metadata]: Metadatos de geonode:diclipterapalmariensis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapalmariensis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diclipterapalmariensis/datapackage.json`).
