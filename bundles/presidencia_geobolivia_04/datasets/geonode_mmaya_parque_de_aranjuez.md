---
type: "Dataset"
title: "Parque de Aranjuez - GAM La Paz"
description: "Información geográfica del Parque de Aranjuez, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parque_de_aranjuez"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parque_de_aranjuez)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parque_de_aranjuez/metadata.json"
    title: "Metadatos de geonode:mmaya_parque_de_aranjuez en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parque_de_aranjuez/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Parque de Aranjuez - GAM La Paz"
    alt_label:
      - "geonode:mmaya_parque_de_aranjuez"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parque_de_aranjuez"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parque_de_aranjuez/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5294
      sha256: "71dc7e4231538aebc0b72006062c0df11a1663369a96043629bf02ee5a991dd7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parque_de_aranjuez/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1790
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parque_de_aranjuez/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17056
      sha256: "0c55dd6fcdf696ba571c763c44c8d2e43b341b351a8a51f4c744b805774ceaaa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parque_de_aranjuez/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parque_de_aranjuez/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parque_de_aranjuez/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.096473, -16.55954, -68.090975, -16.552689]
---

# Parque de Aranjuez - GAM La Paz

Información geográfica del Parque de Aranjuez, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección.

## Ficha técnica

- **Capa original:** `geonode:mmaya_parque_de_aranjuez`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parque_de_aranjuez`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parque_de_aranjuez)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.096473, -16.55954, -68.090975, -16.552689]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parque_de_aranjuez/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parque_de_aranjuez) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parque_de_aranjuez`).
[^metadata]: Metadatos de geonode:mmaya_parque_de_aranjuez en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parque_de_aranjuez/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parque_de_aranjuez/datapackage.json`).
