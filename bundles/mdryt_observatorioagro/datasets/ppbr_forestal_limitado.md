---
type: "Dataset"
title: "FORESTAL_LIMITADO"
description: "Capa vectorial ppbr:FORESTAL_LIMITADO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_limitado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_limitado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_limitado/metadata.json"
    title: "Metadatos de ppbr:FORESTAL_LIMITADO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_limitado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "FORESTAL_LIMITADO"
    alt_label:
      - "ppbr:FORESTAL_LIMITADO"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_limitado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_limitado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6943676
      sha256: "514edb7d2198e57d6567f61227e33e4d8221b93b0a1bdf746a5f8e9c841e4380"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_limitado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16936375
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_limitado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 719592
      sha256: "1742edac19851b944652d7cd1f12a50e0ac99fef9f5ff983fc1cb876225fe296"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_limitado/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_limitado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_limitado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.101056, -21.517421, -63.256274, -11.91211]
---

# FORESTAL_LIMITADO

Capa vectorial ppbr:FORESTAL_LIMITADO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:FORESTAL_LIMITADO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_limitado`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_limitado)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 78
- **Extensión WGS84:** `[-69.101056, -21.517421, -63.256274, -11.91211]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_limitado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_limitado) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_limitado`).
[^metadata]: Metadatos de ppbr:FORESTAL_LIMITADO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_limitado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_limitado/datapackage.json`).
