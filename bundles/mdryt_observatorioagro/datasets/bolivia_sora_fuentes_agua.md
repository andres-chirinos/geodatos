---
type: "Dataset"
title: "SORA_Fuentes_Agua"
description: "Capa vectorial bolivia:SORA_Fuentes_Agua de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_sora_fuentes_agua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_sora_fuentes_agua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_sora_fuentes_agua/metadata.json"
    title: "Metadatos de bolivia:SORA_Fuentes_Agua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_sora_fuentes_agua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SORA_Fuentes_Agua"
    alt_label:
      - "bolivia:SORA_Fuentes_Agua"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_sora_fuentes_agua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_sora_fuentes_agua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 272442
      sha256: "7c4a111dd1e0b24e133a3dfd14afe565c8ab4dcefd567b826c240f079677758c"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_sora_fuentes_agua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2198870
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_sora_fuentes_agua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 140244
      sha256: "08b47797e6aadd81f81de753c5f9248743489ba1de5b0a76cb3c4664eea63198"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_sora_fuentes_agua/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_sora_fuentes_agua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_sora_fuentes_agua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.545771, -22.708286, -60.048383, -14.812656]
---

# SORA_Fuentes_Agua

Capa vectorial bolivia:SORA_Fuentes_Agua de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:SORA_Fuentes_Agua`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_sora_fuentes_agua`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_sora_fuentes_agua)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4108
- **Extensión WGS84:** `[-69.545771, -22.708286, -60.048383, -14.812656]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_sora_fuentes_agua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_sora_fuentes_agua) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_sora_fuentes_agua`).
[^metadata]: Metadatos de bolivia:SORA_Fuentes_Agua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_sora_fuentes_agua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_sora_fuentes_agua/datapackage.json`).
