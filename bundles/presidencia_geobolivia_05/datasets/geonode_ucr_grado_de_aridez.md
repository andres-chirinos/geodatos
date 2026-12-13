---
type: "Dataset"
title: "Mapa de grado de aridez de Bolivia"
description: "El mapa muestra las características de aridez del territorio boliviano, haciendo referencia a la falta de agua en el suelo y de humedad en el aire que establece una relación directa entre ambas , definiendo seis categorías de aridez. Publicado en el Atlas de riesgo agropecuario y cambio climático p…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_grado_de_aridez"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_grado_de_aridez)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_grado_de_aridez/metadata.json"
    title: "Metadatos de geonode:ucr_grado_de_aridez en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_grado_de_aridez/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de grado de aridez de Bolivia"
    alt_label:
      - "geonode:ucr_grado_de_aridez"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ucr_grado_de_aridez"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_grado_de_aridez/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 534732
      sha256: "157204ec359e6535f183b2893c2d737b7c2c940fdf5fb6cdc838f559bffbd6db"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_grado_de_aridez/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1046110
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_grado_de_aridez/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 135337
      sha256: "53a5584fd8966409a99dc649c1ef872925e4f76b0015699ccb946336cb022c0d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_grado_de_aridez/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_grado_de_aridez/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_grado_de_aridez/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651537, -22.917969, -57.428363, -9.656503]
---

# Mapa de grado de aridez de Bolivia

El mapa muestra las características de aridez del territorio boliviano, haciendo referencia a la falta de agua en el suelo y de humedad en el aire que establece una relación directa entre ambas ,  definiendo seis categorías de aridez. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural  a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:ucr_grado_de_aridez`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ucr_grado_de_aridez`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_grado_de_aridez)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.651537, -22.917969, -57.428363, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_grado_de_aridez/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_grado_de_aridez) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_grado_de_aridez`).
[^metadata]: Metadatos de geonode:ucr_grado_de_aridez en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_grado_de_aridez/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_grado_de_aridez/datapackage.json`).
