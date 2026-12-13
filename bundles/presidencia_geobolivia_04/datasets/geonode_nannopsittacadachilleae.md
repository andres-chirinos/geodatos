---
type: "Dataset"
title: "nannopsittacadachilleae"
description: "Capa vectorial geonode:nannopsittacadachilleae de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nannopsittacadachilleae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nannopsittacadachilleae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nannopsittacadachilleae/metadata.json"
    title: "Metadatos de geonode:nannopsittacadachilleae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nannopsittacadachilleae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "nannopsittacadachilleae"
    alt_label:
      - "geonode:nannopsittacadachilleae"
      - "geodatosbolivia_presidencia_geobolivia_geonode_nannopsittacadachilleae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nannopsittacadachilleae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20299
      sha256: "d90bb6869b9336bcc82da80d530eedae08c89a4039ae7e0e5ece793baaf87ec5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nannopsittacadachilleae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 531910
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nannopsittacadachilleae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35013
      sha256: "8f9298f4f7268c1ccc8de0d9238247eed7788b1f85fa1a70d32313c989cb94a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nannopsittacadachilleae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nannopsittacadachilleae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nannopsittacadachilleae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-74.091661, -14.116664, -67.508327, -3.791664]
---

# nannopsittacadachilleae

Capa vectorial geonode:nannopsittacadachilleae de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:nannopsittacadachilleae`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_nannopsittacadachilleae`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nannopsittacadachilleae)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 108
- **Extensión WGS84:** `[-74.091661, -14.116664, -67.508327, -3.791664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nannopsittacadachilleae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nannopsittacadachilleae) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nannopsittacadachilleae`).
[^metadata]: Metadatos de geonode:nannopsittacadachilleae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nannopsittacadachilleae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nannopsittacadachilleae/datapackage.json`).
