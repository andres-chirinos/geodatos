---
type: "Dataset"
title: "Recurrencia sequias2002 2019"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_recurrencia_sequias2002_2019_5fb58c5a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_recurrencia_sequias2002_2019_5fb58c5a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recurrencia_sequias2002_2019_5fb58c5a/metadata.json"
    title: "Metadatos de geonode:recurrencia_sequias2002_2019_5fb58c5a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recurrencia_sequias2002_2019_5fb58c5a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Recurrencia sequias2002 2019"
    alt_label:
      - "geonode:recurrencia_sequias2002_2019_5fb58c5a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_recurrencia_sequias2002_2019_5fb58c5a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_recurrencia_sequias2002_2019_5fb58c5a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7054587
      sha256: "86154600c9ae2c0abb02aa2c0fe6118c5c2c08907515c83ac02230191e369049"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_recurrencia_sequias2002_2019_5fb58c5a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23641542
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_recurrencia_sequias2002_2019_5fb58c5a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1885705
      sha256: "7c9f4fcfa19bd3755ee3a73b64d4facd6f87462a038d29dab31c9612bc70de02"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recurrencia_sequias2002_2019_5fb58c5a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recurrencia_sequias2002_2019_5fb58c5a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recurrencia_sequias2002_2019_5fb58c5a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Recurrencia sequias2002 2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:recurrencia_sequias2002_2019_5fb58c5a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_recurrencia_sequias2002_2019_5fb58c5a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_recurrencia_sequias2002_2019_5fb58c5a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 346
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recurrencia_sequias2002_2019_5fb58c5a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_recurrencia_sequias2002_2019_5fb58c5a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_recurrencia_sequias2002_2019_5fb58c5a`).
[^metadata]: Metadatos de geonode:recurrencia_sequias2002_2019_5fb58c5a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recurrencia_sequias2002_2019_5fb58c5a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recurrencia_sequias2002_2019_5fb58c5a/datapackage.json`).
