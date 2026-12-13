---
type: "Dataset"
title: "Localización de Molinos EMAPA, 2017"
description: "El mapa muestra la localización de los molinos que administra la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional, los molinos es una herramienta que se utiliza mucho en el área agrícola con el objetivo principal de triturar alguna cosa, por lo general, cereales grano…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_molinos_emapa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_molinos_emapa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_molinos_emapa/metadata.json"
    title: "Metadatos de geonode:molinos_emapa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_molinos_emapa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Molinos EMAPA, 2017"
    alt_label:
      - "geonode:molinos_emapa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_molinos_emapa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_molinos_emapa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3528
      sha256: "d349165777cc5472f4af51090dcafd41cdf42df1ffd4e35a1eeb99249f75ca58"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_molinos_emapa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2887
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_molinos_emapa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19430
      sha256: "d02b2201d27a5fdb410f6b304cd77874610c927f630a785ada421ec08c0e58fa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_molinos_emapa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_molinos_emapa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_molinos_emapa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.187239, -19.039676, -62.561504, -16.482245]
---

# Localización de Molinos EMAPA, 2017

El mapa muestra la localización de los molinos que administra la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional, los molinos es una herramienta que se utiliza mucho en el área agrícola con el objetivo principal de triturar alguna cosa, por lo general, cereales  granos, con el fin de convertirlos en harina, información actualizada a marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:molinos_emapa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_molinos_emapa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_molinos_emapa)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.187239, -19.039676, -62.561504, -16.482245]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_molinos_emapa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_molinos_emapa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_molinos_emapa`).
[^metadata]: Metadatos de geonode:molinos_emapa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_molinos_emapa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_molinos_emapa/datapackage.json`).
