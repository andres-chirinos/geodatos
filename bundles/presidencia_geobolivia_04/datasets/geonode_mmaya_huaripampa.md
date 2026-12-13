---
type: "Dataset"
title: "Parque Municipal Huaripampa - GAM La Paz"
description: "Información geográfica de Huaripampa - GAM La Paz, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_huaripampa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_huaripampa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_huaripampa/metadata.json"
    title: "Metadatos de geonode:mmaya_huaripampa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_huaripampa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Parque Municipal Huaripampa - GAM La Paz"
    alt_label:
      - "geonode:mmaya_huaripampa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_huaripampa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_huaripampa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2965
      sha256: "cb61ff9eb7d4e649a9cb48b329994f0130f7258ea56f3714d4aeb50f159edd05"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_huaripampa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1058
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_huaripampa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17525
      sha256: "924e08f360a303b8dd2153a29434d4399577cca7df648845fe7ca8d7467c58be"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_huaripampa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_huaripampa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_huaripampa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.139954, -16.463284, -68.074519, -16.408772]
---

# Parque Municipal Huaripampa - GAM La Paz

Información geográfica de Huaripampa - GAM La Paz, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección.

## Ficha técnica

- **Capa original:** `geonode:mmaya_huaripampa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_huaripampa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_huaripampa)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.139954, -16.463284, -68.074519, -16.408772]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_huaripampa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_huaripampa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_huaripampa`).
[^metadata]: Metadatos de geonode:mmaya_huaripampa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_huaripampa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_huaripampa/datapackage.json`).
