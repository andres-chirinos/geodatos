---
type: "Dataset"
title: "atlapetesmelanolaemus"
description: "Capa vectorial geonode:atlapetesmelanolaemus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atlapetesmelanolaemus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_atlapetesmelanolaemus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesmelanolaemus/metadata.json"
    title: "Metadatos de geonode:atlapetesmelanolaemus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesmelanolaemus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "atlapetesmelanolaemus"
    alt_label:
      - "geonode:atlapetesmelanolaemus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_atlapetesmelanolaemus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atlapetesmelanolaemus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 53214
      sha256: "8803874e958cca69b3d8c54e9662a5520c443330f63de1e7f9725f07cc5dd88b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atlapetesmelanolaemus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1288096
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atlapetesmelanolaemus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72394
      sha256: "754e8217de55dbd33aa3ce4733cc8c89bf964464121d1c566aedccff67b8809f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesmelanolaemus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesmelanolaemus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesmelanolaemus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.024994, -15.791664, -68.241661, -11.958331]
---

# atlapetesmelanolaemus

Capa vectorial geonode:atlapetesmelanolaemus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:atlapetesmelanolaemus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_atlapetesmelanolaemus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atlapetesmelanolaemus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1448
- **Extensión WGS84:** `[-73.024994, -15.791664, -68.241661, -11.958331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesmelanolaemus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_atlapetesmelanolaemus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atlapetesmelanolaemus`).
[^metadata]: Metadatos de geonode:atlapetesmelanolaemus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesmelanolaemus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesmelanolaemus/datapackage.json`).
