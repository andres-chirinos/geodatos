---
type: "Dataset"
title: "fuchsiaapetala"
description: "Capa vectorial geonode:fuchsiaapetala de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaapetala"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaapetala)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaapetala/metadata.json"
    title: "Metadatos de geonode:fuchsiaapetala en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaapetala/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "fuchsiaapetala"
    alt_label:
      - "geonode:fuchsiaapetala"
      - "geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaapetala"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaapetala/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 129726
      sha256: "b4a3b9a1ccd2bd0eedde13e8c0ac3804f5bf49a6102ec50bed511c00825ffea6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaapetala/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3317856
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaapetala/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 150725
      sha256: "7472ac9a0567a0148bf7bd1be769cc5e9f80eab2b5214d9aadf5c3f08a8729a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaapetala/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaapetala/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaapetala/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-77.883328, -17.891664, -64.341661, -6.883331]
---

# fuchsiaapetala

Capa vectorial geonode:fuchsiaapetala de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:fuchsiaapetala`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaapetala`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaapetala)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4096
- **Extensión WGS84:** `[-77.883328, -17.891664, -64.341661, -6.883331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaapetala/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaapetala) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaapetala`).
[^metadata]: Metadatos de geonode:fuchsiaapetala en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaapetala/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaapetala/datapackage.json`).
