---
type: "Dataset"
title: "Municipios turisticos de Bolivia, 2012"
description: "El mapa identifica el conjunto de municipios que actualmente desarrollan actividades turísticas o presentan potencial para su desarrollo, actualmente la actividad turística se constituye en una alternativa viable para el desarrollo de los distintos municipios, pero sobre todo para que turistas naci…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_turisticos2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_turisticos2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_turisticos2012/metadata.json"
    title: "Metadatos de geonode:municipios_turisticos2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_turisticos2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios turisticos de Bolivia, 2012"
    alt_label:
      - "geonode:municipios_turisticos2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_turisticos2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_turisticos2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9617978
      sha256: "a8c32f291bc4582fd352078fa5abf8288421079dbf1534f26458d8261343787d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_turisticos2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24758373
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_turisticos2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2105175
      sha256: "4a23bea1742cde332cac4c90d8c7e1a8d399ca6c1d812993f6828106ca20bb7b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_turisticos2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_turisticos2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_turisticos2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Municipios turisticos de Bolivia, 2012

El mapa identifica el conjunto de municipios que actualmente desarrollan actividades turísticas o presentan potencial para su desarrollo,  actualmente la actividad turística se constituye en  una alternativa viable para el desarrollo de los distintos municipios, pero sobre todo para que turistas nacionales y extranjeros se permitan disfrutar al máximo de los atractivos incluidos en el programa de gestión territorial turístico “Destino Bolivia” que viene incentivando el Viceministerio de Turismo en el 2012.

## Ficha técnica

- **Capa original:** `geonode:municipios_turisticos2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_turisticos2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_turisticos2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 329
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_turisticos2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_turisticos2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_turisticos2012`).
[^metadata]: Metadatos de geonode:municipios_turisticos2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_turisticos2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_turisticos2012/datapackage.json`).
