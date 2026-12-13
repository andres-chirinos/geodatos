---
type: "Dataset"
title: "CULTIVOS_DE_HORTALIZAS"
description: "Capa vectorial ppbr:CULTIVOS_DE_HORTALIZAS de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas/metadata.json"
    title: "Metadatos de ppbr:CULTIVOS_DE_HORTALIZAS en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CULTIVOS_DE_HORTALIZAS"
    alt_label:
      - "ppbr:CULTIVOS_DE_HORTALIZAS"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20503
      sha256: "b134bda4d6b07706c096fb7cc193583c7cc1850f635305b74dc677f7de509b6c"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 45190
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26108
      sha256: "de1f6baead5125704aa1bb88f71a27fd899fb8779c2266aa665f8f8149da55df"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.537209, -16.377187, -65.925681, -14.414166]
---

# CULTIVOS_DE_HORTALIZAS

Capa vectorial ppbr:CULTIVOS_DE_HORTALIZAS de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:CULTIVOS_DE_HORTALIZAS`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-67.537209, -16.377187, -65.925681, -14.414166]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas`).
[^metadata]: Metadatos de ppbr:CULTIVOS_DE_HORTALIZAS en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas/datapackage.json`).
