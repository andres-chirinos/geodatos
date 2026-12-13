---
type: "Dataset"
title: "dendropsophusjoannae"
description: "Capa vectorial geonode:dendropsophusjoannae de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusjoannae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusjoannae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusjoannae/metadata.json"
    title: "Metadatos de geonode:dendropsophusjoannae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusjoannae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "dendropsophusjoannae"
    alt_label:
      - "geonode:dendropsophusjoannae"
      - "geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusjoannae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusjoannae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18303
      sha256: "03329eaffa9cb046ebc40c9dbfd05ead72e1f0cc39a7c473de01fa227b356749"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusjoannae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 541310
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusjoannae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46290
      sha256: "e4bd2d22245e6e65884c0d0a92d908151228282ce3fc958211cd941941026fd6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusjoannae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusjoannae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusjoannae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.699994, -13.074998, -67.924994, -10.749997]
---

# dendropsophusjoannae

Capa vectorial geonode:dendropsophusjoannae de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:dendropsophusjoannae`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusjoannae`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusjoannae)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 120
- **Extensión WGS84:** `[-69.699994, -13.074998, -67.924994, -10.749997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusjoannae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusjoannae) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dendropsophusjoannae`).
[^metadata]: Metadatos de geonode:dendropsophusjoannae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusjoannae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dendropsophusjoannae/datapackage.json`).
