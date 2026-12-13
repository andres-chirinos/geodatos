---
type: "Dataset"
title: "mauriaboliviana"
description: "Capa vectorial geonode:mauriaboliviana de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mauriaboliviana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mauriaboliviana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mauriaboliviana/metadata.json"
    title: "Metadatos de geonode:mauriaboliviana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mauriaboliviana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mauriaboliviana"
    alt_label:
      - "geonode:mauriaboliviana"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mauriaboliviana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mauriaboliviana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2898
      sha256: "f3e2ab6db56e0c63bf9e7c6cd61f03855490730fc273e837f6511948aa2db989"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mauriaboliviana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9440
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mauriaboliviana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20850
      sha256: "a327142be246c0b29e450cdb862b543c36482bc5613c7c5072e59efc75d2931c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mauriaboliviana/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mauriaboliviana/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mauriaboliviana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.974994, -18.158331, -63.858327, -17.991664]
---

# mauriaboliviana

Capa vectorial geonode:mauriaboliviana de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:mauriaboliviana`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mauriaboliviana`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mauriaboliviana)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-63.974994, -18.158331, -63.858327, -17.991664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mauriaboliviana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mauriaboliviana) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mauriaboliviana`).
[^metadata]: Metadatos de geonode:mauriaboliviana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mauriaboliviana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mauriaboliviana/datapackage.json`).
