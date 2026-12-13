---
type: "Dataset"
title: "Reserva de Vida Silvestre Municipal Norte de Tiquipaya - GAM Tiquipaya"
description: "Información geográfica de la Reserva de Vida Silvestre Municipal Norte de Tiquipaya, creada mediante la Ordenanza Municipal No. 49/2005 del 23 de diciembre de 2005 y elevada a rango de Ley Municipal a través de la Ley Autónomo Municipal Nº 255 de fecha 28 de noviembre de 2023. Tiene la finalidad de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_rvs_norte_tiquipaya"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_rvs_norte_tiquipaya)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_rvs_norte_tiquipaya/metadata.json"
    title: "Metadatos de geonode:mmaya_rvs_norte_tiquipaya en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_rvs_norte_tiquipaya/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reserva de Vida Silvestre Municipal Norte de Tiquipaya - GAM Tiquipaya"
    alt_label:
      - "geonode:mmaya_rvs_norte_tiquipaya"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_rvs_norte_tiquipaya"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_rvs_norte_tiquipaya/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9697
      sha256: "b8f6a8d98947c43e824b018a07eb14ae4ba91cae784258130bead7c0704999ec"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_rvs_norte_tiquipaya/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14019
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_rvs_norte_tiquipaya/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27672
      sha256: "44e4003a16b535d46a610e41d7798e8129394ead5bfb38a5193e05d807ab95cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_rvs_norte_tiquipaya/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_rvs_norte_tiquipaya/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_rvs_norte_tiquipaya/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.31225, -17.017685, -65.945698, -16.498846]
---

# Reserva de Vida Silvestre Municipal Norte de Tiquipaya - GAM Tiquipaya

Información geográfica de la Reserva de Vida Silvestre Municipal Norte de Tiquipaya, creada mediante la Ordenanza Municipal No. 49/2005 del 23 de diciembre de 2005 y elevada a rango de Ley Municipal a través  de la Ley Autónomo Municipal Nº 255 de fecha 28 de noviembre de 2023. Tiene la finalidad de proteger la biodiversidad del bosque y los ríos de los yungas en el departamento de Cochabamba.

## Ficha técnica

- **Capa original:** `geonode:mmaya_rvs_norte_tiquipaya`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_rvs_norte_tiquipaya`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_rvs_norte_tiquipaya)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.31225, -17.017685, -65.945698, -16.498846]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_rvs_norte_tiquipaya/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_rvs_norte_tiquipaya) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_rvs_norte_tiquipaya`).
[^metadata]: Metadatos de geonode:mmaya_rvs_norte_tiquipaya en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_rvs_norte_tiquipaya/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_rvs_norte_tiquipaya/datapackage.json`).
