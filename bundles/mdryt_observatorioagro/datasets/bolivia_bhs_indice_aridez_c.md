---
type: "Dataset"
title: "BHS_indice_aridez_C"
description: "Capa vectorial bolivia:BHS_indice_aridez_C de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_indice_aridez_c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_indice_aridez_c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_indice_aridez_c/metadata.json"
    title: "Metadatos de bolivia:BHS_indice_aridez_C en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_indice_aridez_c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BHS_indice_aridez_C"
    alt_label:
      - "bolivia:BHS_indice_aridez_C"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_indice_aridez_c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_indice_aridez_c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2081390
      sha256: "e0c10277842dbb4964c845524c128ced8232be0be725008587a5e1a079425b8e"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_indice_aridez_c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5289729
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_indice_aridez_c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 357403
      sha256: "5dd758c997acfd891e2822045ef879884aa1bfd37572798034c5c9e75cbd1a3a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_indice_aridez_c/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_indice_aridez_c/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_indice_aridez_c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.880182, -57.691165, -9.669633]
---

# BHS_indice_aridez_C

Capa vectorial bolivia:BHS_indice_aridez_C de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:BHS_indice_aridez_C`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_indice_aridez_c`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_indice_aridez_c)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 89
- **Extensión WGS84:** `[-69.644827, -22.880182, -57.691165, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_indice_aridez_c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_indice_aridez_c) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_indice_aridez_c`).
[^metadata]: Metadatos de bolivia:BHS_indice_aridez_C en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_indice_aridez_c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_indice_aridez_c/datapackage.json`).
