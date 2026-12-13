---
type: "Dataset"
title: "centros_mineros_mrds"
description: "Capa vectorial centros_mineros:centros_mineros_mrds de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_centros_mineros_centros_mineros_mrds"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_centros_mineros_centros_mineros_mrds)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_centros_mineros_mrds/metadata.json"
    title: "Metadatos de centros_mineros:centros_mineros_mrds en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_centros_mineros_mrds/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "centros_mineros_mrds"
    alt_label:
      - "centros_mineros:centros_mineros_mrds"
      - "geodatosbolivia_sergeomin_idesig_centros_mineros_centros_mineros_mrds"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_centros_mineros_centros_mineros_mrds/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 83015
      sha256: "2dd405008b26ef711e7dbf7220457e9a82b2bc4923a60704f95bd6a68be1362a"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_centros_mineros_centros_mineros_mrds/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 753328
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/sergeomin_idesig.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_centros_mineros_mrds/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_centros_mineros_mrds/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_centros_mineros_mrds/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.55788, -22.83892, -57.54758, -10.04793]
---

# centros_mineros_mrds

Capa vectorial centros_mineros:centros_mineros_mrds de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `centros_mineros:centros_mineros_mrds`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_centros_mineros_centros_mineros_mrds`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_centros_mineros_centros_mineros_mrds)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1656
- **Extensión WGS84:** `[-69.55788, -22.83892, -57.54758, -10.04793]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_centros_mineros_mrds/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_centros_mineros_centros_mineros_mrds) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_centros_mineros_centros_mineros_mrds`).
[^metadata]: Metadatos de centros_mineros:centros_mineros_mrds en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_centros_mineros_mrds/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_centros_mineros_mrds/datapackage.json`).
