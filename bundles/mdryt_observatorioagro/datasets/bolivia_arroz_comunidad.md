---
type: "Dataset"
title: "ARROZ_COMUNIDAD"
description: "Capa vectorial bolivia:ARROZ_COMUNIDAD de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_arroz_comunidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_arroz_comunidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_arroz_comunidad/metadata.json"
    title: "Metadatos de bolivia:ARROZ_COMUNIDAD en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_arroz_comunidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ARROZ_COMUNIDAD"
    alt_label:
      - "bolivia:ARROZ_COMUNIDAD"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_arroz_comunidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_arroz_comunidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 316353
      sha256: "7a978a364cd1ac9c196cca691344c8665bceb1701c6216190e29412479f67391"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_arroz_comunidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2022198
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_arroz_comunidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 292536
      sha256: "b4532ae7ac937e38d9ae4ce9a8af7bb93ef791b5b10dcc778dabdcb7e1822182"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_arroz_comunidad/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_arroz_comunidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_arroz_comunidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.5525, -22.851619, -57.701503, -10.057164]
---

# ARROZ_COMUNIDAD

Capa vectorial bolivia:ARROZ_COMUNIDAD de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:ARROZ_COMUNIDAD`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_arroz_comunidad`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_arroz_comunidad)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3902
- **Extensión WGS84:** `[-69.5525, -22.851619, -57.701503, -10.057164]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_arroz_comunidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_arroz_comunidad) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_arroz_comunidad`).
[^metadata]: Metadatos de bolivia:ARROZ_COMUNIDAD en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_arroz_comunidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_arroz_comunidad/datapackage.json`).
