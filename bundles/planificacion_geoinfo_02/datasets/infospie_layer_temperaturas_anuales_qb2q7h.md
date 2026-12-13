---
type: "Dataset"
title: "Temperaturas Anuales"
description: "El mapa de temperaturas anuales muestra la distribución de las temperaturas promedio a lo largo de un año dentro de nuestro territorio."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_temperaturas_anuales_qb2q7h"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_temperaturas_anuales_qb2q7h)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_temperaturas_anuales_qb2q7h/metadata.json"
    title: "Metadatos de infospie:layer_temperaturas_anuales_qb2q7h en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_temperaturas_anuales_qb2q7h/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Temperaturas Anuales"
    alt_label:
      - "infospie:layer_temperaturas_anuales_qb2q7h"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_temperaturas_anuales_qb2q7h"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_temperaturas_anuales_qb2q7h/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3997649
      sha256: "266fdf74ec2ab8385ec7760381536fa6c2f9a73a7f4abc076a81565daef8541d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_temperaturas_anuales_qb2q7h/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11219091
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_temperaturas_anuales_qb2q7h/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 445055
      sha256: "1e55f0c880329764c54af53714e274cf117acf9a3045714c5f5f6a57ffda3fe6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_temperaturas_anuales_qb2q7h/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_temperaturas_anuales_qb2q7h/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_temperaturas_anuales_qb2q7h/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643817, -22.903328, -57.489674, -9.697285]
---

# Temperaturas Anuales

El mapa de temperaturas anuales  muestra  la distribución de las temperaturas promedio a lo largo de un año dentro de nuestro territorio.

## Ficha técnica

- **Capa original:** `infospie:layer_temperaturas_anuales_qb2q7h`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_temperaturas_anuales_qb2q7h`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_temperaturas_anuales_qb2q7h)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 130
- **Extensión WGS84:** `[-69.643817, -22.903328, -57.489674, -9.697285]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_temperaturas_anuales_qb2q7h/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_temperaturas_anuales_qb2q7h) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_temperaturas_anuales_qb2q7h`).
[^metadata]: Metadatos de infospie:layer_temperaturas_anuales_qb2q7h en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_temperaturas_anuales_qb2q7h/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_temperaturas_anuales_qb2q7h/datapackage.json`).
