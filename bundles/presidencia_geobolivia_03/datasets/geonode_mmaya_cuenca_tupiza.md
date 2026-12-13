---
type: "Dataset"
title: "Hidrografía - GAM Tupiza"
description: "Información Geográfica de la hidrografía que se encuentra en el Área Protegida Municipal (APM) \"Eco Parque Encantado - Monumento Natural\" en el municipio de Tupiza del departamento de Potosí"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cuenca_tupiza"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cuenca_tupiza)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cuenca_tupiza/metadata.json"
    title: "Metadatos de geonode:mmaya_cuenca_tupiza en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cuenca_tupiza/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hidrografía - GAM Tupiza"
    alt_label:
      - "geonode:mmaya_cuenca_tupiza"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cuenca_tupiza"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cuenca_tupiza/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 218979
      sha256: "1a779d628627bdaf14babad4570149b018d5a5c89e49f8ec5eb686529b67661c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cuenca_tupiza/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 585827
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cuenca_tupiza/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 60447
      sha256: "963e8d4bc5148ee9195307c32ef727b1c918f594b0d4a3974c05ac97e1f7df1b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cuenca_tupiza/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cuenca_tupiza/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cuenca_tupiza/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.797612, -21.539496, -65.700171, -21.409141]
---

# Hidrografía - GAM Tupiza

Información Geográfica de la hidrografía que se encuentra en el Área Protegida Municipal (APM) "Eco Parque Encantado - Monumento Natural" en el municipio de Tupiza del departamento de Potosí

## Ficha técnica

- **Capa original:** `geonode:mmaya_cuenca_tupiza`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cuenca_tupiza`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cuenca_tupiza)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 96
- **Extensión WGS84:** `[-65.797612, -21.539496, -65.700171, -21.409141]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cuenca_tupiza/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cuenca_tupiza) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cuenca_tupiza`).
[^metadata]: Metadatos de geonode:mmaya_cuenca_tupiza en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cuenca_tupiza/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cuenca_tupiza/datapackage.json`).
