---
type: "Dataset"
title: "Establecimientos Educativos del Estado Plurinacional de Bolivia_ 2020"
description: "Información geográfica de la localización referencial de los establecimientos educativos en el territorio nacional, la información disponible es: Código, Nombre, Dirección, Zona, Distrito y Dependencia de la Unidad Educativa, también el código del Edificio Educativo, dato elaborado por el Ministeri…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_2020/metadata.json"
    title: "Metadatos de geonode:unidades_educativas_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos Educativos del Estado Plurinacional de Bolivia_ 2020"
    alt_label:
      - "geonode:unidades_educativas_2020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1200157
      sha256: "49f1c4e596ec408646570ce301650cc2619c8655304e423f5e6edb8d6316de3d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7475331
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 280105
      sha256: "d6ddbff277a81eeb06dda82589671ac4d7096583a18cf1fe2f87249108e5bd05"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564774, -22.851732, -57.705265, -10.032903]
---

# Establecimientos Educativos del Estado Plurinacional de Bolivia_ 2020

Información geográfica de la localización referencial de los establecimientos educativos en el territorio nacional, la información disponible es: Código, Nombre, Dirección, Zona, Distrito y Dependencia de la Unidad Educativa, también el código del Edificio Educativo, dato elaborado por el Ministerio de Educación, Deportes y Culturas hasta mayo del 2020.

## Ficha técnica

- **Capa original:** `geonode:unidades_educativas_2020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_2020)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17152
- **Extensión WGS84:** `[-69.564774, -22.851732, -57.705265, -10.032903]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_2020`).
[^metadata]: Metadatos de geonode:unidades_educativas_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_2020/datapackage.json`).
