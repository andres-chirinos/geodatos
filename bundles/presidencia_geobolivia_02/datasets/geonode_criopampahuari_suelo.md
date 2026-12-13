---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Suelos_ Bolivia"
description: "El mapa muestra los tipos de suelos de la cuenca del río Pampa según clasificación de la FAO correspondiente a ZONISIG 2009, Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_suelo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_suelo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_suelo/metadata.json"
    title: "Metadatos de geonode:criopampahuari_suelo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_suelo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Suelos_ Bolivia"
    alt_label:
      - "geonode:criopampahuari_suelo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_suelo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_suelo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 109051
      sha256: "6db64fadb82bef3ec5d1d36d30f891c011ebb3015981a83d3d396e1562c8a2ca"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_suelo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 229199
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_suelo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81276
      sha256: "48ffb243bc80c95d50435388427c89c0aaa8d0abdfbf134de43466d1504c3efb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_suelo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_suelo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_suelo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187806, -19.73484, -65.639033, -19.294271]
---

# Plan Director Cuenca Río Pampa Huari - Suelos_ Bolivia

El mapa muestra los tipos de suelos de la cuenca del río Pampa según clasificación de la FAO correspondiente a ZONISIG 2009, Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_suelo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_suelo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_suelo)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-66.187806, -19.73484, -65.639033, -19.294271]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_suelo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_suelo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_suelo`).
[^metadata]: Metadatos de geonode:criopampahuari_suelo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_suelo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_suelo/datapackage.json`).
