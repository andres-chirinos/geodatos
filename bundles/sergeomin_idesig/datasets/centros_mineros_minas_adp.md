---
type: "Dataset"
title: "minas_adp"
description: "Capa vectorial centros_mineros:minas_adp de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_centros_mineros_minas_adp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_centros_mineros_minas_adp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_minas_adp/metadata.json"
    title: "Metadatos de centros_mineros:minas_adp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_minas_adp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "minas_adp"
    alt_label:
      - "centros_mineros:minas_adp"
      - "geodatosbolivia_sergeomin_idesig_centros_mineros_minas_adp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_centros_mineros_minas_adp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 118879
      sha256: "fdd6be9d9baebb002b92d4de4cf76034c638116fac94384f0a50070703c7274f"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_centros_mineros_minas_adp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 895010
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_minas_adp/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_minas_adp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_minas_adp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.332776, -22.084289, -65.274529, -14.75945]
---

# minas_adp

Capa vectorial centros_mineros:minas_adp de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `centros_mineros:minas_adp`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_centros_mineros_minas_adp`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_centros_mineros_minas_adp)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1211
- **Extensión WGS84:** `[-69.332776, -22.084289, -65.274529, -14.75945]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_minas_adp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_centros_mineros_minas_adp) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_centros_mineros_minas_adp`).
[^metadata]: Metadatos de centros_mineros:minas_adp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_minas_adp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/centros_mineros_minas_adp/datapackage.json`).
