---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Zonas de Recarga HSE_ Bolivia"
description: "El mapa muestra las áreas de recarga HSE en la Cuenca del Lago Poopó, corresponden al Holoceno Sedimentario Eólico, de arena de grano fino a medio (fuente Sergeotecmin), dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_zonas_recarga_hse"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_zonas_recarga_hse)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_zonas_recarga_hse/metadata.json"
    title: "Metadatos de geonode:cpoopo_zonas_recarga_hse en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_zonas_recarga_hse/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Zonas de Recarga HSE_ Bolivia"
    alt_label:
      - "geonode:cpoopo_zonas_recarga_hse"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_zonas_recarga_hse"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_zonas_recarga_hse/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 170544
      sha256: "a198c084a44ae37b3b3cd32a860f0aede626795d0ea03808af833a85143f2930"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_zonas_recarga_hse/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 677475
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_zonas_recarga_hse/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 60264
      sha256: "0ca7359f4fec9cd9133364967ca38b97959821b13f6373dd0abd08323944919e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_zonas_recarga_hse/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_zonas_recarga_hse/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_zonas_recarga_hse/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.67885, -19.043857, -66.786551, -17.752322]
---

# Plan Director Cuenca Lago Poopó - Zonas de Recarga HSE_ Bolivia

El mapa muestra las áreas de recarga HSE en la Cuenca del Lago Poopó, corresponden al Holoceno Sedimentario Eólico, de arena de grano fino a medio (fuente Sergeotecmin), dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_zonas_recarga_hse`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_zonas_recarga_hse`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_zonas_recarga_hse)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 84
- **Extensión WGS84:** `[-67.67885, -19.043857, -66.786551, -17.752322]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_zonas_recarga_hse/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_zonas_recarga_hse) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_zonas_recarga_hse`).
[^metadata]: Metadatos de geonode:cpoopo_zonas_recarga_hse en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_zonas_recarga_hse/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_zonas_recarga_hse/datapackage.json`).
