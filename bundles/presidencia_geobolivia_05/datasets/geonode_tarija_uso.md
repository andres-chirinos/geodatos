---
type: "Dataset"
title: "Mapa de uso actual de la tierra del departamento de Tarija_ 2006"
description: "Este mapa presenta el uso actual de la tierra a nivel de Bolivia fue elaborado a partir de la información generada por los proyectos de ordenamiento territorial a nivel departamental. Esta información ha sido complementada y enriquecida con el uso de imágenes de satélite Landsat. Publicado por la U…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tarija_uso"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tarija_uso)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tarija_uso/metadata.json"
    title: "Metadatos de geonode:tarija_uso en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tarija_uso/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de uso actual de la tierra del departamento de Tarija_ 2006"
    alt_label:
      - "geonode:tarija_uso"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tarija_uso"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tarija_uso/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1163258
      sha256: "4077c75927cbc759e707c17800e93fb548af48c7379c4d365236b97fde4aaac8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tarija_uso/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3320859
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tarija_uso/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 454303
      sha256: "3a9647eac3f4b24965b380b2dd32a92ffcc8478da1619c1177999452e1a85ecf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tarija_uso/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tarija_uso/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tarija_uso/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.419681, -22.918267, -62.256815, -20.884075]
---

# Mapa de uso actual de la tierra del departamento de Tarija_ 2006

Este mapa presenta el uso actual de la tierra a nivel de Bolivia fue elaborado a partir de la información generada por los proyectos de ordenamiento territorial a nivel departamental. Esta información ha sido complementada y enriquecida con el uso de imágenes de satélite Landsat. Publicado por la Unidad de Ordenamiento Territorial dentro del plan departamental de Tarija 2006 - 2025, en el año 2006 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:tarija_uso`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tarija_uso`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tarija_uso)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 358
- **Extensión WGS84:** `[-65.419681, -22.918267, -62.256815, -20.884075]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tarija_uso/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tarija_uso) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tarija_uso`).
[^metadata]: Metadatos de geonode:tarija_uso en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tarija_uso/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tarija_uso/datapackage.json`).
