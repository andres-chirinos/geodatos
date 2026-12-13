---
type: "Dataset"
title: "exposicion_fisica_corque"
description: "Capa vectorial geonode:exposicion_fisica_corque de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_corque"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_corque)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_corque/metadata.json"
    title: "Metadatos de geonode:exposicion_fisica_corque en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_corque/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "exposicion_fisica_corque"
    alt_label:
      - "geonode:exposicion_fisica_corque"
      - "geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_corque"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_corque/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1094500
      sha256: "bc04273ba4904b83bb72ac54d4072575d98ef3c36af8acb01dbc9e4dff0a57a1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_corque/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3914439
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_corque/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 421445
      sha256: "b7a954149b01fdc80136fcd52de5db07406787eac6280e97a6d4899c8f7edc19"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_corque/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_corque/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_corque/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.149412, -18.819028, -67.506612, -18.026976]
---

# exposicion_fisica_corque

Capa vectorial geonode:exposicion_fisica_corque de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:exposicion_fisica_corque`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_corque`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_corque)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1889
- **Extensión WGS84:** `[-68.149412, -18.819028, -67.506612, -18.026976]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_corque/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_corque) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_corque`).
[^metadata]: Metadatos de geonode:exposicion_fisica_corque en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_corque/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_corque/datapackage.json`).
