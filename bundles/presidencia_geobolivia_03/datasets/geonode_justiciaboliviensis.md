---
type: "Dataset"
title: "justiciaboliviensis"
description: "Capa vectorial geonode:justiciaboliviensis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaboliviensis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciaboliviensis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaboliviensis/metadata.json"
    title: "Metadatos de geonode:justiciaboliviensis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaboliviensis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciaboliviensis"
    alt_label:
      - "geonode:justiciaboliviensis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciaboliviensis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaboliviensis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 81247
      sha256: "194806aa2b72271b690d43af6bb8fbdbce71a63567da8f41dcabd6822fc25e6c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaboliviensis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2182812
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaboliviensis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 114115
      sha256: "41c14c1e9a892705128fbb9a1ad8e1b3c4e002dbfbf9de0d62ca78628acbe670"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaboliviensis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaboliviensis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaboliviensis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.883328, -18.208331, -63.324994, -13.758331]
---

# justiciaboliviensis

Capa vectorial geonode:justiciaboliviensis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciaboliviensis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciaboliviensis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaboliviensis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1952
- **Extensión WGS84:** `[-69.883328, -18.208331, -63.324994, -13.758331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaboliviensis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciaboliviensis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaboliviensis`).
[^metadata]: Metadatos de geonode:justiciaboliviensis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaboliviensis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaboliviensis/datapackage.json`).
