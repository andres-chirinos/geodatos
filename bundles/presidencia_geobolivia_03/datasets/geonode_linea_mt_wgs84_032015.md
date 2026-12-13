---
type: "Dataset"
title: "Red eléctrica de media tensión en Bolivia_ 2015"
description: "Este mapa representa la distribución espacial de la red eléctrica de media tensión para el suministro de energía en Bolivia. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2015 a escala 1:4500000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linea_mt_wgs84_032015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_linea_mt_wgs84_032015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_mt_wgs84_032015/metadata.json"
    title: "Metadatos de geonode:linea_mt_wgs84_032015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_mt_wgs84_032015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de media tensión en Bolivia_ 2015"
    alt_label:
      - "geonode:linea_mt_wgs84_032015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_linea_mt_wgs84_032015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linea_mt_wgs84_032015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18186908
      sha256: "bfcd3ca8ba138db0485d610aa7ede477b595e4b298ab701650c8094da7b42a40"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linea_mt_wgs84_032015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 116282948
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linea_mt_wgs84_032015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3619858
      sha256: "47499ca4140869dc94ddd6dd624142fbd2992dea94973e073a91f637aca2982b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_mt_wgs84_032015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_mt_wgs84_032015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_mt_wgs84_032015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.535837, -22.865613, -57.700456, -10.924776]
---

# Red eléctrica de media tensión en Bolivia_ 2015

Este mapa representa la distribución espacial de la red eléctrica de media tensión para el suministro de energía en Bolivia. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2015 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:linea_mt_wgs84_032015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_linea_mt_wgs84_032015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linea_mt_wgs84_032015)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 212769
- **Extensión WGS84:** `[-69.535837, -22.865613, -57.700456, -10.924776]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_mt_wgs84_032015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_linea_mt_wgs84_032015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linea_mt_wgs84_032015`).
[^metadata]: Metadatos de geonode:linea_mt_wgs84_032015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_mt_wgs84_032015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linea_mt_wgs84_032015/datapackage.json`).
