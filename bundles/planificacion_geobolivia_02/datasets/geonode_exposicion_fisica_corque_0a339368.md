---
type: "Dataset"
title: "Exposicion fisica corque"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_corque_0a339368"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_corque_0a339368)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_corque_0a339368/metadata.json"
    title: "Metadatos de geonode:exposicion_fisica_corque_0a339368 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_corque_0a339368/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Exposicion fisica corque"
    alt_label:
      - "geonode:exposicion_fisica_corque_0a339368"
      - "geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_corque_0a339368"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_corque_0a339368/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1097147
      sha256: "8d1b843c2b26269f8bf009618d1b3c1d265522b2bc62c8ec34d3ec11d1ae89fa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_corque_0a339368/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3943556
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_corque_0a339368/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 421445
      sha256: "b7a954149b01fdc80136fcd52de5db07406787eac6280e97a6d4899c8f7edc19"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_corque_0a339368/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_corque_0a339368/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_corque_0a339368/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.149412, -18.819028, -67.506612, -18.026976]
---

# Exposicion fisica corque

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:exposicion_fisica_corque_0a339368`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_corque_0a339368`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_corque_0a339368)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1889
- **Extensión WGS84:** `[-68.149412, -18.819028, -67.506612, -18.026976]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_corque_0a339368/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_corque_0a339368) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_corque_0a339368`).
[^metadata]: Metadatos de geonode:exposicion_fisica_corque_0a339368 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_corque_0a339368/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_corque_0a339368/datapackage.json`).
