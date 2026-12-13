---
type: "Dataset"
title: "Inventario_Sistemas_Riego_2012"
description: "Capa vectorial bolivia:Inventario_Sistemas_Riego_2012 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdryt_observatorioagro"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_inventario_sistemas_riego_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_inventario_sistemas_riego_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_inventario_sistemas_riego_2012/metadata.json"
    title: "Metadatos de bolivia:Inventario_Sistemas_Riego_2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_inventario_sistemas_riego_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inventario_Sistemas_Riego_2012"
    alt_label:
      - "bolivia:Inventario_Sistemas_Riego_2012"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_inventario_sistemas_riego_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_inventario_sistemas_riego_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 360931
      sha256: "23b2d0e7753c2cd3a7af01cd0224529a0aedcc0f620b37a86236535f2f0790f5"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_inventario_sistemas_riego_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3941802
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_inventario_sistemas_riego_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 193402
      sha256: "0580b6fa42d3d99510b4e6d6c880c58362f2d98a74e47272d56a2982d8f479e6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdryt_observatorioagro.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_inventario_sistemas_riego_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_inventario_sistemas_riego_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_inventario_sistemas_riego_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.325, -22.720278, -63.695278, -14.980254]
---

# Inventario_Sistemas_Riego_2012

Capa vectorial bolivia:Inventario_Sistemas_Riego_2012 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:Inventario_Sistemas_Riego_2012`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_inventario_sistemas_riego_2012`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_inventario_sistemas_riego_2012)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5584
- **Extensión WGS84:** `[-69.325, -22.720278, -63.695278, -14.980254]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_inventario_sistemas_riego_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_inventario_sistemas_riego_2012) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_inventario_sistemas_riego_2012`).
[^metadata]: Metadatos de bolivia:Inventario_Sistemas_Riego_2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_inventario_sistemas_riego_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_inventario_sistemas_riego_2012/datapackage.json`).
