---
type: "Dataset"
title: "Pedidos SFV"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pedidos_sfv_0d9050e0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pedidos_sfv_0d9050e0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pedidos_sfv_0d9050e0/metadata.json"
    title: "Metadatos de geonode:pedidos_sfv_0d9050e0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pedidos_sfv_0d9050e0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pedidos SFV"
    alt_label:
      - "geonode:pedidos_sfv_0d9050e0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pedidos_sfv_0d9050e0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pedidos_sfv_0d9050e0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 304561
      sha256: "353a5cf4d6e7b236f43466c13f4b37408dae9ba0e82c041b4421fb6380857606"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pedidos_sfv_0d9050e0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2264675
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pedidos_sfv_0d9050e0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 138496
      sha256: "1115175d4f047ed076dcdb63c86d1541f67fc4ce5b65a3c0b0e1d4357f6ddd1c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pedidos_sfv_0d9050e0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pedidos_sfv_0d9050e0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pedidos_sfv_0d9050e0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.526204, -21.489352, -64.089582, -17.308252]
---

# Pedidos SFV

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:pedidos_sfv_0d9050e0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pedidos_sfv_0d9050e0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pedidos_sfv_0d9050e0)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5683
- **Extensión WGS84:** `[-68.526204, -21.489352, -64.089582, -17.308252]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pedidos_sfv_0d9050e0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pedidos_sfv_0d9050e0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pedidos_sfv_0d9050e0`).
[^metadata]: Metadatos de geonode:pedidos_sfv_0d9050e0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pedidos_sfv_0d9050e0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pedidos_sfv_0d9050e0/datapackage.json`).
