---
type: "Dataset"
title: "Población Ganadera Bovina en el Departamento de La Paz"
description: "La producción de la ganadería bovina en el departamento está distribuida en todas las zonas agroproductivas.Se identifican 3 áreas con potencial productivo de ganadería bovina, elárea principal se ubica en los municipios circundantes al lago Titicaca (Altiplano Norte). La segunda área con potencial…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_ganaderia_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_ganaderia_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_ganaderia_1/metadata.json"
    title: "Metadatos de geonode:agamdepaz_ganaderia_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_ganaderia_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población Ganadera Bovina en el Departamento de La Paz"
    alt_label:
      - "geonode:agamdepaz_ganaderia_1"
      - "geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_ganaderia_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_ganaderia_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1537893
      sha256: "c1f4f5095f040410f93c3ae17a76f14d85fe79bdfe444d9aae4fa3d0fdc74c90"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_ganaderia_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3868839
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_ganaderia_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 215062
      sha256: "0e36a21aa04a9bf5f1ca5b2f3592d348dccde5106426502c8e48891924aaa2c0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_ganaderia_1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_ganaderia_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_ganaderia_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -18.046856, -66.732113, -11.849681]
---

# Población Ganadera Bovina en el Departamento de La Paz

La producción de la ganadería bovina en el departamento está distribuida en todas las zonas agroproductivas.Se identifican 3 áreas con potencial  productivo de ganadería bovina, elárea principal se ubica en los municipios circundantes al lago Titicaca (Altiplano Norte). La segunda área con potencial de producción se ubica entre las zonas de los Yungas del Norte (norte) y los municipiosde la zona de la Amazonia. Existe también un potencial productivo en la zona del Altiplano Central.

## Ficha técnica

- **Capa original:** `geonode:agamdepaz_ganaderia_1`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_ganaderia_1`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_ganaderia_1)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-69.645246, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_ganaderia_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_ganaderia_1) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agamdepaz_ganaderia_1`).
[^metadata]: Metadatos de geonode:agamdepaz_ganaderia_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_ganaderia_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agamdepaz_ganaderia_1/datapackage.json`).
