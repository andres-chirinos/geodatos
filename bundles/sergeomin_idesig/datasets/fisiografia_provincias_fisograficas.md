---
type: "Dataset"
title: "PROVINCIAS_FISOGRAFICAS"
description: "Capa vectorial fisiografia:PROVINCIAS_FISOGRAFICAS de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_fisiografia_provincias_fisograficas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_fisiografia_provincias_fisograficas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/fisiografia_provincias_fisograficas/metadata.json"
    title: "Metadatos de fisiografia:PROVINCIAS_FISOGRAFICAS en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/fisiografia_provincias_fisograficas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PROVINCIAS_FISOGRAFICAS"
    alt_label:
      - "fisiografia:PROVINCIAS_FISOGRAFICAS"
      - "geodatosbolivia_sergeomin_idesig_fisiografia_provincias_fisograficas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_fisiografia_provincias_fisograficas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5499308
      sha256: "bbe4e960867e4a27f7795b4549456da590f3b5b6e6bae6c64a2939dcbc802e87"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_fisiografia_provincias_fisograficas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14446191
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/fisiografia_provincias_fisograficas/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/fisiografia_provincias_fisograficas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/fisiografia_provincias_fisograficas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.666918]
---

# PROVINCIAS_FISOGRAFICAS

Capa vectorial fisiografia:PROVINCIAS_FISOGRAFICAS de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `fisiografia:PROVINCIAS_FISOGRAFICAS`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_fisiografia_provincias_fisograficas`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_fisiografia_provincias_fisograficas)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.666918]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/fisiografia_provincias_fisograficas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_fisiografia_provincias_fisograficas) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_fisiografia_provincias_fisograficas`).
[^metadata]: Metadatos de fisiografia:PROVINCIAS_FISOGRAFICAS en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/fisiografia_provincias_fisograficas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/fisiografia_provincias_fisograficas/datapackage.json`).
