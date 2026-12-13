---
type: "Dataset"
title: "excentradeniaboliviana"
description: "Capa vectorial geonode:excentradeniaboliviana de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_excentradeniaboliviana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_excentradeniaboliviana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_excentradeniaboliviana/metadata.json"
    title: "Metadatos de geonode:excentradeniaboliviana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_excentradeniaboliviana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "excentradeniaboliviana"
    alt_label:
      - "geonode:excentradeniaboliviana"
      - "geodatosbolivia_presidencia_geobolivia_geonode_excentradeniaboliviana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_excentradeniaboliviana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2935
      sha256: "dbbc4144911c46d20916546f2fa7c28570118e1463c06609be5c9d0391b4bab2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_excentradeniaboliviana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3848
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_excentradeniaboliviana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18773
      sha256: "354de4fb6db0e8824e8523f7e743e78fb36142a19b00fa920ef77abe653d760e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_excentradeniaboliviana/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_excentradeniaboliviana/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_excentradeniaboliviana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.683327, -10.566664, -65.591661, -10.474997]
---

# excentradeniaboliviana

Capa vectorial geonode:excentradeniaboliviana de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:excentradeniaboliviana`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_excentradeniaboliviana`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_excentradeniaboliviana)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.683327, -10.566664, -65.591661, -10.474997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_excentradeniaboliviana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_excentradeniaboliviana) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_excentradeniaboliviana`).
[^metadata]: Metadatos de geonode:excentradeniaboliviana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_excentradeniaboliviana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_excentradeniaboliviana/datapackage.json`).
