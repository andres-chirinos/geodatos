---
type: "Dataset"
title: "PASTOREO_LIMITADO"
description: "Capa vectorial ppbr:PASTOREO_LIMITADO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_limitado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_limitado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_limitado/metadata.json"
    title: "Metadatos de ppbr:PASTOREO_LIMITADO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_limitado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PASTOREO_LIMITADO"
    alt_label:
      - "ppbr:PASTOREO_LIMITADO"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_limitado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_limitado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23494610
      sha256: "c2796f2b59d5fd07c130d4aa5102a48aefd3b8aedaa1f3cf89b3a2398fbbf153"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_limitado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58309919
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_limitado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3432218
      sha256: "0eb4e2d3548853b92941b065cd17089a82c21e29f9f022e04f97be277b24d4b3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_limitado/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_limitado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_limitado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.638635, -22.906852, -64.303693, -13.061099]
---

# PASTOREO_LIMITADO

Capa vectorial ppbr:PASTOREO_LIMITADO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:PASTOREO_LIMITADO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_limitado`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_limitado)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 209
- **Extensión WGS84:** `[-69.638635, -22.906852, -64.303693, -13.061099]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_limitado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_limitado) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_limitado`).
[^metadata]: Metadatos de ppbr:PASTOREO_LIMITADO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_limitado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_limitado/datapackage.json`).
