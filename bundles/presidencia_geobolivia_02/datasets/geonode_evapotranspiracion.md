---
type: "Dataset"
title: "Mapa de evapotranspiracion en Bolivia"
description: "Este mapa presenta información del grado de evapotranspiración (Pérdida de humedad en la superficie del terreno que se produce a través de la evaporación directa del agua y la transpiración de los seres vivos), en las distintas regiones de nuestro territorio (Bolivia). Publicado por el Sistema Únic…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_evapotranspiracion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_evapotranspiracion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_evapotranspiracion/metadata.json"
    title: "Metadatos de geonode:evapotranspiracion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_evapotranspiracion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de evapotranspiracion en Bolivia"
    alt_label:
      - "geonode:evapotranspiracion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_evapotranspiracion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_evapotranspiracion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45538
      sha256: "82073371fa12b7a0456f7ff9cfa7f3800dece1e3015941e81d54212b0163cb62"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_evapotranspiracion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 117538
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_evapotranspiracion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 80102
      sha256: "fbf5f2f4f4a485cbf90a5d6f0d755d901298f2bee57debaaae723047ab187c75"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_evapotranspiracion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_evapotranspiracion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_evapotranspiracion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.64253, -22.902029, -57.469513, -9.655735]
---

# Mapa de evapotranspiracion en Bolivia

Este mapa presenta información del grado de evapotranspiración (Pérdida de humedad en la superficie del terreno que se produce a través de la evaporación directa del agua y la transpiración de los seres vivos), en las distintas regiones de nuestro territorio (Bolivia). Publicado por el Sistema Único Nacional de Información de la Tierra - SUNIT.

## Ficha técnica

- **Capa original:** `geonode:evapotranspiracion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_evapotranspiracion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_evapotranspiracion)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-69.64253, -22.902029, -57.469513, -9.655735]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_evapotranspiracion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_evapotranspiracion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_evapotranspiracion`).
[^metadata]: Metadatos de geonode:evapotranspiracion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_evapotranspiracion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_evapotranspiracion/datapackage.json`).
